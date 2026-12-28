#!/bin/bash
# bash motor/bygg.sh 19   -> röst, film, omslag till ko/19/. Kräver motor/ep19/{script.json,scenes.js} och raden 'E19' i mall.py
set -e; cd "$(dirname "$0")"; N=$1; export ROST=${ROST:-/tmp/rost}; mkdir -p $ROST ../ko/$N
python3 -c "import kokoro_onnx,soundfile" 2>/dev/null || pip install --break-system-packages -q kokoro-onnx soundfile
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s $ROST/$f ] || curl -sSfL -o $ROST/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
[ -z "$BARA_FILM" ] && python3 tts.py ep$N
[ -n "$BARA_ROST" ] && exit 0
python3 rec.py ep$N video 0 & A=$!; python3 rec.py ep$N video 1 & B=$!; wait $A; wait $B
printf "file part0.mp4\nfile part1.mp4\n" > ep$N/l.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i ep$N/l.txt -i ep$N/mix.wav -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -af 'pan=stereo|c0=c0|c1=c0' -c:a aac -ar 48000 -b:a 192k -movflags +faststart -shortest ../ko/$N/video.mp4
python3 mall.py E$N && cp omslag/E$N.jpg ../ko/$N/omslag.jpg
ffprobe -v error -show_entries format=duration,size -of csv=p=0 ../ko/$N/video.mp4
