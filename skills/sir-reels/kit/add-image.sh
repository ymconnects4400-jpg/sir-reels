#!/bin/zsh
# Adds a ChatGPT picture to this reel project. zsh add-image.sh <picture file> <name>   -> images/<name>.png, used by photo('<name>', ...)
set -e; [[ "$2" =~ '^[A-Za-z0-9_-]+$' ]] || { echo "name: letters, numbers and - only"; exit 1 }
T=${REEL_HOME:-$HOME/.sir-reels}; mkdir -p $T images; [ $T/cutout -nt cutout.swift ] || swiftc -O cutout.swift -o $T/cutout 2>/dev/null
$T/cutout $1 images/$2.png
