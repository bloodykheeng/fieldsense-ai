# Handoff — SalesCore: own brand, deck pitched as "ready today, fitted in a month", presenter's briefing
_Date: 2026-12-01 17:55 · Author: Claude_

## Goal
Put SalesCore in its own brand (Eisah sent salescoresuite.com), make the deck convince a client that the software
exists and is fitted to them in about a month, and add a presenter's briefing like the earlier prototype's.

## Status
Done. Everything committed and pushed to `main`; Vercel serves it at https://sales-core-field-force.vercel.app.

## What changed
- **Brand** (`_src/kit.py`, `theme.py`, `web.py`, `mobile.py`, `build.py`): blue `#044994` (BRAND), orange `#F18514`
  (YELLOW slot, also `ORANGE`), "Sales" blue and "Core" orange; `triangle()` draws their logo as vectors (blue tile,
  white rising chart line with three points, orange arrow); phone hero card blue with orange highlights; dark mode
  keeps the orange and lifts the blue. `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`, `og-image.png`
  regenerated; `_src/og.html` is their source.
- **Deck** (`_deck/build.js`, `_deck/shots.py`, `_deck/README.md`): 15 slides in blue and orange; no proof of concept;
  new slide 12 "Ready today, fitted to you" (built today vs fitted in the first month); slide 13 "From yes to live in
  about a month" (Learn, Fit, Test and train, Go live); pricing and next steps offer a live demo before signing;
  speaker notes coach confidence; the cover has its own COVER layout (no empty "Title" box while editing).
  Output: `D:\coding\new wave\fieldsense ai\deck\SalesCore Field Force - Nexa AI.pptx` (outside the repo).
- **Presenter's briefing**: [BRIEFING.md](../../BRIEFING.md) and `_src/briefing.py` → `briefing.html`
  (served at `/briefing.html`): the 30-second version, the pitch, words, driving the prototype, three sectors, who is
  who, a 15-minute walkthrough with screen links, what you can promise (built / fitted / on request), questions to
  ask, likely questions, watch-outs.
- **Fix**: Distribution and NGO phone homes had a calculator button opening the *loan* calculator; now a search
  button opening their list (`home_top(tool=, tool_link=)`).
- Docs: `CLAUDE.md`, `README.md`, `docs/decisions.md` (three new rows), `docs/brainstorm.md`.

## Uncommitted / in-flight
None — all committed and pushed.

## Next steps
1. **A SalesCore demo system for the "live demo on your phones" the deck promises.** The working system today is the
   lender's (its names and colours); a SalesCore-branded test instance (API, web, Android build) is needed before the
   first client demo. Ask the user before starting: it is a rebrand of the base, not a prototype change.
2. Nexa AI fills the two deck placeholders: setup fee (slide 14) and contact line (slide 15).
3. Screens still show a few things that are "on request" (face match and credit check on W08, ID check on M11,
   integrations on W13, "Continue with Microsoft" on W00); the briefing's watch-outs tell presenters what to say.
   Decide with the user whether to relabel them on the screens.
4. Staff and application IDs on some screens start with `LU-` (e.g. `LU-0142`, `LU-APP-...`), left over from the
   lender's prototype; consider a neutral prefix (`SC-`).

## Decisions settled this session
- **SalesCore's own brand replaces Nexa's colours**: taken from salescoresuite.com (CSS variables and logo pixels).
  Only the logo and colours were taken: the site reads as a quick template (links to `#`, a card repeated nine times,
  an unset WhatsApp widget), so its words are not a source. The user: "this is for logo and colours... be wise";
  the site is "the latest".
- **The pitch is "ready today, fitted in about a month"**: week one learns the client's process, weeks two and three
  fit it, week four tests and trains, then live. A live demo on their phones before signing replaces the two-week
  proof of concept. The user: the client must be "very confident that the software is available, and the reason to
  interview them is just to make a few tweaks". Rejected: the POC (it implies the product still has to prove itself).
- **Only what the base really has is listed as built** (slide 12, briefing §8); orders, surveys and the client's own
  forms are "fitted"; AI, mobile money, ERP, e-signatures, face and ID checks, iPhone, live tracking are "on request".
- **The briefing is written for presenters and free of internal names**, because `briefing.html` is public.

## Still open
| Question | Blocks | Recommendation |
| --- | --- | --- |
| Build a SalesCore-branded demo system? | The live demo the deck promises | Yes, before the first client meeting; a rebrand of the base on the test server |
| Relabel "on request" items on screens (W08, M11, W13, W00)? | Nothing; presenters are coached | Add a small "on request" tag, like the deck's |
| Is the lender's system "in use" enough to say so? | Wording in the briefing | The briefing says "built and working"; don't name the lender |

## Gotchas & context
- Bash heredocs that contain apostrophes inside a `<<'EOF'` block failed twice in this shell; write Python helpers
  with the Write tool and run them.
- The deck builds from a scratch copy that has `node_modules` and `img/`; see `_deck/README.md` (copy `build.js` and
  `shots.py`, run `python shots.py`, then `node build.js`, `validate.py`, render through PowerPoint COM).
- python-pptx reports "no title" on pptxgenjs slides because the `<p:ph>` tag spans lines; the XML is fine.
- `.vercelignore` keeps `*.md`, `docs/`, `_src/`, `_deck/`, `.claude/` off the site; `briefing.html` is public.

## Where the record lives
- Docs: `docs/decisions.md`, `BRIEFING.md`, `README.md`, `CLAUDE.md`, `_deck/README.md`.
- Session transcript: `~/.claude/projects/d--coding-new-wave-letshego-letshego-workspace/d6e6598b-614e-431d-ad44-5d70d396cdff.jsonl`.
  **Grep it, never read it whole.**

## How to verify
- `cd _src && python build.py` (ends with "Text check: no problems.") and `python briefing.py`.
- Open https://sales-core-field-force.vercel.app and `/briefing.html`; the sector switch, D (dark), H (hotspots).
- Deck: `validate.py` passes; render slides through PowerPoint and look at each.
