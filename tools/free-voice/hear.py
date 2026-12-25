"""Writes down what a listener would hear, to catch wrong names and dates.  python3 hear.py voice.wav film.wav"""
import sys, sherpa_onnx, soundfile as sf
d = "sherpa-onnx-whisper-base.en/base.en-"
r = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx", decoder=d+"decoder.int8.onnx", tokens=d+"tokens.txt", num_threads=2)
for f in sys.argv[1:]:
    a, sr = sf.read(f, dtype="float32"); a = a if a.ndim == 1 else a.mean(1)
    s = r.create_stream(); s.accept_waveform(sr, a); r.decode_stream(s); print(f, "=>", s.result.text.strip())
