# FieldSense AI (formerly SalesCore): prototype (agent notes)

**Start every session here, then the newest note in `.claude/handoffs/` (`/handoffpass`), then
[docs/decisions.md](docs/decisions.md).** `/handoff` writes a new note when a session ends.

## Renamed, and a client edition (18 Dec 2026)

- **SalesCore is now FieldSense AI** (the client partner's request). Renamed in place: this repo (GitHub `bloodykheeng/fieldsense-ai`), its history and its Vercel project
  (`fieldsense-ai`, live at https://fieldsense-ai.vercel.app; the old `sales-core-field-force.vercel.app` still
  serves the same site). Local folders: `D:\coding\new wave\fieldsense ai\fieldsense-ai`. Older docs keep the old name where they record history.
- **The Alpha edition**: `alpha.html`, the Investments industry only (`_src/invest.py`, 41 screens), for an investment
  fund manager. Two roles (Admin, Financial Advisor); the **client pipeline** Prospect → Lead (Alpha's application number)
  → Investor (account number); **additional accounts**; appointments; field map; reports with stage and place filters.
  **Read [docs/lessons-alpha-edition.md](docs/lessons-alpha-edition.md) before any new edition**, then the 18 Dec rows of
  [docs/decisions.md](docs/decisions.md).
- **Every industry stands on its own** (18 Dec 2026): its own sign-in with its chip selected (`w00`/`m02` Lending,
  `d00`/`d00b`, `n00`/`n00b`, `i00`/`i00b`; `IND` in `_src/invest.py`), its own planning and admin pages, a badge in the
  sidebar and on Me. The build prints **"Industry check: no link leaves its industry"**: anything else is a bug to fix
  before pushing. Lending's two app roles are chosen after the code (`m02c`). Alpha's own sign-ins (`i00a`, `i00ab`)
  exist only in `alpha.html`, renamed `i00`/`i00b` there.
- **This repo is public.** Working notes with names (the client's WhatsApp requests, meeting walkthroughs,
  screenshots, the Alpha brainstorm and the requests log) live **outside** it, next to it: `..\notes\` (start with
  `requests.md` and `2026-12-18-alpha-demo-brainstorm.md`) and `..\walk through\`. Read them before working on a
  client edition; never copy names or screenshots into this repo.

## What this is

- **SalesCore** is **Nexa AI's** field force product, sold to organisations with staff in the field (lenders, banks and
  SACCOs, insurers, distributors, NGOs). **New Wave Technologies builds it behind the scenes and is paid by Nexa AI**:
  nothing New Wave appears in the product, the prototype or the pitch (1 Dec 2026).
- This repo is the **clickable pitch prototype** (GitHub `bloodykheeng/fieldsense-ai`, branch `main`, live on
  Vercel at https://fieldsense-ai.vercel.app/prototype.html, redeployed on every push).
- It was copied from the **Letshego Field Sales** prototype (`D:\coding\new wave\letshego\mockups`) and rebranded. The
  real system behind it is Letshego's (`D:\coding\new wave\letshego\letshego-workspace`: Laravel API, Next.js
  dashboard, Flutter app); SalesCore deliveries will be built on that code.
- Nexa AI's own material (their deck and a fields sheet) is in `D:\coding\new wave\fieldsense ai\resources`;
  what we think of it: [docs/review-of-nexa-deck.md](docs/review-of-nexa-deck.md).

## How the prototype is made

Python writes every screen as SVG (`_src/`), and `build.py` writes `prototype.html` (the viewer with clickable
hotspots). Details and file map: [README.md](README.md).

```
cd _src
python build.py              # every screen (light + dark), prototype.html, then the text check
python build.py --png m20    # PNG previews (headless Chrome) of screens whose FUNCTION name contains "m20"
python check_text.py         # text past the screen edge, out of its box, or into another text
```

- A filtered build does not rewrite `prototype.html`: **always run the full build before committing**.
- **Look at what you changed**: render the PNG and read it before saying a screen is done.
- **The text check must say "no problems"** before a commit (the user saw words overflowing, 1 Dec 2026).
- **Every link must resolve and every screen must be reachable**: run the link checker in
  [docs/lessons-alpha-edition.md](docs/lessons-alpha-edition.md) (and the coding notes) before pushing. Every button opens a
  screen; a dialog clears its page's hotspots.
- **The build's three checks must pass**: "Text check: no problems", "Industry check: no link leaves its industry",
  "Back check: every form returns with Back" (Save, Cancel and close use `!back:`; a wizard's Done uses `!up:`).
- **Render light and dark** of what changed (`web-dark/`, `mobile-dark/`) and look at both.

## Rules

- **The presenter's briefing** ([BRIEFING.md](BRIEFING.md), `python _src/briefing.py` writes `briefing.html`,
  served on the site) coaches whoever presents: keep it in step when screens, the pitch or what exists changes.
  It is public on the site, so no Letshego or New Wave in it.
- **Brand:** SalesCore's own (salescoresuite.com, from Eisah, 1 Dec 2026): blue `#044994` (BRAND), orange `#F18514`
  (the accent, still named YELLOW in the code so every screen follows; ORANGE is the same), "Sales" blue and "Core"
  orange. The mark (`triangle()` in `_src/kit.py`, `favicon.svg`) redraws their logo as vectors; never paste their
  PNG. Stages: Prospect blue `#3A7BD5`, Lead teal, KYC completed green. Dark mode is derived in `_src/theme.py`;
  brand colours are kept there in KEEP. Take only the logo and colours from their site, not its words.
- **No Letshego or New Wave anywhere** in what is built (`grep -i letshego` over the built files must find nothing;
  comments in `_src` may say where code came from).
- **Show only what can be built in weeks on the Letshego base.** Features not built (AI insights, e-signatures, face
  check, mobile money / ERP integrations, incentive rules) are sold as "available on request after assessment"; never
  draw them as existing. Tracking means GPS-verified visits and a map of where each person worked, not live tracking.
- Copy short and plain; no em dashes; 12-hour clock; whole UGX; sample data only (no real people or companies).
- **Record every decision** in [docs/decisions.md](docs/decisions.md) with the user's reason in their words; brainstorms
  and reviews go in `docs/`. The user is **bloodykheeng** (never call them Farouk).
- Commit and push only when the user asks; this repo deploys on push.

## Where things stand

See the newest `.claude/handoffs/` note. In short (1 Dec 2026): rebranded and live, with the **industry switch**
(Lending in full; Distribution and NGO: four screens each, `_src/sectors.py`). The **pitch deck** for Nexa AI is built
from the prototype's screens: `_deck/build.js` writes `D:\coding\new wave\fieldsense ai\deck\SalesCore Field Force - Nexa AI.pptx`
([_deck/README.md](_deck/README.md); rebuild it when the screens change).
