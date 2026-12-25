#!/bin/sh
# Puts the voice over a film: the film's own sound drops while someone speaks. The picture is not touched.
#   sh mix.sh film.mp4 voice.wav out.mp4
ffmpeg -y -loglevel error -i "$1" -i "$2" -filter_complex "[1:a]aresample=48000,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=4,pan=stereo|c0=c0|c1=c0,asplit=2[v][k];[0:a]aresample=48000,volume=0.75[b];[b][k]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=250[d];[d][v]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$3"
