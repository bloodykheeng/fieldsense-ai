// SalesCore Field Force: the pitch deck for Nexa AI, built from the prototype's real screens.
// Run: node build.js  ->  writes OUT (then apply the theme colours).
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require(process.env.SKILL_DIR + "/scripts/apply_theme.js");

const OUT = process.argv[2];
const IMG = path.join(__dirname, "img");
const img = (n) => path.join(IMG, n);

const THEME = {
  name: "SalesCore",
  headFontFace: "Calibri",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "13233F", lt1: "FFFFFF", dk2: "032B57", lt2: "F3F6FA",
    accent1: "044994", accent2: "F18514", accent3: "3A7BD5", accent4: "2C68B0", accent5: "D9534F", accent6: "5B6B82",
    hlink: "044994", folHlink: "5B6B82",
  },
};
// SalesCore's own brand (salescoresuite.com, sent by Eisah 1 Dec 2026): blue 044994, orange F18514.
// The old key names (green, teal, greenDark) are kept so every slide follows: green = orange accent.
const HEX = { navy: "044994", ink: "13233F", deep: "032B57", light: "F3F6FA", green: "F18514", orange: "F18514",
  teal: "2C68B0", blue: "3A7BD5", amber: "F2A541", red: "D9534F", slate: "5B6B82", mist: "C9D8EA", line: "DDE5EC",
  white: "FFFFFF", greenDark: "B35C00" };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
pres.title = "SalesCore Field Force";
pres.author = "Nexa AI";
pres.company = "Nexa AI";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

const W = 13.333, H = 7.5, M = 0.6;

// ---------------------------------------------------------------- layouts
pres.defineSlideMaster({
  title: "LIGHT",
  background: { color: HEX.light },
  objects: [
    { image: { path: img("mark.png"), x: W - M - 0.32, y: H - 0.52, w: 0.26, h: 0.26 } },
    { text: { text: "SalesCore · Nexa AI", options: { x: M, y: H - 0.55, w: 4, h: 0.3, fontSize: 10, color: HEX.slate,
      margin: 0 } } },
    { placeholder: { options: { name: "title", type: "title", x: M, y: 0.45, w: W - 2 * M, h: 0.9, fontSize: 32,
      bold: true, color: HEX.ink, valign: "middle", align: "left", margin: 0 }, text: "Title" } },
  ],
  slideNumber: { x: W - M - 1.1, y: H - 0.55, w: 0.6, h: 0.3, fontSize: 10, color: HEX.slate, align: "right" },
});
// The cover: its title box holds the wordmark, so no empty "Title" box shows while editing.
pres.defineSlideMaster({
  title: "COVER",
  background: { color: HEX.deep },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: M + 1.15, y: 1.5, w: 6, h: 1.05, fontSize: 60,
      bold: true, color: HEX.white, valign: "middle", align: "left", margin: 0 }, text: "SalesCore" } },
  ],
});
pres.defineSlideMaster({
  title: "DARK",
  background: { color: HEX.deep },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: M, y: 0.45, w: W - 2 * M, h: 0.9, fontSize: 32,
      bold: true, color: HEX.white, valign: "middle", align: "left", margin: 0 }, text: "Title" } },
  ],
});

const T = (o) => Object.assign({ isTextBox: true, margin: 0, fontFace: "Calibri", color: HEX.ink }, o);
const shadow = () => ({ type: "outer", color: "0F1A30", blur: 8, offset: 2, angle: 90, opacity: 0.18 });

function card(slide, x, y, w, h, fill = HEX.white, name = "card") {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { color: HEX.line, width: 0.75 },
    rectRadius: 0.12, shadow: shadow(), objectName: name });
}
function badge(slide, x, y, label, fill, color = HEX.white, d = 0.46) {
  slide.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill } });
  slide.addText(label, T({ x, y, w: d, h: d, fontSize: 15, bold: true, color, align: "center", valign: "middle" }));
}
function phone(slide, file, x, y, h, alt) {
  const w = h * 360 / 800;
  const p = 0.09;
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x - p, y: y - p, w: w + 2 * p, h: h + 2 * p,
    fill: { color: "0F1A30" }, line: { color: "0F1A30" }, rectRadius: 0.28, shadow: shadow(), objectName: "phone frame" });
  slide.addImage({ path: img(file), x, y, w, h, altText: alt, rounding: false });
  return w;
}

// ---------------------------------------------------------------- 1 cover
pres.addSection({ title: "Opening" });
let s = pres.addSlide({ masterName: "COVER", sectionTitle: "Opening" });
s.addShape(pres.shapes.OVAL, { x: 8.3, y: -2.2, w: 7.2, h: 7.2, fill: { color: "063A72" }, line: { color: "063A72" } });
s.addShape(pres.shapes.OVAL, { x: 10.9, y: 4.6, w: 4.4, h: 4.4, fill: { color: "053466" }, line: { color: "053466" } });
s.addImage({ path: img("mark.png"), x: M, y: 1.55, w: 0.95, h: 0.95, altText: "SalesCore mark" });
s.addText([{ text: "Sales", options: { color: HEX.white } }, { text: "Core", options: { color: HEX.green } }],
  { placeholder: "title" });
s.addText("Field Force", T({ x: M, y: 2.85, w: 6.8, h: 0.6, fontSize: 28, color: HEX.mist }));
s.addText("Plan, verify and measure every field visit: an offline app for field teams and live dashboards for managers.",
  T({ x: M, y: 3.6, w: 6.6, h: 1.0, fontSize: 18, color: HEX.mist }));
s.addText("Nexa AI", T({ x: M, y: 5.55, w: 4, h: 0.4, fontSize: 18, bold: true, color: HEX.green }));
s.addText("Field force management · digital onboarding · insights", T({ x: M, y: 5.95, w: 7, h: 0.4, fontSize: 14,
  color: HEX.mist }));
phone(s, "app-home.png", 9.35, 0.85, 5.8, "SalesCore field app: the sales agent's home screen");
s.addNotes("Thank the team. Nexa AI brings SalesCore to organisations with staff in the field: lenders, SACCOs, insurers, " +
  "distributors and NGOs. Today: the field visibility problem, how SalesCore solves it, the app and the dashboard you can " +
  "click through yourselves, all working today, and how we fit it to you and go live in about a month.");

// ---------------------------------------------------------------- 2 the problem
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Opening" });
s.addText("Your field team is your business. Can you see it?", { placeholder: "title" });
s.addText("Sales, onboarding, collections and data capture happen outside the office, where managers see the least.",
  T({ x: M, y: 1.35, w: 11, h: 0.5, fontSize: 18, color: HEX.slate }));
const pains = [
  ["1", "Visits you can’t prove", "No record of where staff went, who they met or for how long.", HEX.red],
  ["2", "Paper forms", "Slow onboarding, lost documents, re-keying and weak audit trails.", HEX.amber],
  ["3", "Follow-ups that slip", "Customer commitments and next steps live in notebooks, not systems.", HEX.blue],
  ["4", "Performance by guesswork", "Targets and incentives worked out by hand from incomplete records.", HEX.teal],
];
const cw = (W - 2 * M - 3 * 0.3) / 4;
pains.forEach(([n, t, d, col], i) => {
  const x = M + i * (cw + 0.3), y = 2.35;
  card(s, x, y, cw, 3.6);
  badge(s, x + 0.35, y + 0.4, n, col);
  s.addText(t, T({ x: x + 0.35, y: y + 1.15, w: cw - 0.7, h: 0.9, fontSize: 20, bold: true, valign: "top" }));
  s.addText(d, T({ x: x + 0.35, y: y + 2.05, w: cw - 0.7, h: 1.3, fontSize: 15, color: HEX.slate, valign: "top" }));
});
s.addNotes("Ask before showing anything: how do you know today that a visit really happened? How long do paper forms take " +
  "to reach the office? How are targets and incentives worked out? Let them describe their own pain first.");

// ---------------------------------------------------------------- 3 the platform
pres.addSection({ title: "The platform" });
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "The platform" });
s.addText("One platform from the field plan to the boardroom", { placeholder: "title" });
const caps = [
  ["GPS-verified visits", "Check-in only within 50 m of the customer; refused check-ins are recorded too.", HEX.green],
  ["Targets and visit plans", "Managers set targets per route and plan visits in order; progress counts itself.", HEX.teal],
  ["Digital onboarding", "Customer details, ID and photos captured on the phone, checked before they are sent.", HEX.blue],
  ["Approvals", "Maker-checker decisions by amount and branch limit, each with a comment and a reason.", HEX.amber],
  ["Live dashboards", "Every figure opens the list behind it; export to Excel, CSV or PDF.", HEX.navy],
  ["Smart alerts", "Silent staff, overdue follow-ups and slow cases flagged every morning.", HEX.red],
];
const gw = (W - 2 * M - 2 * 0.3) / 3, gh = 2.35;
caps.forEach(([t, d, col], i) => {
  const x = M + (i % 3) * (gw + 0.3), y = 1.65 + Math.floor(i / 3) * (gh + 0.3);
  card(s, x, y, gw, gh);
  s.addShape(pres.shapes.OVAL, { x: x + 0.35, y: y + 0.38, w: 0.34, h: 0.34, fill: { color: col }, line: { color: col } });
  s.addText(t, T({ x: x + 0.85, y: y + 0.3, w: gw - 1.2, h: 0.5, fontSize: 20, bold: true, valign: "middle" }));
  s.addText(d, T({ x: x + 0.35, y: y + 1.0, w: gw - 0.7, h: 1.15, fontSize: 15, color: HEX.slate, valign: "top" }));
});
s.addNotes("SalesCore is one operating layer linking field staff, supervisors, branch and regional managers, operations " +
  "and senior management. Everything here exists today and can be clicked through in the prototype.");

// ---------------------------------------------------------------- 4 a day in the field
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "The platform" });
s.addText("A day in the field, fully digital", { placeholder: "title" });
const steps = [
  ["Plan", "The manager gives targets and an ordered visit plan; it is on the phone before the day starts."],
  ["Check in", "GPS confirms the officer is at the customer; outside 50 m, the check-in is refused and recorded."],
  ["Capture", "Details, ID, photos and the application or order, with what is missing pointed out before saving."],
  ["Send", "Saved on the phone and sent when there is network; nothing typed twice."],
  ["Act", "Managers see it live, decide, and are shown what needs attention."],
];
steps.forEach(([t, d], i) => {
  const y = 1.6 + i * 0.98;
  badge(s, M, y + 0.05, String(i + 1), i === 1 ? HEX.green : HEX.navy, i === 1 ? HEX.deep : HEX.white);
  s.addText(t, T({ x: M + 0.7, y, w: 2.2, h: 0.55, fontSize: 20, bold: true, valign: "middle" }));
  s.addText(d, T({ x: M + 2.6, y, w: 5.6, h: 0.8, fontSize: 15, color: HEX.slate, valign: "top" }));
});
phone(s, "app-record.png", 9.55, 1.4, 5.3, "A customer's record during a visit, checked in 9 m away");
s.addNotes("Walk through one officer's day. Stress the check-in: it is the moment a claimed visit becomes a verified " +
  "one. The screen on the right is a visit in progress, checked in 9 metres from the customer.");

// ---------------------------------------------------------------- 5 the field app
pres.addSection({ title: "The product" });
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "The product" });
s.addText("The app your field teams will use", { placeholder: "title" });
const apps = [["app-home.png", "Today’s target and plan", "What to do today and how far along"],
  ["app-record.png", "The customer, at the visit", "GPS-verified check-in, history, next step"],
  ["app-form.png", "Capture, checked as you go", "Details, ID and photos, checked"]];
apps.forEach(([f, t, d], i) => {
  const x = 1.3 + i * 3.85;
  const pw = phone(s, f, x, 1.55, 4.35, t);
  s.addText(t, T({ x: x - 0.4, y: 6.05, w: pw + 0.8, h: 0.35, fontSize: 16, bold: true, align: "center" }));
  s.addText(d, T({ x: x - 0.8, y: 6.4, w: pw + 1.6, h: 0.4, fontSize: 13, color: HEX.slate, align: "center" }));
});
s.addNotes("Offer a live demo on a phone, or click through the prototype link. Forms are set up for each client's own " +
  "products, programmes and processes in the first month.");

// ---------------------------------------------------------------- 6 the dashboard
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "The product" });
s.addText("Managers see the whole field, live", { placeholder: "title" });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M - 0.06, y: 1.55, w: 8.62, h: 4.96, fill: { color: HEX.white },
  line: { color: HEX.line, width: 0.75 }, rectRadius: 0.08, shadow: shadow() });
s.addImage({ path: img("dashboard.png"), x: M, y: 1.61, w: 8.5, h: 4.78, altText: "SalesCore sales overview dashboard" });
const dash = [["Every figure opens its list", "Click a number to see the people or records behind it."],
  ["Who needs attention", "Silent and lagging staff, flagged every morning."],
  ["Export anything", "Excel, CSV or PDF, for your own analysis."]];
dash.forEach(([t, d], i) => {
  const y = 1.75 + i * 1.6;
  s.addShape(pres.shapes.OVAL, { x: 9.65, y: y + 0.06, w: 0.3, h: 0.3, fill: { color: HEX.green }, line: { color: HEX.green } });
  s.addText(t, T({ x: 10.1, y, w: 2.7, h: 0.45, fontSize: 18, bold: true, valign: "middle" }));
  s.addText(d, T({ x: 10.1, y: y + 0.5, w: 2.7, h: 0.9, fontSize: 14, color: HEX.slate, valign: "top" }));
});
s.addNotes("Numbers on this screen are sample data. Once live, the dashboard runs on the client's own " +
  "branches, teams and products.");

// ---------------------------------------------------------------- 7 built for the field (dark)
s = pres.addSlide({ masterName: "DARK", sectionTitle: "The product" });
s.addText("Built for the field’s bad days", { placeholder: "title" });
const bad = [["Fully offline", "Work all day without network; everything is sent when the phone is back online."],
  ["50 m geofence", "A visit counts only at the customer’s location; every refusal is on record."],
  ["Encrypted phone", "Customer data on the phone is encrypted, behind an app PIN or fingerprint."],
  ["Every change on record", "A full audit trail and a timeline of each customer’s journey."]];
const bw = (W - 2 * M - 3 * 0.3) / 4;
bad.forEach(([t, d], i) => {
  const x = M + i * (bw + 0.3), y = 1.9;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: bw, h: 3.9, fill: { color: "0A3B70" }, line: { color: "1C4F8C" },
    rectRadius: 0.12 });
  s.addShape(pres.shapes.OVAL, { x: x + 0.35, y: y + 0.4, w: 0.42, h: 0.42, fill: { color: HEX.green }, line: { color: HEX.green } });
  s.addText(t, T({ x: x + 0.35, y: y + 1.1, w: bw - 0.7, h: 0.9, fontSize: 22, bold: true, color: HEX.white, valign: "top" }));
  s.addText(d, T({ x: x + 0.35, y: y + 2.05, w: bw - 0.7, h: 1.6, fontSize: 15, color: HEX.mist, valign: "top" }));
});
s.addText("Tested with two years of sample work: thousands of customers, visits and applications.",
  T({ x: M, y: 6.25, w: 11, h: 0.4, fontSize: 15, color: HEX.mist }));
s.addNotes("This is where most field apps fail in villages: no network, shared phones, lost data. SalesCore saves " +
  "everything on the phone first and sends it later, and keeps it encrypted.");

// ---------------------------------------------------------------- 8 one platform, your sector
pres.addSection({ title: "Your sector" });
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Your sector" });
s.addText("One platform, set up for your sector", { placeholder: "title" });
s.addText("The same core, with your products, your words and your process.",
  T({ x: M, y: 1.3, w: 11, h: 0.45, fontSize: 18, color: HEX.slate }));
const secs = [["app-home.png", "Lending", "Prospects, leads, KYC, loans"],
  ["dist-home.png", "Distribution", "Outlets, orders, deliveries"],
  ["ngo-home.png", "NGOs", "Households, surveys, enrolment"]];
secs.forEach(([f, t, d], i) => {
  const x = 1.45 + i * 3.85;
  const pw = phone(s, f, x, 1.95, 3.95, t + " home screen");
  s.addText(t, T({ x: x - 0.4, y: 6.05, w: pw + 0.8, h: 0.35, fontSize: 18, bold: true, align: "center" }));
  s.addText(d, T({ x: x - 0.4, y: 6.4, w: pw + 0.8, h: 0.4, fontSize: 13, color: HEX.slate, align: "center" }));
});
s.addNotes("Lead with the prospect's own sector. The prototype has a Sector switch: show them their sector live.");

// ---------------------------------------------------------------- 9 sector table
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Your sector" });
s.addText("What it looks like in your sector", { placeholder: "title" });
const head = (t) => ({ text: t, options: { bold: true, color: HEX.white, fill: { color: HEX.navy } } });
const rows = [
  [head("Sector"), head("Field teams"), head("What they capture"), head("What managers see")],
  ["Microfinance and lenders", "Sales agents, loan officers", "Prospects, leads, KYC, applications", "Funnel, approvals, money lent"],
  ["Banks and SACCOs", "Agents, mobilisers", "Account opening, member sign-up", "Reach and sign-ups by branch"],
  ["Insurance", "Agents, assessors", "Leads, proposals, claim photos", "Agent productivity, claims evidence"],
  ["Distributors and FMCG", "Sales reps, merchandisers", "Orders, stock, shelf photos", "Outlet coverage, order value"],
  ["NGOs and development", "Field officers, enumerators", "Households, surveys, site photos", "Programme reach, donor reports"],
];
s.addTable(rows, { x: M, y: 1.65, w: W - 2 * M, colW: [2.9, 2.7, 3.2, 3.333], fontSize: 15, fontFace: "Calibri",
  color: HEX.ink, border: { type: "solid", pt: 0.75, color: HEX.line }, fill: { color: HEX.white }, rowH: 0.72,
  valign: "middle", margin: 0.12 });
s.addNotes("Use the row that matches the prospect. The same platform is set up with that sector's own forms, reports " +
  "and workflow.");

// ---------------------------------------------------------------- 10 what changes
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Your sector" });
s.addText("What changes for your organisation", { placeholder: "title" });
const chg = [["Staff report their own visits", "Visits verified by GPS, with time and photos"],
  ["Paper forms carried back to the office", "Digital forms, checked and saved at the visit"],
  ["Follow-ups in notebooks", "Every follow-up planned, tracked and flagged when late"],
  ["Targets worked out by hand", "Targets and progress counted from real activity"],
  ["Monthly reports, late decisions", "Live dashboards and morning alerts"]];
const colW = (W - 2 * M - 0.5) / 2;
s.addText("Today", T({ x: M, y: 1.55, w: colW, h: 0.45, fontSize: 18, bold: true, color: HEX.slate }));
s.addText("With SalesCore", T({ x: M + colW + 0.5, y: 1.55, w: colW, h: 0.45, fontSize: 18, bold: true, color: HEX.greenDark }));
chg.forEach(([a, b], i) => {
  const y = 2.1 + i * 0.86;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y, w: colW, h: 0.7, fill: { color: "E7ECF1" }, line: { color: "E7ECF1" },
    rectRadius: 0.1 });
  s.addText(a, T({ x: M + 0.25, y, w: colW - 0.5, h: 0.7, fontSize: 16, color: HEX.slate, valign: "middle" }));
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M + colW + 0.5, y, w: colW, h: 0.7, fill: { color: "FDEEDD" },
    line: { color: "FDEEDD" }, rectRadius: 0.1 });
  s.addText(b, T({ x: M + colW + 0.75, y, w: colW - 0.5, h: 0.7, fontSize: 16, bold: true, color: HEX.ink, valign: "middle" }));
});
s.addNotes("These changes come with the product as it stands today; the first month fits them to the client's own teams.");

// ---------------------------------------------------------------- 11 control + on request
pres.addSection({ title: "Delivery" });
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Delivery" });
s.addText("Control built in, more on request", { placeholder: "title" });
const lw = 6.2;
card(s, M, 1.55, lw, 5.0);
s.addText("Control and security", T({ x: M + 0.4, y: 1.8, w: lw - 0.8, h: 0.5, fontSize: 20, bold: true }));
const ctrl = ["Roles and access for field staff, supervisors, managers and admins",
  "Maker-checker approvals with limits per branch",
  "Audit trail of every change, frozen at the time it was made",
  "Users switched off at once; their phones signed out",
  "Data handled in line with Uganda’s Data Protection and Privacy Act"];
s.addText(ctrl.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < ctrl.length - 1 } })),
  T({ x: M + 0.4, y: 2.45, w: lw - 0.8, h: 3.9, fontSize: 16, color: HEX.ink, paraSpaceAfter: 10, valign: "top" }));
const rx = M + lw + 0.4, rw = W - M - rx;
card(s, rx, 1.55, rw, 5.0, "E6EEF7");
s.addText("Tailored on request", T({ x: rx + 0.4, y: 1.8, w: rw - 0.8, h: 0.5, fontSize: 20, bold: true, color: HEX.teal }));
s.addText("Added after we assess your needs, so you pay only for what you use.",
  T({ x: rx + 0.4, y: 2.3, w: rw - 0.8, h: 0.5, fontSize: 14, color: HEX.slate }));
const extra = ["AI insights and recommendations", "Mobile money", "Core banking, ERP and CRM", "E-signatures",
  "Face verification", "Incentive and commission rules"];
extra.forEach((t, i) => {
  const x = rx + 0.4 + (i % 2) * ((rw - 0.8) / 2), y = 3.05 + Math.floor(i / 2) * 1.05;
  const pw = (rw - 0.8) / 2 - 0.2;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: pw, h: 0.8, fill: { color: HEX.white }, line: { color: "C9D8EA" },
    rectRadius: 0.1 });
  s.addText(t, T({ x: x + 0.2, y, w: pw - 0.4, h: 0.8, fontSize: 14, bold: true, color: HEX.ink, valign: "middle" }));
});
s.addNotes("Left: what every client gets. Right: what we add for clients who need it, after an assessment. Not every " +
  "client needs e-signatures or face verification; integrations are scoped per client.");

// ---------------------------------------------------------------- 12 ready today, fitted to you
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Delivery" });
s.addText("Ready today, fitted to you", { placeholder: "title" });
const half = (W - 2 * M - 0.5) / 2;
const sides = [
  ["Built and working today", "What every client gets on day one", HEX.navy, "E6EEF7", [
    "Field app for Android, working offline", "Visits checked by GPS at the customer’s location",
    "Targets, visit plans and follow-ups", "Customer records, forms and photos",
    "Approvals with limits by role and branch", "Live dashboards, reports and exports",
    "Roles, access and a full audit trail"]],
  ["Fitted to you in the first month", "Set up from what we learn in week one", HEX.orange, "FDEEDD", [
    "Your products, services or programmes", "Your forms, fields and the words your teams use",
    "Your approval rules and limits", "Your branches, regions, routes and teams",
    "Your reports and targets", "Your logo and colours",
    "Links to your other systems, where agreed"]],
];
sides.forEach(([t, sub, col, tint, items], i) => {
  const x = M + i * (half + 0.5), y = 1.5;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: half, h: 4.55, fill: { color: tint }, line: { color: tint },
    rectRadius: 0.12, objectName: i === 0 ? "built card" : "fitted card" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: half, h: 0.12, fill: { color: col }, line: { color: col },
    rectRadius: 0.06 });
  s.addText(t, T({ x: x + 0.4, y: y + 0.3, w: half - 0.8, h: 0.5, fontSize: 21, bold: true, color: col }));
  s.addText(sub, T({ x: x + 0.4, y: y + 0.8, w: half - 0.8, h: 0.4, fontSize: 14, color: HEX.slate }));
  items.forEach((it, j) => {
    const yy = y + 1.35 + j * 0.44;
    s.addShape(pres.shapes.OVAL, { x: x + 0.42, y: yy + 0.1, w: 0.2, h: 0.2, fill: { color: col }, line: { color: col } });
    s.addText(it, T({ x: x + 0.8, y: yy, w: half - 1.2, h: 0.4, fontSize: 15, color: HEX.ink, valign: "middle" }));
  });
});
s.addText([{ text: "You see it working before you sign. ", options: { bold: true, color: HEX.navy } },
  { text: "The interviews are only to fit it to how you already work.", options: { color: HEX.ink } }],
  T({ x: M, y: 6.25, w: W - 2 * M, h: 0.5, fontSize: 17, valign: "middle" }));
s.addNotes("This is the confidence slide. The left column exists and works today; offer to show any item live. " +
  "The right column is settings and set-up from the first week's interviews, not new software. Anything bigger, " +
  "such as links to a core banking system, is agreed and priced before signing.");

// ---------------------------------------------------------------- 13 timeline
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Delivery" });
s.addText("From yes to live in about a month", { placeholder: "title" });
const phases = [["Learn", "Week 1", "We spend time with your field staff, managers and operations, and map how you work today", HEX.navy],
  ["Fit", "Weeks 2 and 3", "Your products, forms, approval rules, reports, places and branding set up; you review it each week", HEX.navy],
  ["Test and train", "Week 4", "Your team tries it on real work; admins, supervisors and field staff trained", HEX.navy],
  ["Go live", "End of month 1", "Your teams use it daily; we stay close as it settles in", HEX.green]];
const pw4 = (W - 2 * M - 3 * 0.3) / 4;
phases.forEach(([t, when, d, col], i) => {
  const x = M + i * (pw4 + 0.3), y = 1.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: pw4, h: 0.8, fill: { color: col }, line: { color: col }, rectRadius: 0.1 });
  s.addText(t, T({ x: x + 0.2, y, w: pw4 - 0.4, h: 0.8, fontSize: 20, bold: true, color: col === HEX.green ? HEX.deep : HEX.white, align: "center",
    valign: "middle" }));
  s.addText(when, T({ x, y: y + 1.0, w: pw4, h: 0.4, fontSize: 16, bold: true, color: HEX.ink, align: "center" }));
  s.addText(d, T({ x: x + 0.15, y: y + 1.5, w: pw4 - 0.3, h: 1.6, fontSize: 15, color: HEX.slate, align: "center", valign: "top" }));
});
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.15, w: W - 2 * M, h: 0.95, fill: { color: "E6EEF7" },
  line: { color: "E6EEF7" }, rectRadius: 0.1 });
s.addText([{ text: "Nothing is built from scratch. ", options: { bold: true, color: HEX.navy } },
  { text: "The platform already works; the month is spent fitting it to the way your teams already work.",
    options: { color: HEX.ink } }], T({ x: M + 0.3, y: 5.15, w: W - 2 * M - 0.6, h: 0.95, fontSize: 17, valign: "middle" }));
s.addNotes("Stress that the software exists and works: the client has just seen it. The first week is not discovery " +
  "for a new build: it is listening, so the system fits their products, approvals and reports exactly. Integrations " +
  "with other systems, if any, are agreed in that first week and may add time.");

// ---------------------------------------------------------------- 14 pricing
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Delivery" });
s.addText("Pricing that grows with your team", { placeholder: "title" });
const tiers = [["Starter", "Up to 50 users", "USD 15 to 20"], ["Growth", "51 to 250 users", "USD 10 to 15"],
  ["Enterprise", "250+ users", "USD 5 to 10"]];
const tw3 = (W - 2 * M - 2 * 0.4) / 3;
tiers.forEach(([t, u, p], i) => {
  const x = M + i * (tw3 + 0.4), y = 1.65;
  card(s, x, y, tw3, 3.1, i === 1 ? "E6EEF7" : HEX.white);
  s.addText(t, T({ x: x + 0.4, y: y + 0.35, w: tw3 - 0.8, h: 0.5, fontSize: 22, bold: true, color: i === 1 ? HEX.navy : HEX.ink }));
  s.addText(u, T({ x: x + 0.4, y: y + 0.9, w: tw3 - 0.8, h: 0.4, fontSize: 15, color: HEX.slate }));
  s.addText(p, T({ x: x + 0.4, y: y + 1.55, w: tw3 - 0.8, h: 0.75, fontSize: 34, bold: true }));
  s.addText("per active user, per month", T({ x: x + 0.4, y: y + 2.3, w: tw3 - 0.8, h: 0.4, fontSize: 14, color: HEX.slate }));
});
s.addText([{ text: "Plus a one-time setup for your tailoring and integrations: ", options: { color: HEX.slate } },
  { text: "[setup fee, agreed at signing]", options: { bold: true, color: HEX.ink } }],
  T({ x: M, y: 5.05, w: W - 2 * M, h: 0.45, fontSize: 16 }));
s.addText("Pay only for active users · see it on your own phones before you sign · your rate fixed in the agreement.",
  T({ x: M, y: 5.55, w: W - 2 * M, h: 0.45, fontSize: 15, color: HEX.slate }));
s.addNotes("Confirm the number of active users at the demo, then fix the per-user rate in the agreement. The setup " +
  "fee covers fitting SalesCore to the client in the first month, and any integrations.");

// ---------------------------------------------------------------- 15 next steps (dark)
s = pres.addSlide({ masterName: "DARK", sectionTitle: "Delivery" });
s.addText("Next steps", { placeholder: "title" });
const next = [["See it working with your team", "A live demo on your own phones and laptops, with your managers."],
  ["Agree and sign", "Users, sectors and any integrations confirmed; your rate fixed."],
  ["Live in about a month", "Week one with your teams, then fitted, tested, trained and live."]];
next.forEach(([t, d], i) => {
  const y = 1.75 + i * 1.25;
  badge(s, M, y, String(i + 1), HEX.green, HEX.navy, 0.6);
  s.addText(t, T({ x: M + 0.9, y: y - 0.05, w: 7, h: 0.5, fontSize: 22, bold: true, color: HEX.white }));
  s.addText(d, T({ x: M + 0.9, y: y + 0.45, w: 7, h: 0.45, fontSize: 16, color: HEX.mist }));
});
s.addText("Try it now", T({ x: M, y: 5.6, w: 3, h: 0.4, fontSize: 16, bold: true, color: HEX.green }));
s.addText("fieldsense-ai.vercel.app", T({ x: M, y: 6.0, w: 6, h: 0.45, fontSize: 18, color: HEX.white,
  hyperlink: { url: "https://fieldsense-ai.vercel.app" } }));
s.addText("[Name, title] · Nexa AI · [phone] · [email]", T({ x: M, y: 6.55, w: 8, h: 0.4, fontSize: 15, color: HEX.mist }));
phone(s, "dist-order.png", 9.6, 1.05, 5.3, "Taking an order in the SalesCore app");
s.addNotes("Close by booking step one: a demo with their managers and a few field staff, on their own phones. Leave " +
  "the prototype link with them so they can click through it again.");

pres.writeFile({ fileName: OUT }).then(async () => {
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
});
