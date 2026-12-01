#!/bin/bash
# Assemble the 60 s movie: 6 scenes in order + dialogue track + ducked music.
# Usage: assemble.sh <clips_dir> <dialogue.wav or "orig"> <music.wav> <out.mp4>
set -e
C=$1; D=$2; M=$3; OUT=$4
T=$(mktemp -d)
# video: concat 6 scenes (each 10.08 s)
for i in 1 2 3 4 5 6; do echo "file '$(realpath $C/sc$i.mp4)'" >> $T/list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i $T/list.txt -an -c:v copy $T/video.mp4
if [ "$D" = "orig" ]; then
  ffmpeg -v error -y -f concat -safe 0 -i $T/list.txt -vn -ac 2 -ar 44100 $T/dlg.wav; D=$T/dlg.wav
fi
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/video.mp4)
# music ~ -17 dB under dialogue, ducked further while anyone speaks; fade out at end
ffmpeg -v error -y -i $T/video.mp4 -i "$D" -i "$M" -filter_complex "\
[1:a]aformat=sample_rates=44100:channel_layouts=stereo,asplit=2[d][sc];\
[2:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.14,atrim=0:$DUR[m];\
[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];\
[d][md]amix=inputs=2:normalize=0:duration=first,afade=t=out:st=$(echo "$DUR-1.2"|bc):d=1.2,alimiter=limit=0.95[a];\
[0:v]fade=t=out:st=$(echo "$DUR-0.8"|bc):d=0.8[v]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT.tmp.mp4"
ffmpeg -v error -y -i "$OUT.tmp.mp4" -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 44100 -c:a aac -b:a 192k -movflags +faststart "$OUT" && rm "$OUT.tmp.mp4"
rm -rf $T
