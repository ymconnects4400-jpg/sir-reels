# sir-reels

Two Claude Code skills:
- **sir-reels**: teaching reels (CA, GST) from sir's talking video.
- **ymconnects-reels**: reels for ymconnects.com, with real website screens, logo reveal and music.

The first skill turns a talking video into an Instagram reel with motion graphics, Hindi and English captions, and one fixed theme. For realistic pictures, it writes a ChatGPT prompt, waits for you to send the picture back, and puts it in the reel.

Works on **Windows 10/11** and **Mac** (macOS 14 or newer).

## Install
In Claude Code, run these one at a time:

```
/plugin marketplace add ymconnects4400-jpg/sir-reels
```
```
/plugin install sir-reels@sir-reels
```

Then start a new session and say: **"Set up the sir-reels skill"**. Claude checks your computer and tells you what to install (Python, Node, ffmpeg, Chrome or Edge, and on a Mac the Xcode command line tools). Open a new session after installing them. The first video also downloads a speech model of about 3 GB, once.

## Use
Connect one folder and say: **"Make a reel from this video"** or **"Make a YMConnects reel"**. Claude makes four folders inside it: `raw files`, `references`, `sound effects`, `exported files`. Put sir's video in `raw files`.

1. Claude sends the captions and 3 different openings. Correct any wrong words.
2. Claude sends a detailed storyboard page with pictures. Approve it, or say the scene number and the change. Nothing is made before your yes.
3. Claude sends ChatGPT prompts. Paste each into ChatGPT, then attach the pictures, or say "skip".
4. Claude makes and checks the reel, and gives you the file. It never posts anything.

Your feedback is saved on your own computer in `~/.sir-reels/my-rules.md`, so updates never erase it.

## Update
Run these one at a time:

```
/plugin marketplace update sir-reels
```
```
/plugin update sir-reels@sir-reels
```

Then start a new session.

## Change the look
Colours and fonts are at the top of `skills/sir-reels/kit/theme.js`.

## Thanks
Person cutout on Windows: [MODNet](https://github.com/ZHKKKe/MODNet) (Apache 2.0). Face detection: [YuNet](https://github.com/opencv/opencv_zoo) (MIT). Speech: Whisper.

Four editing ideas (compare three openings, never clip a word, keep captions off the mouth, keep the best take) were inspired by [Herk Edit Kit](https://github.com/nateherkai/herk-edit-kit). The code here is our own.
