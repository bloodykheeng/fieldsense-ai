# Lessons from the Investments (Alpha) edition, 18 Dec 2026

The first Investments edition was a generic CRM with approvals. It took three rounds of the developer's review to
make it a demo worth presenting. These are the rules that came out of it, for any edition this prototype gains
later (insurance, SACCOs, agribusiness). The decisions themselves, with dates and reasons, are in
[decisions.md](decisions.md). The longer version for any project is in the developer's coding notes
(`ai-agents/client-demo-prototype-lessons.md`).

## The business first

1. **Find where the money and the approval live.** A fund manager opens and approves accounts in its own system.
   FieldSense follows the field work and records the numbers that system gives: the application number (Lead), then
   the account number (Investor). No approval engine.
2. **Stages are what changes for the client**, each with its proof: Prospect (met, GPS saved), Lead (account opened on
   their system, first deposit paid), Investor (account number).
3. **Name every repeat activity and count it.** An investor opening another fund is an **additional account**: its
   own chip, figure, audit line and report column.
4. **Use the sales team's words**: "client pipeline", Financial Advisor.
5. **Appointments are part of the flow** ("come back on Thursday"), synced to the advisor's calendar.

## Roles, people, places

6. **Only the roles the business has.** Here: Admin (dashboard) and Financial Advisor (app).
7. **People with a role are users; their figures are a report.** No "Advisors" page, no "Add advisor".
8. **All of the country's place levels.** Region › District › County › Sub-county › Parish › Village, optional when
   used only for reports and the map.
9. **The dashboard does what the app does**: add, edit and convert a client, record the numbers.
10. **Show where a client is**: a map on the record page and on the phone.

## The prototype itself

11. **Every button opens a screen.** Dialogs dim their page and drop its hotspots (`s.links = []`).
12. **One sign-in per platform**, with the industry chips; every industry signs out to it. A client-only edition
    (`alpha.html`) keeps its own sign-in, left out of `prototype.html` by `build.py`.
13. **Demo-only choices go on their own screen** (Lending's two app roles), never on the sign-in.
14. **No menu item repeats its group's name.**
15. **Reports a presenter can demo**: filters by stage and place (top down), advisor, product and period; a filters
    drawer; Export.

## Every industry stands on its own (the last round)

21. **No industry borrows another's pages.** Distribution's Users opened Lending's, with Lending's menu and loan roles.
    Each industry draws its own planning and admin pages; `build.py` prints "Industry check" and must say no link
    leaves its industry (only the sign-in chips may cross).
22. **Always show which industry you are in**: a badge in the dashboard sidebar and on the app's Me. Switching is
    signing out, to that industry's sign-in, where the chips are.
23. **The sign-in follows the chip.** "Sign in to Distribution" goes into Distribution; on the app every industry
    passes the same code step, and only an industry with two app roles asks which one, after the code.
24. **A thing that belongs to a record lives on that record.** Accounts are a section of the client, not a menu item:
    the product follows the field work, it does not manage what the client's own system manages.
25. **Back returns where you came from.** Back arrows follow the history; Save, Cancel and close go back (`!back:`); a
    wizard's Done goes up to its record (`!up:`). Never link Save to a fresh copy of the screen you came from: Back then
    lands on the form again. The build's "Back check" must say every form returns with Back.
26. **A tool has no Save.** The calculator updates as you type; what leaves it is a PDF through the phone's share sheet.
27. **Lists follow the flow**: prospects, then leads, then investors.
28. **Make every industry follow the same pattern**: what one has (a Me badge, a sign-out target, Add user) all have.

## Look

16. **Type for a scaled-down viewer**: web body 16 px on the 1920 canvas, phone 14 to 15 px.
17. **Paint every area and render dark mode too.** An unpainted panel lets the viewer's dark page through.
18. **More than one colour**: distinct stage colours, a colour per advisor, the accent used on purpose.
19. **A calm base map** (`CleanMap` in `_src/invest.py`): land, water, parks, named roads, area names. Routes,
    numbered stops, clusters and a legend go on top.
20. **Current design, not the client's old tools.** Take the workflow from what a client shows, not its look.

## Before saying done

Run the full build (text check "no problems"), then the link checker (no broken targets, no unreachable screen).
Render the changed screens in light and dark, and look at them.

The link checker (run from the repo root after `python _src/build.py`):

```python
import json, re
for f in ("prototype.html", "alpha.html"):
    data = json.loads(re.search(r'(\[\{"key".*?\}\])', open(f, encoding="utf-8").read(), re.S).group(1))
    keys = {d["key"] for d in data}
    targets = [re.sub(r"^!(back|tab):", "", l[-1]) for d in data for l in d["links"]
               if not l[-1].startswith("!") or re.match(r"^!(back|tab):", l[-1])]
    print(f, "broken:", sorted({t for t in targets if t not in keys}), "unreachable:", sorted(keys - set(targets)))
```
