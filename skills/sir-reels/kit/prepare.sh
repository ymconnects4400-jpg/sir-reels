#!/bin/zsh
# Prepares sir's recording. zsh prepare.sh <video> <workdir> [start seconds] [length seconds]
set -e; V=${1:A}; mkdir -p $2; D=${2:A}; H=${0:A:h}; cut=(); [ -n "$3" ] && cut=(-ss $3 -t ${4:-9999})
mkdir -p $D/f $D/m $D/s
rm -f $D/sdr.mov; avconvert --preset Preset1920x1080 --source $V --output $D/sdr.mov >/dev/null      # iPhone HDR to normal colour
ffmpeg -y -loglevel error $cut -i $D/sdr.mov -r 30 -q:v 3 -start_number 0 $D/f/%05d.jpg & 
ffmpeg -y -loglevel error $cut -i $V -vn -ac 1 -ar 48000 $D/a48.wav & wait
ffmpeg -y -loglevel error -i $D/a48.wav -ar 16000 $D/a.wav
[ -x $D/matte ] || swiftc -O $H/matte.swift -o $D/matte 2>/dev/null
cd $D; for i in f/*.jpg; do [ -f m/${${i:t}:r}.png ] || echo $i; done > need.txt; [ -s need.txt ] && xargs -n 200 -P 3 ./matte m < need.txt
${REEL_HOME:-$HOME/.sir-reels}/venv/bin/python $H/soft.py $D
echo "frames $(ls f | wc -l) cutouts $(ls m | wc -l) masks $(ls s | wc -l)  (all three must match)"
