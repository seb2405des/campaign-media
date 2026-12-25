# usage: step23_video.py MODEL SHOT WIDTH HEIGHT FRAMES SEED [UPSCALE]
#   MODEL: aio  = Phr00t Rapid AllInOne v10 T2V (4 steps, cfg 1, euler_ancestral/beta, 16 fps)
#          5b   = official Wan 2.2 TI2V-5B, Comfy-Org repack (30 steps, cfg 5, uni_pc/simple, shift 8, 24 fps)
#   UPSCALE: optional "x2" = run every frame through RealESRGAN_x2plus after decoding
# ComfyUI must be running on 127.0.0.1:8188 (started with --lowvram).
import json, sys, time, urllib.request

SHOTS = {
    "shot1_phone_sofa": "Close-up of two adult hands holding a smartphone on a sofa in a dim living room in the evening, soft flickering light from a television off-screen lights the hands, the phone screen glows softly and is blurred and unreadable, no face visible, cozy, cinematic, shallow depth of field, realistic film look.",
    "shot2_city_square": "An empty city square at night, wet paving stones reflecting lights, a large outdoor video screen glowing far away and out of focus, slow steady camera push forward, no people, cinematic, realistic film look, soft bokeh lights.",
}
NEG = "text, letters, readable writing, logo, watermark, brand, face, people, child, distorted hands, extra fingers, extra hands, low quality"

model, shot, w, h, frames, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
upscale = sys.argv[7] if len(sys.argv) > 7 else ""
prefix = f"{model}_{shot}_{w}x{h}_{frames}f_seed{seed}{'_up' + upscale if upscale else ''}"

if model == "aio":
    cfg = dict(steps=4, cfg=1.0, sampler="euler_ancestral", scheduler="beta", fps=16)
    wf = {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "wan2.2-t2v-rapid-aio-v10.safetensors"}},
        "4": {"class_type": "EmptyHunyuanLatentVideo", "inputs": {"width": w, "height": h, "length": frames, "batch_size": 1}},
    }
    m, clip, vae = ["1", 0], ["1", 1], ["1", 2]
elif model == "5b":
    cfg = dict(steps=30, cfg=5.0, sampler="uni_pc", scheduler="simple", fps=24)
    wf = {
        "10": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_ti2v_5B_fp16.safetensors", "weight_dtype": "default"}},
        "11": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
        "12": {"class_type": "VAELoader", "inputs": {"vae_name": "wan2.2_vae.safetensors"}},
        "13": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["10", 0], "shift": 8.0}},
        "4": {"class_type": "Wan22ImageToVideoLatent", "inputs": {"vae": ["12", 0], "width": w, "height": h, "length": frames, "batch_size": 1}},
    }
    m, clip, vae = ["13", 0], ["11", 0], ["12", 0]
else:
    sys.exit("model must be aio or 5b")

wf.update({
    "2": {"class_type": "CLIPTextEncode", "inputs": {"text": SHOTS[shot], "clip": clip}},
    "3": {"class_type": "CLIPTextEncode", "inputs": {"text": NEG, "clip": clip}},
    "5": {"class_type": "KSampler", "inputs": {"model": m, "positive": ["2", 0], "negative": ["3", 0], "latent_image": ["4", 0],
          "seed": seed, "steps": cfg["steps"], "cfg": cfg["cfg"], "sampler_name": cfg["sampler"], "scheduler": cfg["scheduler"], "denoise": 1.0}},
    "6": {"class_type": "VAEDecode", "inputs": {"samples": ["5", 0], "vae": vae}},
})
img = ["6", 0]
if upscale == "x2":
    wf["20"] = {"class_type": "UpscaleModelLoader", "inputs": {"model_name": "RealESRGAN_x2plus.pth"}}
    wf["21"] = {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["20", 0], "image": img}}
    img = ["21", 0]
wf["7"] = {"class_type": "SaveImage", "inputs": {"images": img, "filename_prefix": prefix}}

req = urllib.request.Request("http://127.0.0.1:8188/prompt", data=json.dumps({"prompt": wf}).encode(),
                             headers={"Content-Type": "application/json"})
resp = json.load(urllib.request.urlopen(req))
if "prompt_id" not in resp:
    print(json.dumps({"prefix": prefix, "status": "rejected", "error": resp})); sys.exit(1)
pid = resp["prompt_id"]
t = time.time()
hist = {}
while time.time() - t < 3600:
    time.sleep(3)
    hist = json.load(urllib.request.urlopen(f"http://127.0.0.1:8188/history/{pid}"))
    st = hist.get(pid, {}).get("status", {})
    if st.get("completed") or st.get("status_str") in ("success", "error"):
        break
st = hist.get(pid, {}).get("status", {})
imgs = hist.get(pid, {}).get("outputs", {}).get("7", {}).get("images", [])
errs = [m[1].get("exception_message", "")[:300] for m in st.get("messages", []) if m[0] == "execution_error"]
print(json.dumps({"model": model, "shot": shot, "size": f"{w}x{h}", "frames": frames, "fps": cfg["fps"], "seed": seed,
                  "steps": cfg["steps"], "cfg": cfg["cfg"], "sampler": cfg["sampler"], "scheduler": cfg["scheduler"],
                  "upscale": upscale or None, "prompt": SHOTS[shot], "negative": NEG, "seconds": round(time.time() - t, 1),
                  "status": st.get("status_str"), "n_frames_saved": len(imgs), "prefix": prefix, "errors": errs}))
