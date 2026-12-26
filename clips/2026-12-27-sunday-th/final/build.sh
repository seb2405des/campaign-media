#!/bin/bash
# Sunday 27 Dec Thai clip, free pipeline. Segments -> seg/, joined with concat (-c copy), sound added with -c:v copy.
set -e
M=/home/claude/campaign-media/clips/2026-12-27-sunday-th
ENC="-c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -r 30 -an"
film(){ # in overlay frames out
  ffmpeg -loglevel error -y -i "$1" -loop 1 -i "$2" -filter_complex "[0:v]fps=30,scale=1080:1964:flags=lanczos,crop=1080:1920,eq=brightness=0.02:saturation=1.08[v];[v][1:v]overlay=0:0,format=yuv420p[o]" -map "[o]" -frames:v $3 $ENC seg/$4.tmp.mp4 && mv seg/$4.tmp.mp4 seg/$4.mp4; }
still(){ # png frames out  (slow push-in)
  ffmpeg -loglevel error -y -framerate 30 -loop 1 -i "$1" -vf "scale=2160:3840:flags=lanczos,zoompan=z='1+0.035*on/$2':x='iw/2-(iw/zoom/2)':y='ih*0.42-(ih/zoom*0.42)':d=1:s=1080x1920:fps=30,format=yuv420p" -frames:v $2 $ENC seg/$3.tmp.mp4 && mv seg/$3.tmp.mp4 seg/$3.mp4; }
film $M/video/5b_sunB_back_sofa_tv_704x1280_49f_seed4242.mp4 frames/t1.png 61 v1
film $M/video/5b_sunA_hands_phone_sofa_704x1280_49f_seed${ASEED:-4242}.mp4 frames/t1.png 26 v2
still frames/page-2.png 80 v3
still frames/page-3.png 94 v4
still frames/page-4.png 70 v5
film $M/video/5b_sunC_thumb_tap_704x1280_49f_seed4242.mp4 frames/t6.png 61 v6
film $M/video/5b_sunD_phone_table_snacks_704x1280_49f_seed4242.mp4 frames/t7.png 40 v7
still frames/page-5.png 60 v8
printf "file 'seg/v%s.mp4'\n" 1 2 3 4 5 6 7 8 > list.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i list.txt -c copy out/picture.mp4
V=$M/voice/levelled
ffmpeg -loglevel error -y -i out/picture.mp4 -i $V/L1.wav -i $V/L2.wav -i $V/L3.wav -i $V/L5.wav -i $V/L6.wav -i $M/music/music_30s_seed404.wav -filter_complex \
"[1:a]adelay=150:all=1[a1];[2:a]adelay=2950:all=1[a2];[3:a]adelay=5620:all=1[a3];[4:a]adelay=8750:all=1[a4];[5:a]adelay=11100:all=1[a5];\
[a1][a2][a3][a4][a5]amix=inputs=5:normalize=0,volume=1.6[vo];\
[6:a]atrim=0:16.4,afade=t=in:d=0.2,afade=t=out:st=15.75:d=0.65,volume=0.24[mu];\
[vo][mu]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t 16.4 -movflags +faststart out/eventglobe-sunday-th-v2.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 out/eventglobe-sunday-th-v2.mp4
