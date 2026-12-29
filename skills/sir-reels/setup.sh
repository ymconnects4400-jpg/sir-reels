#!/bin/zsh
# One-time setup on a new Mac. zsh setup.sh   (safe to run again)
H=${REEL_HOME:-$HOME/.sir-reels}; D=${0:A:h}; miss=0; mkdir -p $H
need() { if eval "$2" >/dev/null 2>&1; then echo "ok       $1"; else echo "MISSING  $1  ->  $3"; miss=1; fi }
[ "$(uname)" = Darwin ] || { echo "This skill needs a Mac: it uses Apple's person detection."; exit 1 }
need "macOS 14 or newer" '[ $(sw_vers -productVersion | cut -d. -f1) -ge 14 ]' "update macOS"
need "Google Chrome" '[ -x "${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}" ]' "https://www.google.com/chrome"
need "Xcode command line tools" 'xcode-select -p && xcrun --find swiftc' "xcode-select --install"
need "ffmpeg" 'command -v ffmpeg && command -v ffprobe' "brew install ffmpeg"
need "Node 20 or newer" '[ $(node -p "process.versions.node.split(\".\")[0]") -ge 20 ]' "brew install node"
need "Python 3" 'python3 --version' "brew install python"
[ $miss = 1 ] && { echo "\nInstall what is missing, then run this again."; exit 1 }
if [ ! -x $H/venv/bin/python ]; then
  if ~/reel-tools/venv/bin/python -c 'import faster_whisper,numpy,PIL' 2>/dev/null; then ln -sfn ~/reel-tools/venv $H/venv; else python3 -m venv $H/venv; fi
fi
$H/venv/bin/python -c 'import faster_whisper,numpy,PIL' 2>/dev/null || $H/venv/bin/pip install -q faster-whisper numpy pillow || exit 1
[ -e $H/large-v3 ] || [ ! -d ~/reel-tools/models/large-v3 ] || ln -sfn ~/reel-tools/models/large-v3 $H/large-v3
[ -f $H/my-rules.md ] || cat > $H/my-rules.md <<'R'
# My reel rules, feedback and results
Private to this Mac. Newer rules here win over the shared PLAYBOOK.md.

## My rules

## Results
| Reel | Length | Hook | Skip rate | Avg watch time | Sends / reach | Likes / reach | Saves | Follows | Lesson |
|---|---|---|---|---|---|---|---|---|---|

## Feedback log
R
echo "ok       Python tools"; echo "\nReady. The first transcription downloads the speech model once (about 3 GB)."
