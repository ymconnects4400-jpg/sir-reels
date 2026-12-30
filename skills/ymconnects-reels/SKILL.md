---
name: ymconnects-reels
description: Make or change Instagram reels for YMConnects (ymconnects.com, the networking platform for the CA community), with real website screens as motion graphics, the YMConnects logo and colours, music, and a storyboard approved before editing. Use for any YMConnects reel, launch video, feature video, website motion graphics, or feedback on such a reel. For sir's GST and CA teaching reels use sir-reels instead.
---

# YMConnects reels

The team is new to this. Reply in simple English, short, one step at a time, with times in the reel. Never show commands or error text to them; run things yourself and say the result in one line.

**First read `~/.sir-reels/my-rules.md`.** It holds feedback and wins over this file.

## Step 1: the folder (always first)
If no folder is connected, ask the user to connect one before anything else ("Please connect one folder for this reel, then I will set it up"). Then run `python3 ../sir-reels/kit/reel.py folders "<their folder>"` from this skill's folder (on Windows `python`). It makes four folders if missing and lists what is inside:
- `raw files`: sir's videos, script or voice note
- `references`: reels or screenshots they like
- `sound effects`: licensed songs or sounds, if any
- `exported files`: the finished reel goes here

Then tell them exactly what is still missing, in this order, and wait: (1) sir's video and the order if there is more than one, (2) script or main message, (3) anything to show from the website, (4) reference reel, optional, (5) licensed song, optional. Do not ask for website passwords. Never ask for real member data.

## Step 2: understand
1. New computer: `python3 ../sir-reels/kit/reel.py setup`.
2. `python3 kit/ym.py new "<their folder>/reel"`, then work inside it with `python3 ym.py ...`. Never change the original videos.
3. `transcribe` each video. Read all of it and compare it with the script. Mark words you are unsure of; use the script's spelling.
4. Ask only what you cannot find out yourself.

## Step 3: website screens (always the real website, never invented screens)
- Public pages: `python3 ym.py capture-live / /referrals`. Opens pages only: no login, form or click.
- After login: `python3 ym.py capture-app "<site code folder>"`. It builds a private offline copy and signs in as a made-up member. Nothing reaches the real site or any member. Tell the user this in one line, because they will ask.
- Look at every picture. Only sample names (Rohit Verma, Priya Sharma) may appear. Never open `.env` files, member lists or the live database.
- No site code on this computer: ask for screenshots with names and phone numbers hidden, or use public pages only.

## Step 4: storyboard, then STOP
Copy `reels/example-board.json`, fill **every** scene, then `python3 ym.py storyboard <board.json> "<their folder>/storyboard.html"` and send the page. Each scene needs: name, time, sir's words, what you see, how it moves, music and sound, why, and a picture (video frame, website capture, or a still from `sheet`). For stills in the reel's own scenes, build and test with `sheet`; do not make the full video yet.
- Give 3 different openings and recommend one. For a big reel give 2 storyboards.
- List what you want to cut, with times and the reason.
- Send a voice and music preview if you can, and a short clip of the logo reveal. They care about both.
- **Do not make the final reel before a clear yes.** If anything big changes after the yes, show the storyboard again.

## Step 5: build
1. **Cut:** write a plan with the clips in order (see the top of `cut.py`), then `cut`. Join only in silence. It also cleans and lifts quiet voices.
2. **Empty gaps:** `gaps <workdir>`. Remove empty ones by splitting the clip in the plan, and leave about 0.2 s. Keep planned pauses. Do this BEFORE placing scenes, so times stay right. Change to a closer or wider shot at each visible trim (`SHOTS` in the example), and when one shot of sir runs over about 5 seconds.
3. **Cards and labels:** edit `L` in `layers.mjs`, then `layers`.
4. **Scenes:** copy `reels/example-launch.js`, using the parts in `brand.js`: `phone`, `page`, `lift`, `touch`, `logoDraw`, `sirFull`, `sirPip`, `pop`, `flow`, `captions`.
5. **Music:** `music <workdir> music.json` makes an original track. Times: `stop` (questions end), `calm`, `logo`, `drop` (website opens), `end` (end card), `dur`. Choose `bpm` so `drop` to `end` is a whole number of beats. If they gave a licensed song, save it as `<workdir>/music.wav` instead.
6. `sheet` with times from every scene plus 0, 0.5, 1, 1.5, 2 and 3. Look at it. Fix. Repeat.
7. `render` in the background, then `check`. Fix each WARNING or say why it is harmless. Look at frames from the finished file. Transcribe the final voice once more to prove no word was lost.
8. Put the MP4 and cover in `exported files`. You cannot hear it, so ask them to play it once with earphones. **Never post or send it.**

## Rules from feedback
1. The first frame already shows the question or hook, readable with sound off.
2. The logo gets its own moment: ring draws, Y and M drop in, the name opens, then it rests about 0.8 s before moving. Use the real logo on a light background only.
3. Show the dashboard after login, not only public pages: login, dashboard, one real action, result.
4. Music matters: quiet problem, a rise, a big logo moment, a beat for the website, a proper ending.
5. No empty, silent gaps and no very long single shot. No word is ever clipped.
6. Questions asked at the start are answered on screen before the end.
7. Say only what is true today. The community is new: no member numbers, no "all over India", unless the user confirms it.
8. Captions show sir's own words. Labels may be short, but add no new claim.
9. Graphics stay in x 90 to 960 and y 230 to 1560. Cards never cover sir's face; captions never touch the phone.
10. Classy means few things at once: one idea per scene, soft movement, brand blue with a little coral.

## After every reel
Add each correction to `~/.sir-reels/my-rules.md` as a rule under "YMConnects". Do not edit this folder for that: updates replace it. If a rule would help the whole team, offer to add it here; push only after a clear yes.
