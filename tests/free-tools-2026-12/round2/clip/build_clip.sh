#!/bin/bash
# Assemble the free-tools test clip (10 s, 1080x1920) with ffmpeg only.
# Inputs: Wan 2.2 TI2V-5B shots (official, Apache 2.0), VoxCPM2 Thai voice (Apache 2.0), ACE-Step 1.5 music (MIT).
# Paths are relative to the workspace it was built in: shots in ../video2, voice in ../voice2, music in ../music2.
set -e
cd "$(dirname "$0")"
V=../video2                     # rendered shots (24 fps, 704x1280)
VOICE=../voice2/A_url_as_written__warm_young_woman__seed55.wav
MUSIC=../music2/ace-step_30s_seed404.wav
F_TH='C\:/Windows/Fonts/LeelawUI.ttf'
F_THB='C\:/Windows/Fonts/LeelaUIb.ttf'
F_EN='C\:/Windows/Fonts/segoeuib.ttf'
printf '6 ศึกชิงแชมป์โลก' > t_head.txt
printf 'ชกวันไหน ดูช่องไหน' > t_sub.txt

# end-card background: last frame of the city shot, blurred and darkened
ffmpeg -loglevel error -y -sseof -0.05 -i $V/5b_shot2_city_square_704x1280_49f_seed4242.mp4 -frames:v 1 -update 1 endbg.png

SC="scale=1080:1920:flags=lanczos,setsar=1,fps=24"
ffmpeg -loglevel error -y \
  -i $V/5b_shot2_city_square_704x1280_49f_seed4242.mp4 \
  -i $V/5b_shot1_phone_sofa_704x1280_49f_seed4242.mp4 \
  -i $V/5b_shot1_phone_sofa_704x1280_49f_seed1111.mp4 \
  -loop 1 -t 4 -i endbg.png \
  -i "$MUSIC" -i "$VOICE" \
  -filter_complex "
    [0:v]trim=0:2,setpts=PTS-STARTPTS,$SC[a];
    [1:v]trim=0:2,setpts=PTS-STARTPTS,$SC,eq=brightness=0.04:gamma=1.15[b];
    [2:v]trim=0:2,setpts=PTS-STARTPTS,$SC,eq=brightness=0.04:gamma=1.15[c];
    [3:v]$SC,boxblur=20:2,eq=brightness=-0.18,setpts=PTS-STARTPTS[d];
    [a][b][c][d]concat=n=4:v=1:a=0,format=yuv420p,
      fade=t=in:st=0:d=0.4,
      drawtext=fontfile='$F_THB':textfile=t_head.txt:text_shaping=1:fontsize=96:fontcolor=white:shadowcolor=black@0.7:shadowx=3:shadowy=3:x=(w-tw)/2:y=h*0.70:enable='between(t,2.15,6)':alpha='min(1,(t-2.15)/0.3)',
      drawtext=fontfile='$F_TH':textfile=t_sub.txt:text_shaping=1:fontsize=84:fontcolor=white:x=(w-tw)/2:y=760:enable='gte(t,6.2)':alpha='min(1,(t-6.2)/0.4)',
      drawtext=fontfile='$F_EN':text='eventglobe.app':fontsize=120:fontcolor=0x4fd8ff:x=(w-tw)/2:y=900:enable='gte(t,6.5)':alpha='min(1,(t-6.5)/0.4)',
      drawtext=fontfile='$F_EN':text='AI-generated':fontsize=34:fontcolor=white@0.75:x=w-tw-40:y=h-80,
      fade=t=out:st=9.6:d=0.4[v];
    [4:a]atrim=0:10,asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,
      volume='if(between(t,2.2,7.9),0.4,1)':eval=frame,afade=t=out:st=8.4:d=1.6[m];
    [5:a]aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-16:TP=-2,adelay=2250|2250,apad[vo];
    [m][vo]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5,atrim=0:10[au]
  " -map "[v]" -map "[au]" -t 10 -r 24 -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart free_tools_test_clip_v1.mp4
echo built
