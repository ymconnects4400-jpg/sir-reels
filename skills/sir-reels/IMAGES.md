# Realistic pictures from ChatGPT

Code-drawn icons are good for simple ideas (arrow, calendar, lock, stamp). For real things (a chips packet, a factory, a pile of cash, a machine) ask the user to make a picture in ChatGPT. Never pretend a drawn icon is realistic.

## When to ask
After the storyboard is approved and before building. Choose the 2 to 5 moments where a real picture helps most, normally the hook first. Send **all prompts in one message**, then wait. Offer "skip": then use a drawn icon.

## Message to send
> I need N pictures. For each one: open ChatGPT, paste the prompt, download the picture and attach it here. Say "skip" for any you don't want.
>
> **1. `chips-packet`**, used at 0:07 when sir says "goods expire"
> (prompt in its own code block, so it can be copied)

## Prompt pattern (fill the brackets)
```
Create one realistic product-style image of [OBJECT, with colour and condition]. Single object, centred, whole object visible with space around it, [front / three-quarter] view. Soft studio light from the top left, sharp detail, clean and premium look. Colours that suit deep blue #1650C4 and coral #E3575F. Transparent background (PNG). No shadow on the ground, no text, no letters, no logo, no brand name, no people, no hands. Square, 1024x1024.
```
- For the second picture onwards, add: "Same lighting, camera angle and style as the previous image", and ask the user to stay in the same chat, so the set matches.
- No real brands, real people, government emblems, currency close-ups that copy real notes, or official-looking documents.
- Words such as EXPIRED, HOLD or prices are added by our theme (`stamp`, `label`), never by ChatGPT. It misspells Hindi.
- Full background scene instead of an object: ask for 9:16 vertical, and leave the upper middle calm for text.

## When the picture comes back
1. `python reel.py add-image <file> <name>` in the project folder. It keeps real transparency or removes a plain background. On Windows the background must be transparent or one plain colour, with no gradient.
2. **Open `images/<name>.png` and look at it:** right object, clean edge, no invented text or logo, no painted checkerboard. If it is wrong, send a corrected prompt that names the exact problem.
3. Use it: `photo('chips-packet', 525, 480, u, 7.4, { s: 1.1, label: 'Chips' })`. A `stamp(...)` can go on top.
4. Until it arrives, test sheets show a dashed box with its name. A full render stops if a picture is missing.
5. Good pictures can be reused: keep a copy in `~/.sir-reels/images/`, and check there before asking for a new one.
