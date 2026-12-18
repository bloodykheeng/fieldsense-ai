# The SalesCore pitch deck (for Nexa AI)

`build.js` writes **SalesCore Field Force - Nexa AI.pptx** (15 slides, 16:9, SalesCore blue and orange, speaker notes on
every slide) from real screens of this prototype. The finished file lives outside this public repo:
`D:\coding\new wave\fieldsense ai\deck\`.

## Rebuild

1. Copy `build.js` and `shots.py` to a working folder and run `python shots.py`: it renders the screenshots at 2x
   into `img/` beside them (headless Chrome; web 1920x1080, phones 360x800) and the mark as `mark.png` from the same
   vectors as `_src/kit.py` (it needs an `img/mark.html` showing `mark.svg` at 512x512).
2. `npm install pptxgenjs`, then
   `NODE_PATH=<that node_modules> SKILL_DIR=<the pptx skill folder> node build.js "<output .pptx>"`
   (the pptx skill's `scripts/apply_theme.js` writes the theme colours).
3. Check: the skill's `scripts/office/validate.py` must pass; render every slide through PowerPoint
   (`Slides.Item(i).Export(path, "PNG", 1600, 900)` over COM) and look at each one.

## Content rules (docs/decisions.md, docs/review-of-nexa-deck.md)

- Nexa AI's storyline; only what exists is drawn or claimed as existing.
- Unbuilt items are on the "Tailored on request" slide (AI insights, mobile money, core banking / ERP / CRM,
  e-signatures, face verification, incentive rules).
- Tracking = GPS-verified visits; no live tracking.
- Two slots are left for Nexa AI to fill: the setup fee (slide 14) and the contact line (slide 15).
- The pitch (docs/decisions.md, 1 Dec 2026): the software is ready today; after a yes, week one learns the client's
  process, the month fits it, and it goes live. A live demo before signing, no proof of concept. Only what the base
  really has is listed as built (slide 12).
