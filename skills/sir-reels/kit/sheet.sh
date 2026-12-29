#!/bin/zsh
# Test sheet of chosen moments. zsh sheet.sh <reel> <workdir> scene:seconds ...   -> <workdir>/st.jpg
set -e; R=$1; D=$2; shift 2; rm -f $D/still-*(N); node render-voice.mjs $R $D "$@"
c=$(( $# < 6 ? $# : 6 )); ffmpeg -y -loglevel error -framerate 1 -i $D/still-%02d.jpg -vf "scale=330:-1,tile=${c}x$(( ($# + c - 1) / c )):padding=6" -frames:v 1 $D/st.jpg
