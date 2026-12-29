# sir-reels

A Claude Code skill that turns a talking video into an Instagram reel with motion graphics, Hindi and English captions, and one fixed theme. For realistic pictures, it writes a ChatGPT prompt, waits for you to send the picture back, and puts it in the reel.

**Mac only** (macOS 14 or newer). It uses Apple's person detection.

## Install
In Claude Code, run these one at a time:

```
/plugin marketplace add ymconnects4400-jpg/sir-reels
```
```
/plugin install sir-reels@sir-reels
```

Then start a new session and say: **"Set up the sir-reels skill"**. Claude checks your Mac and tells you what to install (Chrome, ffmpeg, Node, Xcode command line tools). The first video also downloads a speech model of about 3 GB, once.

## Use
Attach a video and say: **"Make a reel from this video"**.

1. Claude sends the captions and 3 different openings. Correct any wrong words.
2. Claude sends the storyboard. Approve it.
3. Claude sends ChatGPT prompts. Paste each into ChatGPT, then attach the pictures, or say "skip".
4. Claude makes and checks the reel, and gives you the file. It never posts anything.

Your feedback is saved on your own Mac in `~/.sir-reels/my-rules.md`, so updates never erase it.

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
Four editing ideas (compare three openings, never clip a word, keep captions off the mouth, keep the best take) were inspired by [Herk Edit Kit](https://github.com/nateherkai/herk-edit-kit). The code here is our own.
