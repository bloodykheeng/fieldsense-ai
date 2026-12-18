# SalesCore Field Force: presenter's briefing

> **For the people who present SalesCore · not for clients.**
> How the product works, how to drive the prototype, what to say at each screen, what you may promise and what you
> may not, and the questions to ask. Read it once before your first demo; keep it open during the meeting.
>
> **Prototype:** https://fieldsense-ai.vercel.app. Every screen link below opens that screen directly.

**Contents:** [1. The 30-second version](#1-the-30-second-version) · [2. The pitch](#2-the-pitch-ready-today-fitted-in-a-month) · [3. Words](#3-words-you-will-hear) · [4. Driving the prototype](#4-driving-the-prototype) · [5. Three sectors](#5-one-platform-three-sectors) · [6. Who is who](#6-who-is-who-in-the-demo) · [7. Walkthrough](#7-walkthrough-script-about-15-minutes) · [8. What you can promise](#8-what-you-can-promise) · [9. Questions to ask](#9-questions-to-ask-the-client) · [10. Likely questions](#10-likely-questions-and-short-answers) · [11. Watch-outs](#11-watch-outs)

---

## 1. The 30-second version

- **SalesCore** is a field force platform from Nexa AI: an **Android app** for staff who work outside the office and a
  **web dashboard** for their managers.
- **The problem it solves:** managers cannot see what their field teams do. Visits are self-reported, forms are on
  paper, follow-ups live in notebooks, and reports arrive a month late.
- **What it does:** plans the work (targets, visit plans), **proves the visit** (GPS check-in at the customer's
  saved location), captures the data at the visit (forms, ID, photos), sends it for approval, and shows managers
  everything live, with every figure opening the list behind it.
- **Who buys it:** lenders, banks and SACCOs, insurers, distributors, NGOs. Anyone with people in the field.
- **The promise:** it is **built and working today**. After a client says yes, we spend a week learning how they
  work, fit SalesCore to it, and they are **live in about a month**.

---

## 2. The pitch: ready today, fitted in a month

This is the one idea every client must leave with. Say it plainly and with confidence:

> "SalesCore is already built and working. We don't build you a new system. In the first week we sit with your field
> staff, managers and operations to learn exactly how you work. Then we set SalesCore up around that: your
> products, your forms, your approval rules, your reports, your logo. About a month after you say yes, your teams
> are using it."

| Week | What happens | What the client does |
|---|---|---|
| 1 · Learn | We interview field staff, supervisors, managers and operations; collect their forms, reports and approval rules | Makes people available for an hour each; shares current forms and reports |
| 2 to 3 · Fit | We set up products, forms and fields, approval rules, places and teams, reports and targets, branding | Reviews it with us once a week |
| 4 · Test and train | Their team tries it on real work; admins, supervisors and field staff are trained | Names a pilot team and an admin |
| End of month 1 · Live | Everyone uses it every day; we stay close while it settles in | Signs off |

**Why interview them at all?** Not because the product is unfinished. Every organisation names things differently
and approves things differently; the interviews make SalesCore feel like *their* system on day one. Frame them as
"getting it exactly right for you", never as "finding out what to build".

**Before they sign:** a live demo on their own phones and laptops, with their managers. There is no paid trial or
proof of concept: they see it working, then decide.

---

## 3. Words you will hear

| Term | What it means |
|---|---|
| **Field staff** | Anyone who works outside the office: sales agents, loan officers, sales reps, merchandisers, field officers, enumerators. |
| **Check-in / check-out** | The field person taps Check in when they arrive. The phone's GPS must be **within 50 m of the customer's saved location**, or the check-in is refused (and the refusal is recorded). Check-out is never blocked. |
| **Geofence** | That 50 m rule. The radius is a setting per branch. |
| **Target** | What a manager expects: e.g. "Kiwatule market route, 50 prospects a day" or "14 outlets a day". Progress counts itself from real activity. |
| **Journey plan / visit plan** | An ordered list of customers for a field person to visit over some days. |
| **Funnel** | The stages a customer moves through. Lending: Prospect → Lead → KYC completed → loan disbursed. Distribution: Outlet visited → Ordered → Delivered. NGO: Registered → Surveyed → Enrolled. |
| **Maker-checker** | The person who prepares something (an application, an order) can never approve it; someone else must, within their limit. |
| **Audit trail** | Every change: who, what, when, with the values at that moment. Nothing can be edited away. |
| **Offline** | The app keeps working without network; everything is saved on the phone and sent when the network returns. |
| **Silent** | A field person with no activity for 14 days or more. Flagged every morning. |
| **KYC** (lending) | Know Your Customer: ID, photos, income, collateral, credit check consent. |
| **Conversion** | The share of first contacts that became paying customers (in lending: loans disbursed ÷ prospects). |

---

## 4. Driving the prototype

The prototype is a set of screens with clickable areas. It looks and behaves like the product; the data is sample
data.

- **Open it while online** and wait for **✓ Offline-ready** at the top; after that it works without network.
- **Sector** selector at the top: Lending, Distribution, NGO. It keeps the arrows, the list and the Web / App buttons
  in that sector. The sign-in screens and each **Me** page have sector buttons too.
- **Web / App** buttons switch between the manager's dashboard and the field app.
- **← →** (or the arrow keys) step through the screens in order; the drop-down jumps to any screen.
- **H** shows every clickable area (handy when you are lost); **F** is full screen; **D** or the moon switches light
  and dark.
- **Demo shortcut (not a feature):** on the dashboard, **click the name at the bottom left** to switch between
  Patricia (head of sales, [W01](https://fieldsense-ai.vercel.app/prototype.html#w01)) and Moses (branch
  manager, [W01b](https://fieldsense-ai.vercel.app/prototype.html#w01b)).
- **Demo shortcut (not a feature):** on the app's sign-in
  ([M2](https://fieldsense-ai.vercel.app/prototype.html#m02)), tap **Sarah** (sales agent) or **Joel**
  (relationship officer), or a sector button.

---

## 5. One platform, three sectors

The same platform, worded and set up for each sector. **Lending is the full worked example** (40 phone screens, 23
web). Distribution and NGO show the same platform after its first month of fitting.

| | Lending | Distribution | NGO |
|---|---|---|---|
| Field person | Sales agent, relationship officer | Sales rep, merchandiser | Field officer, enumerator |
| Customer | Prospect → lead → client | Outlet (shop, kiosk, wholesaler) | Household |
| At the visit | Lead details, KYC, loan application | Order, stock check, shelf photos | Registration, survey, follow-up |
| Manager sees | Funnel, approvals, money lent | Coverage, orders, value, strike rate | Reach, surveys, enrolments |
| Start here (web) | [W01 Sales overview](https://fieldsense-ai.vercel.app/prototype.html#w01) | [D1 Overview](https://fieldsense-ai.vercel.app/prototype.html#d01) | [N1 Overview](https://fieldsense-ai.vercel.app/prototype.html#n01) |
| Start here (app) | [M3 Sarah's home](https://fieldsense-ai.vercel.app/prototype.html#m03) | [D2 David's home](https://fieldsense-ai.vercel.app/prototype.html#d02) | [N2 Grace's home](https://fieldsense-ai.vercel.app/prototype.html#n02) |

Shared by every sector: [locations](https://fieldsense-ai.vercel.app/prototype.html#w11),
[users](https://fieldsense-ai.vercel.app/prototype.html#w12),
[roles and access](https://fieldsense-ai.vercel.app/prototype.html#w12c),
[targets](https://fieldsense-ai.vercel.app/prototype.html#w10),
[journey plans](https://fieldsense-ai.vercel.app/prototype.html#w10d),
[field map](https://fieldsense-ai.vercel.app/prototype.html#w04) and
[reports and audit](https://fieldsense-ai.vercel.app/prototype.html#w13).

**Pick the sector closest to the client before the meeting** and lead with it. Show the other two for a minute at
the end: "the same platform, set up for a distributor and for an NGO".

---

## 6. Who is who in the demo

| Person | Role | Where you meet them |
|---|---|---|
| **Patricia Nankya** | Head of Sales, all branches | [W01](https://fieldsense-ai.vercel.app/prototype.html#w01) |
| **Moses Okello** | Branch manager, Kampala East | [W01b](https://fieldsense-ai.vercel.app/prototype.html#w01b), [W04](https://fieldsense-ai.vercel.app/prototype.html#w04), approvals |
| **Sarah Namuli** | Sales agent: finds prospects, makes leads | [M3](https://fieldsense-ai.vercel.app/prototype.html#m03), [W03](https://fieldsense-ai.vercel.app/prototype.html#w03) |
| **Joel Byaruhanga** | Relationship officer: visits leads, KYC, loan applications | [M20](https://fieldsense-ai.vercel.app/prototype.html#m20) |
| **Christine Apio** | Officer whose check-in was refused (1.4 km away) | [W04](https://fieldsense-ai.vercel.app/prototype.html#w04) |
| **Florence Nambi** | The customer in the story | [M9](https://fieldsense-ai.vercel.app/prototype.html#m09), [W06](https://fieldsense-ai.vercel.app/prototype.html#w06) |
| **David Okello** · **Grace Atim** | Sales rep · sales manager (Distribution) | [D2](https://fieldsense-ai.vercel.app/prototype.html#d02), [D1](https://fieldsense-ai.vercel.app/prototype.html#d01) |
| **Grace Nakato** · **Ruth Achieng** | Field officer · programme manager (NGO) | [N2](https://fieldsense-ai.vercel.app/prototype.html#n02), [N1](https://fieldsense-ai.vercel.app/prototype.html#n01) |

**The story to tell (lending), Florence Nambi:** Sarah met her at Kiwatule market and saved her as a prospect. The
next day Florence wanted UGX 6M for a sewing machine, so Sarah made her a lead. Moses put her on Joel's visit plan.
Joel checked in at her shop (9 m away, accepted), completed her KYC and sent the loan application. Moses approves
it; when the loan is disbursed she becomes a customer, counted for Sarah, Joel and the branch.

---

## 7. Walkthrough script (about 15 minutes)

Lending, start to finish. Swap in the client's sector where you can.

1. **[W00 Sign in](https://fieldsense-ai.vercel.app/prototype.html#w00):** "One sign-in for head office,
   branches and the field, with a code to the email on every new sign-in."
2. **[W01 Sales overview](https://fieldsense-ai.vercel.app/prototype.html#w01)** (Patricia): "The whole field
   on one page: prospects, leads, KYC completed, 786 loans disbursed this quarter. Every number opens the list behind
   it. Down here: who needs attention today, flagged automatically."
3. **[W02 Agents](https://fieldsense-ai.vercel.app/prototype.html#w02) → [W03 Sarah](https://fieldsense-ai.vercel.app/prototype.html#w03):**
   "Each agent against their target, and where Sarah actually worked this quarter, from GPS."
4. **Switch to Moses** (click the name, bottom left) → **[W01b Kampala East today](https://fieldsense-ai.vercel.app/prototype.html#w01b):**
   "A branch manager sees their branch only, today." → **[W04 Field map](https://fieldsense-ai.vercel.app/prototype.html#w04):**
   "Christine's check-in was refused: she was 1.4 km from the customer. It must be within 50 m. That is how you know
   visits really happened."
5. **[W10 Targets](https://fieldsense-ai.vercel.app/prototype.html#w10) → [W10b Sarah's week](https://fieldsense-ai.vercel.app/prototype.html#w10b),**
   then **[W10d Journey plans](https://fieldsense-ai.vercel.app/prototype.html#w10d) → [W10e Kiwatule leads](https://fieldsense-ai.vercel.app/prototype.html#w10e):**
   "Targets say where to work and how much; journey plans say whom to visit, in order."
6. **The app as Sarah** ([M2](https://fieldsense-ai.vercel.app/prototype.html#m02) → Sarah):
   [M3 Home](https://fieldsense-ai.vercel.app/prototype.html#m03) (today's target 32 of 50) →
   **Add prospect** → [M5](https://fieldsense-ai.vercel.app/prototype.html#m05) (name, phone, location in
   seconds) → [M6 My prospects](https://fieldsense-ai.vercel.app/prototype.html#m06) →
   [M7 Aisha](https://fieldsense-ai.vercel.app/prototype.html#m07) → **Make a lead** →
   [M7b](https://fieldsense-ai.vercel.app/prototype.html#m07b) → [M7c Lead created](https://fieldsense-ai.vercel.app/prototype.html#m07c).
   Say: "All of this works with no network."
7. **The app as Joel** ([M2](https://fieldsense-ai.vercel.app/prototype.html#m02) → Joel):
   [M20 Home](https://fieldsense-ai.vercel.app/prototype.html#m20) → **Plan** →
   [M21b Kiwatule leads](https://fieldsense-ai.vercel.app/prototype.html#m21b) → **Check in** at Florence →
   [M9 her record](https://fieldsense-ai.vercel.app/prototype.html#m09) ("checked in 9 m away") →
   [M10](https://fieldsense-ai.vercel.app/prototype.html#m10) and
   [M11](https://fieldsense-ai.vercel.app/prototype.html#m11) (details, ID, photos) →
   [M13 KYC checks](https://fieldsense-ai.vercel.app/prototype.html#m13) →
   [M14 calculator](https://fieldsense-ai.vercel.app/prototype.html#m14) →
   [M15 submit](https://fieldsense-ai.vercel.app/prototype.html#m15) →
   [M16b check out](https://fieldsense-ai.vercel.app/prototype.html#m16b).
8. **Back on the web: [W06 Florence](https://fieldsense-ai.vercel.app/prototype.html#w06):** "Her whole
   journey on one page: who did what, when and where." → [W07 Approvals](https://fieldsense-ai.vercel.app/prototype.html#w07) →
   [W08 Decision](https://fieldsense-ai.vercel.app/prototype.html#w08): "Everything the officer captured, in
   one place. The officer who prepared it can never approve it."
9. **[W12 Users](https://fieldsense-ai.vercel.app/prototype.html#w12) → [W12c Roles](https://fieldsense-ai.vercel.app/prototype.html#w12c) → [W13 Audit](https://fieldsense-ai.vercel.app/prototype.html#w13):**
   "Who can see and do what, and a record of every change."
10. **Other sectors, one minute each:** [D1](https://fieldsense-ai.vercel.app/prototype.html#d01) →
    [D2 David's home](https://fieldsense-ai.vercel.app/prototype.html#d02) →
    [D4 New order](https://fieldsense-ai.vercel.app/prototype.html#d04); then
    [N1](https://fieldsense-ai.vercel.app/prototype.html#n01) →
    [N2 Grace's home](https://fieldsense-ai.vercel.app/prototype.html#n02) →
    [N4 Survey](https://fieldsense-ai.vercel.app/prototype.html#n04). "Same platform, their words, their forms."
11. **Close with the month:** "This is ready today. Give us a week with your team and we fit it to you; about a month
    from yes, your people are using it. Next step: a live demo on your own phones."

---

## 8. What you can promise

Be generous with what exists and precise about the rest. A client who catches one overstatement doubts everything.

| Built and working today: say "yes" | Fitted in the first month: say "we set that up for you" | On request, after assessment: say "we can add that; we'd scope it with you" |
|---|---|---|
| Android field app that works offline | Their products, services or programmes | AI insights and recommendations |
| GPS check-in within 50 m; refusals recorded | Their forms, fields and wording | Mobile money |
| Targets, journey plans, follow-ups | Their approval rules and limits | Core banking, ERP or CRM links |
| Customer records, forms, ID and photos | Their branches, regions, routes and teams | E-signatures |
| Maker-checker approvals by role and limit | Their reports and targets | Face verification, ID checks with national registries |
| Live dashboards; every figure opens its list | Their logo and colours | Credit bureau checks |
| Exports to Excel, CSV and PDF | Sector screens such as orders or surveys | Commission and incentive rules |
| Roles, access by branch, full audit trail | | iPhone app |
| App lock (PIN or fingerprint), encrypted phone data | | Live location tracking (we track visits, not people) |
| Push notifications, sign-in code by email | | |

**Price** (from the deck): USD 15 to 20 per active user per month up to 50 users, 10 to 15 up to 250, 5 to 10 above;
plus a one-time setup fee agreed at signing. Only active users are billed.

---

## 9. Questions to ask the client

Ask these in the first meeting. The answers size the month and show the client you are serious about fitting it.

1. **Who works in the field**, how many, and under whom? (roles, numbers, supervisors)
2. **How is the field organised?** (regions, branches, areas, routes; who owns which customers)
3. **What happens at a visit**, step by step? Ask for **every paper form** they fill.
4. **What are the stages** from first contact to a paying customer? Which one counts as success?
5. **What needs approval**, by whom, and up to what limit?
6. **Which reports do managers read today?** Ask for samples; we rebuild them as live dashboards.
7. **How are targets set** and checked today?
8. **Which other systems** should SalesCore talk to? (core banking, ERP, CRM, mobile money, SMS)
9. **Which phones** do field staff carry? (Android version, shared or personal, data bundles)
10. **Data rules:** any regulator or policy on where data is kept?
11. **When do they want to go live**, and which team could pilot it?

---

## 10. Likely questions and short answers

**"Is this already built?"** Yes. The platform is built and working; what you are clicking is it with sample data,
set up for three sectors. The next step is to see it live on your own phones.

**"Our process is different."** Good: that is what the first week is for. We learn your process and fit SalesCore
to it. The platform underneath doesn't change; the forms, stages, rules and words do.

**"How long until we use it?"** About a month from signing. Links to other systems (core banking, ERP) are agreed and
timed at signing.

**"What if there is no network?"** The app keeps working. Everything is saved on the phone, encrypted, and sent when
the network returns. Nothing is lost.

**"Can staff fake visits?"** A check-in only works within 50 m of the customer's saved location, and every refusal is
recorded with the distance. Managers see refused check-ins on the map.

**"Do you track our staff all day?"** No. We record where each visit happened (check-in and check-out), which proves
the work without following people around or draining their battery.

**"Where is our data kept?"** Each client gets its own system and database, with backups. Every change is in the
audit trail.

**"What about iPhones?"** Android today, which is what most field teams carry. iPhone on request.

**"Can it do AI / mobile money / e-signatures?"** We can add it; we'd assess it with you and price it separately.

**"Why not a free trial?"** You see it working live, with your own managers, before you sign. After that the month
is spent fitting it to you, not testing whether it works.

---

## 11. Watch-outs

- **Say once, clearly, that the data is sample data.** Names, figures and places are made up.
- **Lead with the client's sector** and the problem they told you about; don't walk all 83 screens.
- **Never say "we will build"**. Say "we set up", "we fit", "we add". The product exists.
- **Some screens show integrations that are on request:** the face match score and credit check on
  [W08](https://fieldsense-ai.vercel.app/prototype.html#w08), the ID check on
  [M11](https://fieldsense-ai.vercel.app/prototype.html#m11), and the scheduled reports and integrations on
  [W13](https://fieldsense-ai.vercel.app/prototype.html#w13). If asked: "that connects to the national ID /
  credit bureau service; we add it when you have access".
- **Sign-in:** the web sign-in shows "Continue with Microsoft" and the app "Continue with Google". Google sign-in
  exists today; Microsoft is on request.
- **Don't promise integration dates.** They depend on the other system's owner.
- **The field map shows visits and refused check-ins**, not live positions. Don't call it live tracking.
- **Light or dark:** pick one before you start (**D**) and stay in it. Present full screen (**F**).
- The name switch on the dashboard and the people and sector buttons on the sign-in screens are demo shortcuts.
