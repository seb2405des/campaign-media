# usage: test3_wan.py SHOT_NAME WIDTH HEIGHT SEED   (ComfyUI must be running on 127.0.0.1:8188 with --lowvram)
import json, sys, time, urllib.request
CKPT = "wan2.2-t2v-rapid-aio-v10.safetensors"
SHOTS = {
 "shot1_phone_sofa": "Close-up of two adult hands holding a smartphone on a sofa in a dim living room in the evening, soft flickering light from a television off-screen lights the hands, the phone screen glows softly and is blurred and unreadable, no face visible, cozy, cinematic, shallow depth of field, realistic film look.",
 "shot2_city_square": "An empty city square at night, wet paving stones reflecting lights, a large outdoor video screen glowing far away and out of focus, slow steady camera push forward, no people, cinematic, realistic film look, soft bokeh lights.",
}
NEG = "text, letters, readable writing, logo, watermark, brand, face, people, child, distorted hands, extra fingers, low quality"
name, w, h, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
prefix = f"{name}_{w}x{h}_seed{seed}"
wf = {
 "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": CKPT}},
 "2": {"class_type": "CLIPTextEncode", "inputs": {"text": SHOTS[name], "clip": ["1", 1]}},
 "3": {"class_type": "CLIPTextEncode", "inputs": {"text": NEG, "clip": ["1", 1]}},
 "4": {"class_type": "EmptyHunyuanLatentVideo", "inputs": {"width": w, "height": h, "length": 33, "batch_size": 1}},
 "5": {"class_type": "KSampler", "inputs": {"model": ["1", 0], "positive": ["2", 0], "negative": ["3", 0], "latent_image": ["4", 0],
       "seed": seed, "steps": 4, "cfg": 1.0, "sampler_name": "euler_ancestral", "scheduler": "beta", "denoise": 1.0}},
 "6": {"class_type": "VAEDecode", "inputs": {"samples": ["5", 0], "vae": ["1", 2]}},
 "7": {"class_type": "SaveImage", "inputs": {"images": ["6", 0], "filename_prefix": prefix}},
}
req = urllib.request.Request("http://127.0.0.1:8188/prompt", data=json.dumps({"prompt": wf}).encode(), headers={"Content-Type": "application/json"})
pid = json.load(urllib.request.urlopen(req))["prompt_id"]
t = time.time()
while True:
    time.sleep(3)
    hist = json.load(urllib.request.urlopen(f"http://127.0.0.1:8188/history/{pid}"))
    if pid in hist:
        st = hist[pid].get("status", {})
        if st.get("completed") or st.get("status_str") in ("success", "error"):
            break
    if time.time() - t > 5400: print("TIMEOUT"); break
el = round(time.time() - t, 1)
st = hist.get(pid, {}).get("status", {})
imgs = hist.get(pid, {}).get("outputs", {}).get("7", {}).get("images", [])
print(json.dumps({"shot": name, "size": f"{w}x{h}", "frames": 33, "seed": seed, "steps": 4, "cfg": 1.0, "sampler": "euler_ancestral",
                  "scheduler": "beta", "prompt": SHOTS[name], "negative": NEG, "seconds": el, "status": st.get("status_str"),
                  "n_frames_saved": len(imgs), "prefix": prefix,
                  "messages": [m for m in st.get("messages", []) if m[0] in ("execution_error",)]}))
