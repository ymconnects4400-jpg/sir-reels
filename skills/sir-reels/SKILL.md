---
name: sir-reels
description: Make or change Instagram reels for sir (a CA/GST teacher) from his talking video or a script, in one fixed theme, with realistic pictures the user makes in ChatGPT from prompts this skill writes. Use for any new reel, motion graphics on sir's video, captions, reel storyboard, hook ideas, feedback on a reel, or reviewing Instagram Insights numbers for these reels.
---

# Sir's reels

The person giving instructions usually edits for sir. Reply in simple English, short, with times in the reel.

**First, read `PLAYBOOK.md` in this folder and `~/.sir-reels/my-rules.md`.** They come from real feedback and win over general editing advice. If they disagree, `my-rules.md` wins.

**Works on Windows and Mac.** Every step is `python reel.py <command>` (on a Mac use `python3`; on Windows `py` if `python` is not found). Put paths with spaces in quotes.

**New computer:** if `~/.sir-reels/venv` is missing, run `python kit/reel.py setup` from this folder and help the user install whatever it lists. On Windows, newly installed programs are only found after opening a new session.

## Workflow
1. **Set up:** `python kit/reel.py new <project folder>`, then run everything below inside that folder. Never render inside the skill folder or change the original video.
2. **Prepare:** `python reel.py prepare <video> <workdir>` (add start and length in seconds for a short test). Run it in the background and test 5 seconds first. On Windows allow roughly 10 to 30 minutes for a one-minute video, depending on the computer; if it stops, the same command continues.
3. **Transcribe:** `python reel.py transcribe <workdir>`, in the background. If the computer is too slow, set `REEL_MODEL=medium` and check the words more carefully. The first run downloads the speech model (about 3 GB); tell the user. It mishears words.
   Then run `python reel.py retakes <workdir>`. It lists lines said twice and long pauses. Many are normal repeats, and it can miss some, so read the whole transcript too. Suggest what to remove, with times and the reason, and cut only after a yes. Keep the last complete, clean take.
4. **Approval stop 1:** send all captions with times, plus 3 different openings (see below). Mark any word you are unsure of. Check every date, rate and law claim against an official source, and say plainly what has no source.
5. **Approval stop 2:** send the storyboard as a table: time, sir says, picture. Wait for a yes, unless told to go straight ahead.
6. **Pictures from ChatGPT:** read `IMAGES.md`. Send the prompts in one message, wait for the pictures or "skip", then add each with `python reel.py add-image <file> <name>`.
7. **Build:** copy `reels/_template.js` to `reels/<name>.js`. Reuse the drawings in `theme.js`; put new icons there in the same style.
8. **Look:** `python reel.py sheet <name> <workdir> hook:1.2 main:3 ...`, open `<workdir>/st.jpg`, and check every scene and moment of change. Fix before rendering.
9. **Render:** `python reel.py render <name> <workdir>`, in the background (1.6 seconds per second of reel on a fast Mac, slower on most laptops). Output: `out/<name>.mp4` and `-cover.jpg`.
10. **Check:** `python reel.py check <name> <workdir> <clip start>`. Fix every WARNING, or explain why it is harmless. Then look at frames from the finished file. You cannot hear it, so ask them to play it once.
11. **Never post or send the reel to anyone.** Hand over the file.

## Three openings
Write 3 clearly different ones for the first 3 seconds, for example a loss, a question and a surprising fact. For each give: the words on screen, the first picture, why someone would stay, and the second in the reel where the answer comes. Drop any that sir's video does not answer or that has no source. Recommend one and say why; the user chooses. After approval, build it and look at the first 3 seconds closely (`reel.py sheet` at 0, 0.5, 1, 1.5, 2 and 3 seconds): it must make sense with the sound off.

## After every reel (this is how the system improves)
- Each correction: fix the reel, add a line to the feedback log in `~/.sir-reels/my-rules.md`, and write it there as a rule. Do not edit this skill's own folder: updates replace it.
- New reusable icon, scene or script fix: keep it in `~/.sir-reels/extras/` with a one-line note in `my-rules.md`, and look there when starting a reel.
- Rules or icons that would help everyone: offer to add them to the skill's GitHub repository. Push only after a clear yes, and never include results, client names or private videos.
- When they send Insights numbers: fill the table, compare with sir's earlier reels, and suggest ONE change for the next reel. Do not claim a cause from one reel.

## Kit notes
- `theme.js`: colours, fonts, `line`, `tile`, `stamp`, `packet` (chips), `chocoPack`, `fmcgPack`, `ticket`, `padlock`, `calendar`, `board`, `bubble`, `tap`, `captions`, `presenter`, `photo` (ChatGPT pictures).
- Keep graphics in x 90 to 960 and y 250 to 1500; Instagram's buttons cover the rest.
- Dark (navy) part: run `python reel.py steady <workdir> <first frame> <last frame>` over it first, with about 10 extra frames each side.
- Sounds: thud, stamp, whoosh, swipe, pop, tick, low, swell, rattle, unlock, alert, send. All generated, so no copyright.
- `reels/example-expired-goods.js` is reel 1, for reference only. Its times fit only that recording.
- Needs: Windows 10/11 or macOS 14+, Python 3.9+, Node 20+, ffmpeg, Chrome (or Edge on Windows). A Mac also needs the Xcode command line tools. `reel.py setup` checks them.
- The person cutout uses Apple's detection on a Mac and the free MODNet model on Windows. If a cutout looks wrong, check the light and keep the background plain behind the hands.
