# Review of the Nexa AI material (1 Dec 2026)

Two files from Eisah, in `D:\coding\new wave\fieldsense ai\resources` (from the Drive folder "RTG Letshedgo"):

- **Nexa AI Field Force Management Solution.pptx**: 14 slides, "Nexa AI, powered by SalesCore".
- **Letshego Salesforce App.xlsx**: one sheet, "Proposed Fields": the Letshego field set (prospect: name, contact, GPS;
  lead: NIN, amount, GPS; KYC details, ID photos, income; loan application; journey plan; route; user). It is the
  original Letshego brief, already built and since changed by Letshego (26 Nov meeting).

## 1. The deck, slide by slide

| # | Slide | Keep | Fix |
| --- | --- | --- | --- |
| 1 | Title: Field Force Solution, powered by SalesCore | Yes | |
| 2 | Field blind spots, paper, follow-ups, commission disputes | Yes: strong opener with questions in the notes | |
| 3 | One platform: visibility, sales, onboarding, follow-up, performance, analytics & AI | Yes | "route tracking" and "fraud flags": see §3 |
| 4 | A day in the field: plan, check in, capture, sync, act | Yes: the best slide | "optimised visit route" and "AI flags": see §3 |
| 5 | The field app (drawn phone) | Structure yes | The phone is drawn from boxes: use real screens from the prototype; claims in §3 |
| 6 | Live management dashboard (drawn) | Structure yes | Use the prototype's dashboard; "AI recommendations" box: see §3 |
| 7 | Six sectors | Yes | |
| 8 | What it looks like in your sector (table) | Yes | Becomes the industry switch in the prototype |
| 9 | Today vs with SalesCore | Yes | "Automated incentive reports": on request |
| 10 | Controls and integrations | Yes | Integrations: on request, per client |
| 11 | Live in about 8 weeks, POC first | Yes | Discovery, configure, UAT, train, go-live matches how Letshego went |
| 12 | Pricing USD 5 to 20 per active user per month | Yes | Add a setup fee for tailoring and integrations |
| 13 | Why Nexa AI | Yes | SalesCore is Nexa AI's platform (New Wave builds it behind the scenes: decisions.md, 1 Dec 2026); keep "global OEM technology" out unless Eisah means a partner |
| 14 | Next steps | Yes | |

## 2. What it undersells (we have these, the deck does not say them)

- The app works **fully offline**, saves everything on the phone and sends it when back online (villages, poor network).
- **Geofenced check-ins** with the distance stored and **refused check-ins recorded**: a visit that did not happen
  cannot be claimed.
- **Maker-checker approvals** by amount, with a limit per branch and head office above it.
- **Audit trail** of every change and a **History timeline** per client.
- **Targets and journey plans** given by managers, with progress counted from real captures.
- **Reports where every figure opens the list behind it**, exports to Excel, CSV and PDF.
- **Live updates and push notifications**; **encrypted phone database**, app lock with PIN or fingerprint; tested with
  two years of data.

## 3. Claims we do not have yet, and how to word them

Settled with bloodykheeng (1 Dec 2026): keep the words buyers like, present them as available on demand after an
assessment of the client's needs; never draw them in the prototype as if they exist.

| In the deck | Today | Wording |
| --- | --- | --- |
| Route tracking | GPS-verified check-ins and check-outs; a map of where each person worked; no live tracking | "GPS-verified visits and a map of where every officer worked" |
| Optimised visit route | Journey plans in the order the manager sets | "Visit plans in order; route optimisation on request" |
| AI recommendations, next-best action, fraud flags | Rule-based flags (silent staff, slow loans, refused check-ins) | "Smart alerts today; AI insights on request" |
| Custom forms for any sector | Forms built per client and sector | "Forms configured to your products and processes" |
| E-signatures, face verification | Not built | "Available on request" |
| ERP, CRM, mobile money, HR directory | Excel, CSV and PDF exports; email; push | "Integrations on request (mobile money, core banking, ERP)" |
| Automated incentive reports | Performance by person, target progress | "Performance reports; incentive rules on request" |
| In-app support | Not built | "Support channel on request" |

## 4. What happens next

1. The SalesCore prototype (this repo) with real screens, then the industry switch.
2. A new deck with Nexa AI's structure, the prototype's screens, §2 said plainly and §3 worded as above.
