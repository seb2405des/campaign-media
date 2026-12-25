# Free narrator for our clips

English voice, no graphics card, no credits. Tested on 25 December 2026 on a machine with 2 processors and 7 GB of memory: the eight lines of a 21-second film took 22 seconds to record.

## Set up (once)

```
pip install kokoro-onnx soundfile sherpa-onnx
curl -L -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -L -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
curl -L -o w.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2
tar xjf w.tar.bz2
```

About 330 MB, 28 MB and 200 MB. All three come from GitHub, so they download from Claude's workspace too. In Claude's workspace, `pip` needs `--break-system-packages`.

## Use

```
python3 say.py example-boxing.json af_heart voice.wav     # record
sh mix.sh film.mp4 voice.wav film-with-voice.mp4          # lay it over the film's own sound
ffmpeg -i film-with-voice.mp4 -ac 1 -ar 16000 check.wav
python3 hear.py check.wav                                 # what a listener would understand
```

- Voices used so far: `af_heart` (woman), `am_michael` (man), both American. British: names starting `bf_` and `bm_`, with `"lang": "en-gb"` in the file.
- There are also French, Spanish, Italian, Portuguese, Hindi, Japanese and Chinese voices, not tested here. **No Thai.**
- If a name comes out wrong, write it the way it sounds: "Eenoway" for Inoue, "Doobwah" for Dubois.
- `TOO LONG` means the line does not fit its slot even at 1.4 times the speed: shorten the sentence.

Licences: Kokoro model Apache 2.0, kokoro-onnx code MIT. The model files are not stored here.
