"""The Investments edition (Alpha Asset Managers' demo), 18 Dec 2026, evening.

How a fund manager's field team works, as the developer described it after looking at Alpha's site and an insurer's
agent app:

  Prospect   a Financial Advisor meets someone in the field and adds them: name, phone, the GPS point, a few details,
             and optionally where (region to village, only for reports and the map).
  Lead       the advisor goes back, helps them open an account on Alpha's own system and pay the first deposit
             (from UGX 100,000 for the Alpha Income Fund), then records Alpha's application number here.
  Investor   when Alpha opens the account, the advisor edits the client and enters the account number.

A client can hold many accounts (Alpha Income Fund, Alpha Dollar Fund, a separately managed account, a pension
mandate). Nothing is approved in FieldSense: Alpha's system decides; FieldSense follows the field work. Appointments
("come back on Thursday") go to the advisor's calendar. The manager watches the team on the dashboard: the map of
where each advisor went, the funnel, the advisors, clients, accounts, users, roles, locations and the audit trail.

One app: every menu item, tab and button opens a screen; sign-in and sign-out stay in the edition. Sample data only.
"""
from __future__ import annotations

from charts import StreetMap, agent_dot, funnel, map_pin, ring
from kit import (AMBER, BLUE, BRAND, CARD, FAINT, GREEN, GREEN_D, INK, INK2, LINE, LINE2, MUTED, RED, SVG, TEAL,
                 VIOLET, YELLOW, avatar, button, checkbox, chip, field, radio, tint, toggle, tw, wordmark)
from mobile import BG, MH, MW, NAV_ITEMS, PAD, app_bar, bottom_nav, footer, gesture, m_field, phone, status_bar
from web import H, W, X0, X1, Y0, filter_btn, kpi, page_head, shell

# ------------------------------------------------------------------ words, people, data
ORG = "Alpha Asset Managers"
ROLE_FIELD = "Financial Advisor"
MANAGER = ("Robert Kato", "Head of Sales", "RK")
STAGE_COL = {"Prospect": VIOLET, "Lead": TEAL, "Investor": GREEN}
PRODUCTS = [("Alpha Income Fund", "UGX · low risk · from UGX 100,000"),
            ("Alpha Dollar Fund", "USD · low to medium risk · from USD 1,000"),
            ("Separately managed account", "UGX or USD · bespoke · from UGX 200M"),
            ("Pension mandate", "for retirement benefit schemes")]

ADVISORS = [  # name, initials, area, prospects, leads, investors, placed, meetings, last seen
    ("Eva Nalubega", "EN", "Kira · Wakiso", "48", "14", "11", "41.2M", "62", "10:42 am · Bweyogerere"),
    ("Betty Akello", "BA", "Ntinda · Kampala", "44", "12", "9", "36.5M", "58", "10:15 am · Ntinda"),
    ("Victory Ainembabazi", "VA", "Mukono", "39", "11", "8", "30.0M", "55", "9:58 am · Seeta"),
    ("Daniel Okiror", "DO", "Entebbe road", "31", "7", "5", "18.4M", "47", "Yesterday 5:20 pm"),
    ("Juliet Atim", "JA", "Najjera · Kira", "28", "6", "4", "12.9M", "41", "9:30 am · Najjera"),
    ("Brian Ouma", "BO", "Nansana", "9", "1", "0", "0", "12", "6 days ago"),
]
ADV_COL = [BRAND, TEAL, VIOLET, AMBER, GREEN, RED]

CLIENTS = [  # name, initials, stage, advisor, village · sub-county, next appointment, accounts
    ("Sarah Nambi", "SN", "Lead", "Eva Nalubega", "Kirinya · Bweyogerere", "Thu 20 Dec, 10:00 am", "APP-77310"),
    ("Paul Kintu", "PK", "Investor", "Eva Nalubega", "Kyaliwajjala · Kira", "None", "AIF-20431, ADF-00912"),
    ("John Ssemakula", "JS", "Prospect", "Betty Akello", "Ntinda II · Nakawa", "Today 4:00 pm", "None yet"),
    ("Grace Atuhaire", "GA", "Investor", "Victory Ainembabazi", "Seeta · Goma", "None", "ADF-00977"),
    ("Ivan Mutebi", "IM", "Prospect", "Juliet Atim", "Najjera I · Kira", "Fri 21 Dec, 9:00 am", "None yet"),
    ("Halima Nakato", "HN", "Lead", "Victory Ainembabazi", "Namanve · Mukono", "Mon 24 Dec, 2:00 pm", "APP-77298"),
    ("Kintu Holdings Ltd", "KH", "Investor", "Betty Akello", "Ntinda · Nakawa", "None", "SMA-00317"),
]

# The web console's menu: every item opens a screen of this edition.
NAV = [("OVERVIEW", [("Overview", "grid"), ("Field map", "map")]),
       ("CLIENTS", [("Clients", "users"), ("Accounts", "wallet")]),
       ("TEAM", [("Advisors", "briefcase")]),
       ("ADMIN", [("Locations", "layers"), ("Users", "user"), ("Roles & permissions", "shield"),
                  ("Audit trail", "history")])]
NAV_TARGET = {"Overview": "i01", "Field map": "i20", "Clients": "i21", "Accounts": "i23", "Advisors": "i25",
              "Locations": "i26", "Users": "i27", "Roles & permissions": "i28", "Audit trail": "i29"}

# The advisor's phone: four tabs, each a screen.
NAV_ITEMS["advisor"] = [("Home", "home", "i02"), ("Clients", "users", "i05"), ("Calendar", "calendar", "i11"),
                        ("Me", "user", "i07")]


def _shell(key_title, active, crumbs):
    return shell(key_title, active, crumbs, user=MANAGER, period="Month", nav=NAV, nav_target=NAV_TARGET, badges={},
                 search="Search clients, advisors, accounts…", app_who="Financial Advisors", app_link="i02",
                 home_target="i01", signout="i00")


def _stage_chip(s, x, y, stage, anchor_end=False, h=24, size=12):
    w = tw(stage, size, 600) + 30
    chip(s, x - w if anchor_end else x, y, stage, STAGE_COL.get(stage, MUTED), h=h, size=size, dot=True)
    return w


def _pin_shape(s, cx, cy, r, fill="#FFFFFF", dot=YELLOW, op=None):
    """The FieldSense pin at any size: head centred on (cx, cy), radius r."""
    t = cy + 1.8125 * r
    s.path(f"M{cx:.1f} {t:.1f} C{cx:.1f} {t:.1f} {cx - r:.1f} {cy + 0.8 * r:.1f} {cx - r:.1f} {cy:.1f} "
           f"A{r:.1f} {r:.1f} 0 1 1 {cx + r:.1f} {cy:.1f} C{cx + r:.1f} {cy + 0.8 * r:.1f} {cx:.1f} {t:.1f} "
           f"{cx:.1f} {t:.1f} Z", fill=fill, op=op)
    if dot:
        s.circle(cx, cy, 0.41 * r, fill=dot)


def _hero_defs(s, gid="fsHero"):
    s.raw(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
          '<stop offset="0" stop-color="#02142F"/><stop offset="0.55" stop-color="#03306A"/>'
          '<stop offset="1" stop-color="#0A5CC0"/></linearGradient>'
          f'<radialGradient id="{gid}Glow" cx="0.18" cy="0.92" r="0.7">'
          '<stop offset="0" stop-color="#F18514" stop-opacity="0.32"/>'
          '<stop offset="1" stop-color="#F18514" stop-opacity="0"/></radialGradient></defs>')


# ------------------------------------------------------------------ the sign-in (the whole prototype, 18 Dec 2026)
def web_login(general=True):
    """The FieldSense AI sign-in: a split screen. Left, the field as a deep-blue scene (the pin sending signal rings,
    live moments from the field as glass cards); right, a calm form. `general` adds the industry chips of the demo;
    the Alpha edition signs in straight to its overview."""
    s = SVG(W, H, "00 Sign in" if general else "I0 Investments: sign in")
    s.soft = True
    _hero_defs(s)
    lw = 1060
    s.rect(0, 0, lw, H, fill="url(#fsHero)", name="hero")
    s.rect(0, 0, lw, H, fill="url(#fsHeroGlow)", name="hero glow")
    with s.g("signal rings", opacity=0.10):
        for r in (150, 250, 360, 480, 610):
            s.circle(640, 610, r, fill="none", stroke="#FFFFFF", sw=2)
    with s.g("pin"):
        s.circle(640, 610, 96, fill="#FFFFFF", op=0.06)
        _pin_shape(s, 640, 586, 46)
    with s.g("brand"):
        wordmark(s, 80, 104, 30, color="#FFFFFF")
        s.text(82, 134, "for " + ORG if not general else "Field Force · by Nexa AI", 14, 400, "#9DB8DA")
    with s.g("headline"):
        s.text(80, 250, "See the field.", 54, 800, "#FFFFFF")
        s.text(80, 316, "Grow every client.", 54, 800, YELLOW)
        s.text(80, 362, "Visits verified by GPS, a pipeline that fills itself, and the team on one map.", 18, 400,
               "#BFD2EA")

    def glass(x, y, w, h, name):
        s.rect(x, y, w, h, fill="#FFFFFF", rx=18, op=0.10, stroke="#3F72B6", name=name)

    with s.g("moment: check-in"):
        glass(760, 440, 260, 86, "check-in card")
        avatar(s, 796, 483, 18, "EN", TEAL)
        s.text(824, 476, "Eva checked in", 15, 700, "#FFFFFF")
        s.text(824, 498, "Bweyogerere · 8 m away", 12.5, 400, "#BFD2EA")
        s.circle(1000, 462, 5, fill=GREEN)
    with s.g("moment: new investor"):
        glass(230, 700, 280, 86, "investor card")
        s.rect(250, 722, 42, 42, fill=YELLOW, rx=12)
        s.icon("wallet", 260, 732, 22, "#FFFFFF", 2)
        s.text(306, 738, "New investor", 15, 700, "#FFFFFF")
        s.text(306, 760, "Alpha Income Fund · AIF-20431", 12.5, 400, "#BFD2EA")
    with s.g("moment: today"):
        glass(700, 760, 250, 110, "today card")
        s.text(722, 792, "MEETINGS TODAY", 11, 700, "#9DB8DA", spacing=0.8)
        s.text(722, 838, "128", 36, 800, "#FFFFFF")
        for i, h in enumerate([18, 26, 22, 34, 30, 42, 48]):
            s.rect(830 + i * 15, 858 - h, 9, h, fill=YELLOW if i == 6 else "#FFFFFF", rx=3, op=1 if i == 6 else 0.35)
    with s.g("promises"):
        for i, t in enumerate(["Works offline", "GPS-verified visits", "Audit trail on every change"]):
            x = 80 + i * 230
            s.icon("check", x, H - 92, 18, YELLOW, 2.4)
            s.text(x + 26, H - 78, t, 14, 600, "#DCE7F5")
    with s.g("theme switch"):
        s.circle(W - 72, 72, 22, fill=CARD, shadow=True)
        s.icon("moon", W - 83, 61, 22, INK, 2)
    s.link(W - 96, 48, 48, 48, "!theme")
    # the form
    fx, fw = lw + 150, 560
    with s.g("form"):
        s.text(fx, 250, "Sign in", 36, 800, INK)
        s.text(fx, 286, "Welcome back. Use your work account.", 16, 400, MUTED)
        field(s, fx, 330, fw, "Work email or staff ID", "LU-0142" if general else "robert.kato", h=52,
              icon="user")
        field(s, fx, 430, fw, "Password", "••••••••••••", h=52, icon="lock", suffix="Show")
        checkbox(s, fx, 512, True)
        s.text(fx + 28, 526, "Keep me signed in on this computer", 13.5, 400, INK2)
        s.text(fx + fw, 526, "Forgot password?", 13.5, 600, BRAND, anchor="end")
        button(s, fx, 560, "Sign in", "primary", icon="arrowright", w=fw, h=54, size=16)
        s.link(fx, 560, fw, 54, "w01" if general else "i01")
        s.line(fx, 650, fx + fw / 2 - 30, 650, LINE)
        s.line(fx + fw / 2 + 30, 650, fx + fw, 650, LINE)
        s.text(fx + fw / 2, 655, "or", 13, 400, MUTED, anchor="middle")
        hw = (fw - 12) / 2
        button(s, fx, 676, "Microsoft", "outline", icon="grid", w=hw, h=48, size=14)
        button(s, fx + hw + 12, 676, "Google", "outline", icon="globe", w=hw, h=48, size=14)
        s.link(fx, 676, fw, 48, "w01" if general else "i01")
        s.icon("shield", fx, 756, 18, GREEN_D, 2)
        s.text(fx + 26, 770, "Protected by two-step verification", 13, 400, MUTED)
    if general:
        with s.g("demo industry"):
            s.text(fx, 846, "DEMO · INDUSTRY", 11, 700, FAINT, spacing=0.8)
            x = fx
            for i, (nm, tgt) in enumerate([("Lending", "w01"), ("Distribution", "d01"), ("NGO", "n01"),
                                           ("Investments", "i01")]):
                w = tw(nm, 13, 600) + 32
                s.rect(x, 860, w, 36, fill=BRAND if i == 0 else CARD, rx=18, stroke=None if i == 0 else LINE)
                s.text(x + w / 2, 883, nm, 13, 600, "#FFFFFF" if i == 0 else INK2, anchor="middle")
                s.link(x, 860, w, 36, tgt)
                x += w + 10
        s.text(fx, 950, "In the field? Open the Android app →", 14, 600, BRAND)
        s.link(fx, 930, 300, 30, "m02")
    else:
        s.text(fx, 860, "Financial Advisors? Open the Android app →", 14, 600, BRAND)
        s.link(fx, 840, 330, 30, "i00b")
    s.text(lw + (W - lw) / 2, H - 36, "FieldSense AI by Nexa AI · sample data", 12, 400, FAINT, anchor="middle")
    return s


def phone_login(general=True):
    """The app's sign-in: the field scene on top, a sheet with the form below."""
    s = phone("M2 Sign in" if general else "I0b Investments: sign in", bg=BG, time="08:02")
    _hero_defs(s, "fsPh")
    s.rect(0, 0, MW, 360, fill="url(#fsPh)", name="hero")
    s.rect(0, 0, MW, 360, fill="url(#fsPhGlow)", name="hero glow")
    status_bar(s, dark=True, time="08:02")
    with s.g("signal rings", opacity=0.12):
        for r in (70, 120, 175):
            s.circle(MW / 2, 176, r, fill="none", stroke="#FFFFFF", sw=1.6)
    _pin_shape(s, MW / 2, 160, 24)
    wordmark(s, MW / 2, 278, 22, color="#FFFFFF", anchor="middle", mark=False)
    s.text(MW / 2, 304, "See the field. Grow every client.", 13, 400, "#BFD2EA", anchor="middle")
    s.rect(0, 330, MW, MH - 330, fill=BG, rx=28, name="sheet")
    s.text(PAD, 372, "Sign in", 22, 800, INK)
    s.text(PAD, 394, "Works offline after the first sign-in", 12, 400, MUTED)
    y = 412
    y += m_field(s, y, "Username, email or phone", "eva.nalubega" if not general else "sarah.namuli",
                 icon="user") + 10
    y += m_field(s, y, "Password", "••••••••••", icon="lock", suffix="Show") + 18
    button(s, PAD, y, "Sign in", "primary", w=MW - 2 * PAD, h=48, size=15)
    s.link(PAD, y, MW - 2 * PAD, 48, "m02b" if general else "i02")
    y += 64
    s.text(MW / 2, y, "Use your fingerprint next time", 12, 600, BRAND, anchor="middle")
    if general:
        with s.g("demo"):
            y = 674
            s.text(MW / 2, y, "DEMO · SIGN IN AS", 10.5, 700, FAINT, anchor="middle", spacing=0.8)
            bw = (MW - 2 * PAD - 10) / 2
            for i, (ini, nm, role, tgt) in enumerate([("SN", "Sarah Namuli", "Sales Agent", "m03"),
                                                      ("JB", "Joel Byaruhanga", "Relationship Officer", "m20")]):
                x = PAD + i * (bw + 10)
                s.rect(x, y + 10, bw, 46, fill=CARD, rx=14, stroke=LINE)
                avatar(s, x + 22, y + 33, 14, ini, BRAND if i == 0 else TEAL)
                s.text(x + 42, y + 30, nm, 12, 700, INK, maxw=bw - 48)
                s.text(x + 42, y + 46, role, 10.5, 400, MUTED, maxw=bw - 48)
                s.link(x, y + 10, bw, 46, tgt)
            w = (MW - 2 * PAD - 18) / 4
            for i, (nm, tgt) in enumerate([("Lending", "m03"), ("Distribution", "d02"), ("NGO", "n02"),
                                           ("Investments", "i02")]):
                x = PAD + i * (w + 6)
                s.rect(x, 744, w, 30, fill=BRAND if i == 0 else CARD, rx=15, stroke=None if i == 0 else LINE)
                s.text(x + w / 2, 764, nm, 11, 600, "#FFFFFF" if i == 0 else INK2, anchor="middle")
                s.link(x, 744, w, 30, tgt)
    else:
        s.text(MW / 2, 700, "For " + ORG + "'s " + ROLE_FIELD + "s", 11.5, 400, MUTED, anchor="middle")
    gesture(s)
    return s


# ------------------------------------------------------------------ web: the overview
def _table(s, x, y, w, cols, rows, row_h=56, link=None, links=None, chip_cols=()):
    """A table card body: cols (label, width, align); rows (name, initials, sub, *cells). Cells whose column index is
    in chip_cols are drawn as stage / status chips."""
    tot = sum(c[1] for c in cols)
    k = (w - 48) / tot
    s.rect(x + 1, y, w - 2, 36, fill="#F7F8FB", name="table head")
    # a text column after a number column starts a little in, so the two never touch
    gap = [28 if j and al == "start" and cols[j - 1][2] == "end" else 0 for j, (_l, _w, al) in enumerate(cols)]
    cx = x + 24
    for j, (lab, cw, al) in enumerate(cols):
        cw *= k
        s.text(cx + (cw - 12 if al == "end" else gap[j]), y + 23, lab, 11, 600, MUTED,
               anchor="end" if al == "end" else "start", spacing=0.6)
        cx += cw
    for i, (nm, ini, sub, *cells) in enumerate(rows):
        ry = y + 36 + i * row_h
        if i:
            s.line(x + 24, ry, x + w - 24, ry, LINE)
        cx = x + 24
        if ini:
            avatar(s, cx + 16, ry + row_h / 2, 15, ini, ADV_COL[i % len(ADV_COL)])
            tx = cx + 42
        else:
            tx = cx
        s.text(tx, ry + row_h / 2 - 2, nm, 13.5, 600, INK, maxw=cols[0][1] * k - (tx - cx) - 8)
        s.text(tx, ry + row_h / 2 + 15, sub, 11.5, 400, MUTED, maxw=cols[0][1] * k - (tx - cx) - 8)
        cx += cols[0][1] * k
        for j, v in enumerate(cells):
            cw = cols[j + 1][1] * k
            al = cols[j + 1][2]
            if j + 1 in chip_cols:
                if al == "end":
                    _status(s, cx + cw - 12, ry + row_h / 2 - 12, v, anchor_end=True)
                else:
                    _status(s, cx, ry + row_h / 2 - 12, v)
            elif al == "end":
                s.text(cx + cw - 12, ry + row_h / 2 + 5, v, 13.5, 400, INK, anchor="end")
            else:
                g = gap[j + 1]
                s.text(cx + g, ry + row_h / 2 + 5, v, 13.5, 400, INK2, maxw=cw - 12 - g)
            cx += cw
        tgt = (links[i] if links else None) or link
        if tgt:
            s.link(x, ry, w, row_h, tgt)


STATUS_COL = {**STAGE_COL, "Account opened": GREEN, "Application": BLUE, "Active": GREEN, "Invited": AMBER,
              "Silent": RED, "Behind": RED, "Due today": AMBER, "Planned": MUTED, "Done": TEAL, "Overdue": RED}


def _status(s, x, y, label, anchor_end=False):
    w = tw(label, 12, 600) + 30
    chip(s, x - w if anchor_end else x, y, label, STATUS_COL.get(label, BLUE), h=24, size=12, dot=True)
    return w


def i01_overview():
    s = _shell("I1 Investments: overview", "Overview", ["Investments", "Overview"])
    page_head(s, "Overview", f"{ORG} · 24 Financial Advisors · December 2026 · sample data")
    x = X1
    x -= filter_btn(s, x - 170, Y0 + 13, "Advisor", "All", w=170) + 12
    x -= filter_btn(s, x - 190, Y0 + 13, "Region", "Central", w=190) + 12
    kp = [("userplus", VIOLET, "Prospects added", "1,284", "this month · 31 a day", None, None, "+12% vs Nov"),
          ("file", TEAL, "Leads", "412", "32% of prospects · first deposit paid", None, None, None),
          ("usercheck", GREEN, "Investors", "318", "77% of leads · account opened", None, None, "+18% vs Nov"),
          ("wallet", GREEN_D, "Money placed", "UGX 3.2B", "first deposits and top-ups", None, None, None),
          ("calendar", AMBER, "Meetings held", "1,906", "of 2,100 planned · 91%", 0.91, None, None),
          ("users", RED, "Active advisors", "22 / 24", "2 silent this week", 22 / 24, None, None)]
    gap = 16
    kw = (X1 - X0 - gap * 5) / 6
    y = Y0 + 84
    for i, k in enumerate(kp):
        kpi(s, X0 + i * (kw + gap), y, kw, 140, *k)
    # map + funnel
    y += 160
    mw = (X1 - X0) * 0.6
    s.rect(X0, y, mw, 340, fill=CARD, rx=12, stroke=LINE, name="map card")
    s.text(X0 + 24, y + 34, "Where the team worked today", 17, 600, INK)
    s.text(X0 + mw - 24, y + 34, "Open the field map →", 13, 600, BRAND, anchor="end")
    m = StreetMap(s, X0 + 16, y + 52, mw - 32, 272, seed=11)
    for (fx, fy), (nm, ini, *_r), col in zip([(0.3, 0.35), (0.55, 0.25), (0.8, 0.55), (0.2, 0.7), (0.62, 0.72)],
                                             ADVISORS, ADV_COL):
        px, py = m.P(fx, fy)
        agent_dot(s, px, py, ini, col, live=True, name=f"advisor {nm}")
    for q, st in [((0.36, 0.42), "Prospect"), ((0.27, 0.28), "Lead"), ((0.5, 0.3), "Investor"),
                  ((0.6, 0.2), "Prospect"), ((0.76, 0.6), "Lead"), ((0.86, 0.48), "Prospect"),
                  ((0.24, 0.62), "Investor"), ((0.68, 0.78), "Prospect")]:
        map_pin(s, *m.P(*q), STAGE_COL[st], None, 0.7)
    s.link(X0, y, mw, 340, "i20")
    fx = X0 + mw + 20
    fw = X1 - fx
    s.rect(fx, y, fw, 340, fill=CARD, rx=12, stroke=LINE, name="funnel card")
    s.text(fx + 24, y + 34, "Prospect to investor", 17, 600, INK)
    s.text(fx + 24, y + 56, "December · every advisor", 13, 400, MUTED)
    funnel(s, fx + 24, y + 88, fw - 48, [("Prospects", 1284, VIOLET), ("Leads", 412, TEAL),
                                         ("Investors", 318, GREEN)], row_h=52, gap=22, label_w=110,
           of="of prospects")
    s.link(fx, y, fw, 340, "i21")
    # advisors + attention
    y += 360
    th = H - 24 - y
    tw_ = (X1 - X0) * 0.66
    s.rect(X0, y, tw_, th, fill=CARD, rx=12, stroke=LINE, name="advisors card")
    s.text(X0 + 24, y + 34, "Advisors this month", 17, 600, INK)
    s.text(X0 + tw_ - 24, y + 34, "All advisors →", 13, 600, BRAND, anchor="end")
    rows = [(n, i, a, p, l, inv, pl) for n, i, a, p, l, inv, pl, *_r in ADVISORS[:5]]
    _table(s, X0, y + 52, tw_, [("ADVISOR", 260, "start"), ("PROSPECTS", 110, "end"), ("LEADS", 90, "end"),
                                ("INVESTORS", 110, "end"), ("PLACED (UGX)", 130, "end")], rows, row_h=(th - 96) / 5,
           link="i25")
    ax = X0 + tw_ + 20
    aw = X1 - ax
    s.rect(ax, y, aw, th, fill=CARD, rx=12, stroke=LINE, name="attention card")
    s.text(ax + 24, y + 34, "Needs attention", 17, 600, INK)
    for i, (t, sub, st, tgt) in enumerate([("Brian Ouma", "No visit for 6 days", "Silent", "i25"),
                                           ("Leads waiting", "23 without an account after 14 days", "Overdue",
                                            "i23"),
                                           ("Follow-ups today", "41 appointments across the team", "Due today",
                                            "i21"),
                                           ("Daniel Okiror", "47 meetings, rule is 60 a month", "Behind", "i25")]):
        ry = y + 58 + i * 64
        if i:
            s.line(ax + 24, ry - 8, X1 - 24, ry - 8, LINE)
        s.text(ax + 24, ry + 16, t, 14, 600, INK, maxw=aw - 170)
        s.text(ax + 24, ry + 36, sub, 12, 400, MUTED, maxw=aw - 170)
        _status(s, X1 - 24, ry + 6, st, anchor_end=True)
        s.link(ax, ry - 8, aw, 64, tgt)
    return s


# ------------------------------------------------------------------ web: the field map
def i20_field_map():
    s = _shell("I20 Investments: field map", "Field map", ["Investments", "Field map"])
    page_head(s, "Field map", "Where each Financial Advisor went today, in order, and every client they met")
    x = X1
    x -= filter_btn(s, x - 160, Y0 + 13, "Date", "Today", w=160) + 12
    x -= filter_btn(s, x - 200, Y0 + 13, "Advisor", "All 24", w=200) + 12
    x -= filter_btn(s, x - 260, Y0 + 13, "Place", "Central › Wakiso › Kira", w=260) + 16
    for lab, col in reversed([("Prospects", VIOLET), ("Leads", TEAL), ("Investors", GREEN)]):
        w = tw(lab, 13, 400) + 56
        x -= w
        toggle(s, x, Y0 + 22, True, color=col)
        s.text(x + 44, Y0 + 37, lab, 13, 400, INK2)
    my = Y0 + 80
    lw = 360
    mw = X1 - X0 - lw - 20
    mh = H - 24 - my
    s.rect(X0, my, mw, mh, fill=CARD, rx=12, stroke=LINE, name="map card")
    m = StreetMap(s, X0 + 1, my + 1, mw - 2, mh - 2, seed=5)
    paths = [  # each advisor's stops today, in order
        (0, [(0.12, 0.62), (0.2, 0.5), (0.3, 0.46), (0.36, 0.34), (0.44, 0.3)]),
        (1, [(0.55, 0.15), (0.6, 0.26), (0.68, 0.3), (0.74, 0.22)]),
        (2, [(0.7, 0.62), (0.78, 0.68), (0.86, 0.6), (0.9, 0.74)]),
    ]
    stages = ["Prospect", "Lead", "Prospect", "Investor", "Prospect", "Lead", "Prospect", "Prospect", "Investor",
              "Prospect", "Lead", "Prospect", "Prospect"]
    n = 0
    for ai, pts in paths:
        col = ADV_COL[ai]
        xy = [m.P(*p) for p in pts]
        s.poly(xy, stroke=col, sw=3, closed=False, dash="8 6", name=f"route {ADVISORS[ai][0]}")
        for j, (px, py) in enumerate(xy):
            st = stages[n % len(stages)]
            n += 1
            s.circle(px, py, 12, fill=STAGE_COL[st], stroke="#FFFFFF", sw=2)
            s.text(px, py + 4.5, str(j + 1), 11, 700, "#FFFFFF", anchor="middle")
        px, py = xy[-1]
        agent_dot(s, px + 22, py - 22, ADVISORS[ai][1], col, live=True, name=f"advisor {ADVISORS[ai][0]}")
    with s.g("visit card"):
        px, py = m.P(0.36, 0.34)
        bx, by_ = px + 30, py + 26
        s.rect(bx, by_, 330, 150, fill=CARD, rx=12, stroke=LINE)
        s.text(bx + 18, by_ + 30, "Stop 4 · Sarah Nambi", 15, 700, INK)
        _stage_chip(s, bx + 312, by_ + 14, "Lead", anchor_end=True)
        s.text(bx + 18, by_ + 56, "Eva Nalubega · 10:42 am · 38 minutes", 12.5, 400, INK2)
        s.text(bx + 18, by_ + 78, "GPS verified · 8 m from her saved point", 12.5, 400, GREEN_D)
        s.text(bx + 18, by_ + 100, "Kirinya · Bweyogerere · Kira · Wakiso", 12.5, 400, MUTED)
        s.text(bx + 18, by_ + 132, "Open the client →", 13, 600, BRAND)
        s.link(bx, by_, 330, 150, "i22")
    # the advisors' list
    lx = X1 - lw
    s.rect(lx, my, lw, mh, fill=CARD, rx=12, stroke=LINE, name="advisors list")
    s.text(lx + 20, my + 34, "Advisors today", 16, 700, INK)
    s.text(lx + 20, my + 56, "Stops · last seen", 12.5, 400, MUTED)
    for i, (nm, ini, area, *_r, last) in enumerate(ADVISORS):
        ry = my + 76 + i * 74
        if i:
            s.line(lx + 20, ry, lx + lw - 20, ry, LINE)
        avatar(s, lx + 38, ry + 37, 17, ini, ADV_COL[i])
        s.text(lx + 64, ry + 31, nm, 14, 600, INK, maxw=200)
        s.text(lx + 64, ry + 51, last, 12, 400, MUTED if i < 5 else RED, maxw=230)
        stops = ["5", "4", "4", "2", "3", "0"][i]
        s.text(lx + lw - 20, ry + 41, stops, 18, 800, INK if stops != "0" else RED, anchor="end")
        s.link(lx, ry, lw, 74, "i25")
    return s


# ------------------------------------------------------------------ web: clients, a client, accounts
def i21_clients():
    s = _shell("I21 Investments: clients", "Clients", ["Investments", "Clients"])
    page_head(s, "Clients", "Every person a Financial Advisor has met, from prospect to investor · newest first")
    button(s, X1, Y0 + 12, "Export", "outline", icon="download", anchor="end")
    y = Y0 + 70
    x = X0
    for i, (lab, n) in enumerate([("All", "2,014"), ("Prospects", "1,284"), ("Leads", "412"), ("Investors", "318")]):
        w = tw(f"{lab}  {n}", 13.5, 600) + 30
        on = i == 0
        s.rect(x, y, w, 36, fill=BRAND if on else CARD, rx=18, stroke=None if on else LINE)
        s.text(x + w / 2, y + 23, f"{lab}  {n}", 13.5, 600, "#FFFFFF" if on else INK2, anchor="middle")
        x += w + 10
    fx = X1
    for lab, val, w in reversed([("Region", "All", 150), ("District", "All", 150), ("Sub-county", "All", 170),
                                 ("Village", "All", 150), ("Advisor", "All", 160)]):
        fx -= w
        filter_btn(s, fx, y, lab, val, w=w)
        fx -= 10
    ty = y + 56
    s.rect(X0, ty, X1 - X0, H - 24 - ty, fill=CARD, rx=12, stroke=LINE, name="table card")
    rows = [(n, i, "0772 ··· ···", st, adv, place, nxt, acc) for n, i, st, adv, place, nxt, acc in CLIENTS]
    _table(s, X0, ty + 12, X1 - X0, [("CLIENT", 250, "start"), ("STAGE", 130, "start"), ("ADVISOR", 190, "start"),
                                     ("VILLAGE · SUB-COUNTY", 230, "start"), ("NEXT APPOINTMENT", 200, "start"),
                                     ("ACCOUNTS", 200, "start")], rows, row_h=78, chip_cols=(1,),
           links=["i22"] + [None] * 6, link="i22")
    return s


def i22_client():
    s = _shell("I22 Investments: Sarah Nambi", "Clients", ["Investments", "Clients", "Sarah Nambi"])
    y = Y0
    avatar(s, X0 + 30, y + 30, 30, "SN", VIOLET)
    s.text(X0 + 76, y + 24, "Sarah Nambi", 26, 700, INK)
    s.text(X0 + 76, y + 50, "0772 55··· ·· · added 2 Dec by Eva Nalubega · Kirinya, Bweyogerere", 14, 400, MUTED)
    _stage_chip(s, X0 + 76 + tw("Sarah Nambi", 26, 700) + 16, y + 6, "Lead")
    button(s, X1, y + 10, "Edit", "outline", icon="edit", anchor="end")
    # stage tracker
    y += 90
    s.rect(X0, y, X1 - X0, 110, fill=CARD, rx=12, stroke=LINE, name="stages")
    steps = [("Prospect", "2 Dec · met at her shop, GPS saved", True), ("Lead", "12 Dec · APP-77310 · UGX 100,000 paid", True),
             ("Investor", "Waiting for Alpha's account number", False)]
    sw_ = (X1 - X0 - 48) / 3
    for i, (st, sub, done) in enumerate(steps):
        sx = X0 + 24 + i * sw_
        col = STAGE_COL[st]
        s.circle(sx + 18, y + 40, 16, fill=col if done else CARD, stroke=col, sw=2.5)
        s.icon("check" if done else "clock", sx + 8, y + 30, 20, "#FFFFFF" if done else col, 2.4)
        if i < 2:
            s.line(sx + 42, y + 40, sx + sw_ - 8, y + 40, col if steps[i + 1][2] else LINE2, sw=3)
        s.text(sx, y + 80, st, 15, 700, INK)
        s.text(sx, y + 99, sub, 12.5, 400, MUTED, maxw=sw_ - 20)
    # details / accounts / appointments
    y += 130
    cw = (X1 - X0 - 40) / 3
    blocks = [
        ("Details", [("Phone", "0772 55··· ··"), ("Goal", "School fees in 2030"), ("Advisor", "Eva Nalubega"),
                     ("Region", "Central"), ("District", "Wakiso"), ("Sub-county", "Kira"),
                     ("Village", "Kirinya"), ("GPS", "0.3398, 32.6421 · ±6 m ↗")]),
        ("Accounts and applications", [("Alpha Income Fund", "APP-77310 · lead"), ("First deposit", "UGX 100,000"),
                                      ("Monthly plan", "UGX 300,000"), ("Account number", "Not yet"),
                                      ("Alpha Dollar Fund", "Talked about")]),
        ("Appointments", [("Thu 20 Dec, 10:00 am", "Bring the account number"), ("12 Dec, 10:42 am", "Lead · met"),
                          ("5 Dec, 4:00 pm", "Calculator shared"), ("2 Dec, 11:15 am", "First meeting")]),
    ]
    for i, (title, rows) in enumerate(blocks):
        bx = X0 + i * (cw + 20)
        bh = 360
        s.rect(bx, y, cw, bh, fill=CARD, rx=12, stroke=LINE, name=title)
        s.text(bx + 24, y + 36, title, 16, 700, INK)
        for j, (k, v) in enumerate(rows):
            ry = y + 64 + j * 36
            s.text(bx + 24, ry + 18, k, 13, 400, MUTED, maxw=cw * 0.45)
            s.text(bx + cw - 24, ry + 18, v, 13, 600, BRAND if "↗" in v else INK, anchor="end", maxw=cw * 0.5)
    # history (the audit trail of this client)
    y += 380
    s.rect(X0, y, X1 - X0, H - 24 - y, fill=CARD, rx=12, stroke=LINE, name="history")
    s.text(X0 + 24, y + 34, "History", 16, 700, INK)
    s.text(X1 - 24, y + 34, "Full audit trail →", 13, 600, BRAND, anchor="end")
    s.link(X1 - 200, y + 14, 180, 30, "i29")
    ev = [("12 Dec, 10:58 am", "Eva Nalubega", "Made a lead: Alpha Income Fund, application APP-77310, UGX 100,000 paid"),
          ("12 Dec, 10:42 am", "Eva Nalubega", "Checked in at the client · 8 m from her saved point"),
          ("5 Dec, 4:20 pm", "Eva Nalubega", "Shared the calculator: UGX 2,000,000 + 300,000 a month for 5 years"),
          ("2 Dec, 11:15 am", "Eva Nalubega", "Added the prospect · GPS 0.3398, 32.6421 · Kirinya, Bweyogerere")]
    for j, (t, who, what) in enumerate(ev):
        ry = y + 58 + j * 30
        s.circle(X0 + 30, ry + 12, 4, fill=BRAND)
        s.text(X0 + 46, ry + 17, t, 13, 600, INK)
        s.text(X0 + 210, ry + 17, who, 13, 600, INK2)
        s.text(X0 + 360, ry + 17, what, 13, 400, INK2, maxw=X1 - X0 - 400)
    return s


def i23_accounts():
    s = _shell("I23 Investments: accounts", "Accounts", ["Investments", "Accounts"])
    page_head(s, "Accounts", "Applications made on Alpha's system and the accounts Alpha opened · a client can hold "
                             "many")
    button(s, X1, Y0 + 12, "Export", "outline", icon="download", anchor="end")
    y = Y0 + 70
    s.rect(X0, y, X1 - X0, H - 24 - y, fill=CARD, rx=12, stroke=LINE, name="table card")
    rows = [("Account AIF-20431", "", "opened 18 Dec", "Paul Kintu", "Alpha Income Fund", "Eva Nalubega", "UGX 2,000,000", "Investor"),
            ("Application APP-77310", "", "12 Dec", "Sarah Nambi", "Alpha Income Fund", "Eva Nalubega", "UGX 100,000", "Lead"),
            ("Account ADF-00977", "", "opened 16 Dec", "Grace Atuhaire", "Alpha Dollar Fund", "Victory Ainembabazi", "USD 1,000", "Investor"),
            ("Application APP-77298", "", "10 Dec", "Halima Nakato", "Alpha Income Fund", "Victory Ainembabazi", "UGX 150,000", "Lead"),
            ("Account ADF-00912", "", "opened 9 Dec", "Paul Kintu", "Alpha Dollar Fund", "Eva Nalubega", "USD 2,500", "Investor"),
            ("Account SMA-00317", "", "opened 4 Dec", "Kintu Holdings Ltd", "Separately managed", "Betty Akello", "UGX 250,000,000", "Investor")]
    _table(s, X0, y + 12, X1 - X0, [("ACCOUNT OR APPLICATION", 260, "start"), ("CLIENT", 200, "start"),
                                    ("PRODUCT", 210, "start"), ("ADVISOR", 200, "start"),
                                    ("FIRST DEPOSIT", 170, "end"), ("STAGE", 150, "end")], rows, row_h=80,
           chip_cols=(5,), link="i22")
    return s


# ------------------------------------------------------------------ web: advisors and administration
def i25_advisors():
    s = _shell("I25 Investments: advisors", "Advisors", ["Investments", "Advisors"])
    page_head(s, "Financial Advisors", "December · prospects, leads, investors, money placed, meetings, last seen")
    button(s, X1, Y0 + 12, "Add advisor", "primary", icon="plus", anchor="end")
    y = Y0 + 70
    s.rect(X0, y, X1 - X0, H - 24 - y, fill=CARD, rx=12, stroke=LINE, name="table card")
    rows = [(n, i, a, p, l, inv, pl, me, ls) for n, i, a, p, l, inv, pl, me, ls in ADVISORS]
    _table(s, X0, y + 12, X1 - X0, [("ADVISOR", 260, "start"), ("PROSPECTS", 110, "end"), ("LEADS", 90, "end"),
                                    ("INVESTORS", 110, "end"), ("PLACED (UGX)", 140, "end"),
                                    ("MEETINGS", 110, "end"), ("LAST SEEN", 220, "start")], rows, row_h=96,
           link="i20")
    return s


def i26_locations():
    s = _shell("I26 Investments: locations", "Locations", ["Investments", "Admin", "Locations"])
    page_head(s, "Locations", "Region › District › County › Sub-county › Parish › Village · optional on a client, "
                              "used for reports and the map")
    button(s, X1, Y0 + 12, "Add place", "primary", icon="plus", anchor="end")
    y = Y0 + 70
    lw = 520
    s.rect(X0, y, lw, H - 24 - y, fill=CARD, rx=12, stroke=LINE, name="tree")
    s.text(X0 + 24, y + 34, "Places", 16, 700, INK)
    tree = [(0, "Central", "1,402"), (1, "Wakiso", "688"), (2, "Kyadondo", "512"), (3, "Kira", "301"),
            (4, "Bweyogerere", "112"), (5, "Kirinya", "41"), (5, "Butto", "38"), (5, "Kasokoso", "33"),
            (4, "Kyaliwajjala", "96"), (3, "Nansana", "211"), (1, "Kampala", "541"), (1, "Mukono", "173"),
            (0, "Eastern", "322"), (0, "Western", "184"), (0, "Northern", "106")]
    levels = ["Region", "District", "County", "Sub-county", "Parish", "Village"]
    for j, (lv, nm, n) in enumerate(tree):
        ry = y + 56 + j * 42
        on = nm == "Kirinya"
        if on:
            s.rect(X0 + 12, ry, lw - 24, 38, fill=tint(BRAND, 0.08), rx=8)
        s.icon("chevright" if lv < 5 else "pin", X0 + 24 + lv * 22, ry + 9, 18, MUTED, 2)
        s.text(X0 + 48 + lv * 22, ry + 24, nm, 14, 700 if on else 400, INK)
        s.text(X0 + 48 + lv * 22 + tw(nm, 14, 700 if on else 400) + 10, ry + 24, levels[lv], 11.5, 400, FAINT)
        s.text(X0 + lw - 24, ry + 24, n, 13, 600, INK2, anchor="end")
    rx_ = X0 + lw + 20
    s.rect(rx_, y, X1 - rx_, H - 24 - y, fill=CARD, rx=12, stroke=LINE, name="place")
    s.text(rx_ + 24, y + 36, "Kirinya", 22, 700, INK)
    s.text(rx_ + 24, y + 62, "Village · Bweyogerere › Kira › Kyadondo › Wakiso › Central", 13, 400, MUTED)
    kx = rx_ + 24
    for lab, v, col in [("Prospects", "27", VIOLET), ("Leads", "9", TEAL), ("Investors", "5", GREEN),
                        ("Money placed", "UGX 21.6M", GREEN_D)]:
        s.rect(kx, y + 84, 220, 86, fill=tint(col, 0.08), rx=12)
        s.text(kx + 18, y + 118, v, 24, 800, col)
        s.text(kx + 18, y + 148, lab, 13, 600, INK2)
        kx += 236
    m = StreetMap(s, rx_ + 24, y + 196, X1 - rx_ - 48, H - 24 - y - 220, seed=21)
    for q, st in [((0.3, 0.4), "Prospect"), ((0.4, 0.5), "Lead"), ((0.55, 0.35), "Investor"), ((0.6, 0.6), "Prospect"),
                  ((0.7, 0.45), "Prospect"), ((0.45, 0.7), "Lead"), ((0.25, 0.6), "Investor")]:
        map_pin(s, *m.P(*q), STAGE_COL[st], None, 0.8)
    return s


def i27_users():
    s = _shell("I27 Investments: users", "Users", ["Investments", "Admin", "Users"])
    page_head(s, "Users", "Who can sign in, their role and their place · deactivate, never delete")
    button(s, X1, Y0 + 12, "Invite user", "primary", icon="plus", anchor="end")
    y = Y0 + 70
    s.rect(X0, y, X1 - X0, H - 24 - y, fill=CARD, rx=12, stroke=LINE, name="table card")
    rows = [("Robert Kato", "RK", "robert.kato@…", "Head of Sales", "All regions", "Today 8:02 am", "On", "Active"),
            ("Eva Nalubega", "EN", "eva.nalubega@…", "Financial Advisor", "Central › Wakiso › Kira", "Today 7:41 am", "On", "Active"),
            ("Betty Akello", "BA", "betty.akello@…", "Financial Advisor", "Central › Kampala › Nakawa", "Today 7:55 am", "On", "Active"),
            ("Moses Ssali", "MS", "moses.ssali@…", "Team Leader", "Central › Wakiso", "Yesterday", "On", "Active"),
            ("Agnes Nabwire", "AN", "agnes.nabwire@…", "Operations", "All regions", "Today 9:10 am", "On", "Active"),
            ("Peter Lubega", "PL", "peter.lubega@…", "System Admin", "All regions", "Mon", "On", "Active"),
            ("Ritah Namata", "RN", "ritah.namata@…", "Financial Advisor", "Central › Mukono", "Not yet", "Off", "Invited")]
    _table(s, X0, y + 12, X1 - X0, [("USER", 260, "start"), ("ROLE", 180, "start"), ("PLACE", 260, "start"),
                                    ("LAST SIGN-IN", 170, "start"), ("2-STEP", 90, "start"), ("STATUS", 130, "end")],
           rows, row_h=80, chip_cols=(5,), link="i28")
    return s


def i28_roles():
    s = _shell("I28 Investments: roles and permissions", "Roles & permissions",
               ["Investments", "Admin", "Roles & permissions"])
    page_head(s, "Roles and permissions", "What each role may see and do · the server checks every action")
    y = Y0 + 70
    s.rect(X0, y, X1 - X0, H - 24 - y, fill=CARD, rx=12, stroke=LINE, name="matrix")
    roles = ["Financial Advisor", "Team Leader", "Head of Sales", "Operations", "System Admin"]
    perms = [("Add prospects, set appointments", [1, 1, 0, 0, 1]),
             ("Make leads (application number)", [1, 1, 0, 0, 1]),
             ("Record account numbers", [1, 1, 0, 1, 1]),
             ("See their own clients only", [1, 0, 0, 0, 0]),
             ("See their team's clients", [0, 1, 0, 0, 1]),
             ("See every region", [0, 0, 1, 1, 1]),
             ("Field map and dashboards", [0, 1, 1, 1, 1]),
             ("Export reports", [0, 1, 1, 1, 1]),
             ("Manage users and roles", [0, 0, 0, 0, 1]),
             ("Manage locations", [0, 0, 1, 0, 1]),
             ("Read the audit trail", [0, 0, 1, 1, 1])]
    cx0 = X0 + 460
    cw = (X1 - 24 - cx0) / len(roles)
    s.rect(X0 + 1, y + 12, X1 - X0 - 2, 52, fill="#F7F8FB")
    s.text(X0 + 24, y + 44, "PERMISSION", 11, 600, MUTED, spacing=0.6)
    for i, r in enumerate(roles):
        s.text(cx0 + i * cw + cw / 2, y + 44, r, 13, 700, INK, anchor="middle")
    for j, (p, on) in enumerate(perms):
        ry = y + 64 + j * 62
        if j:
            s.line(X0 + 24, ry, X1 - 24, ry, LINE)
        s.text(X0 + 24, ry + 37, p, 14, 400, INK)
        for i, v in enumerate(on):
            cx = cx0 + i * cw + cw / 2
            if v:
                s.rect(cx - 15, ry + 16, 30, 30, fill=tint(GREEN, 0.15), rx=8)
                s.icon("check", cx - 10, ry + 21, 20, GREEN_D, 2.6)
            else:
                s.circle(cx, ry + 31, 4, fill=LINE2)
    return s


def i29_audit():
    s = _shell("I29 Investments: audit trail", "Audit trail", ["Investments", "Admin", "Audit trail"])
    page_head(s, "Audit trail", "Every change, who made it, when, and from which device · kept, never edited")
    button(s, X1, Y0 + 12, "Export", "outline", icon="download", anchor="end")
    y = Y0 + 70
    s.rect(X0, y, X1 - X0, H - 24 - y, fill=CARD, rx=12, stroke=LINE, name="table card")
    rows = [("18 Dec, 10:58 am", "", "Eva Nalubega · Android", "Recorded account number", "Paul Kintu", "AIF-20431 · was empty"),
            ("18 Dec, 10:21 am", "", "Robert Kato · Chrome", "Changed role", "Ritah Namata", "Financial Advisor · invited"),
            ("12 Dec, 10:58 am", "", "Eva Nalubega · Android", "Made a lead", "Sarah Nambi", "APP-77310 · UGX 100,000"),
            ("12 Dec, 10:42 am", "", "Eva Nalubega · Android", "Checked in", "Sarah Nambi", "8 m from the saved point"),
            ("11 Dec, 3:05 pm", "", "Betty Akello · Android", "Edited prospect", "John Ssemakula", "Phone 0772… → 0701…"),
            ("10 Dec, 9:14 am", "", "Peter Lubega · Chrome", "Added place", "Kirinya", "Village under Bweyogerere"),
            ("9 Dec, 5:40 pm", "", "Robert Kato · Chrome", "Signed in", "From a new device", "Email sent to him")]
    _table(s, X0, y + 12, X1 - X0, [("WHEN · WHO · DEVICE", 300, "start"), ("ACTION", 260, "start"),
                                    ("RECORD", 260, "start"), ("CHANGE", 380, "start")],
           rows, row_h=80, link="i22")
    return s


# ------------------------------------------------------------------ phone
def _phone(title):
    return phone(title)


def i02_home():
    s = _phone("I2 Investments: home (financial advisor)")
    s.text(PAD, 66, "Good morning", 13, 400, MUTED)
    s.text(PAD, 90, "Eva Nalubega", 20, 800, INK)
    avatar(s, MW - PAD - 20, 76, 20, "EN", TEAL)
    s.circle(MW - PAD - 62, 76, 18, fill=CARD, stroke=LINE)
    s.icon("bell", MW - PAD - 72, 66, 20, INK2, 2)
    s.circle(MW - PAD - 52, 64, 4, fill=RED)
    # performance card
    _hero_defs(s, "fsCard")
    y = 112
    s.rect(PAD, y, MW - 2 * PAD, 176, fill="url(#fsCard)", rx=22, name="month card")
    s.text(PAD + 18, y + 30, "DECEMBER SO FAR", 11, 700, "#9DB8DA", spacing=0.8)
    s.text(PAD + 18, y + 72, "6", 40, 800, "#FFFFFF")
    s.text(PAD + 48, y + 72, "/ 10 investors", 15, 600, "#BFD2EA")
    s.text(PAD + 18, y + 96, "UGX 18.4M placed · #3 of 24 advisors", 12.5, 400, "#DCE7F5")
    ring(s, MW - PAD - 54, y + 62, 34, 9, 0.6, YELLOW, bg="#2E5C9C")
    s.text(MW - PAD - 54, y + 68, "60%", 14, 800, "#FFFFFF", anchor="middle")
    for i, (lab, v) in enumerate([("Prospects", "31"), ("Leads", "9"), ("Meetings", "21")]):
        bx = PAD + 18 + i * ((MW - 2 * PAD - 36) / 3)
        s.text(bx, y + 140, v, 19, 800, "#FFFFFF")
        s.text(bx, y + 160, lab, 11.5, 400, "#BFD2EA")
    s.link(PAD, y, MW - 2 * PAD, 176, "i07")
    # quick actions
    y = 308
    qa = [("Add prospect", "userplus", "i09", BRAND), ("Calendar", "calendar", "i11", TEAL),
          ("Calculator", "calculator", "i08", AMBER), ("Clients", "users", "i05", VIOLET)]
    qw = (MW - 2 * PAD - 30) / 4
    for i, (lab, ic, tgt, col) in enumerate(qa):
        qx = PAD + i * (qw + 10)
        s.rect(qx, y, qw, 74, fill=CARD, rx=16, stroke=LINE)
        s.rect(qx + qw / 2 - 18, y + 10, 36, 36, fill=tint(col, 0.12), rx=11)
        s.icon(ic, qx + qw / 2 - 10, y + 18, 20, col, 2)
        s.text(qx + qw / 2, y + 63, lab, 10.5, 600, INK2, anchor="middle")
        s.link(qx, y, qw, 74, tgt)
    # today
    y = 404
    s.text(PAD, y, "Today", 15, 700, INK)
    s.text(MW - PAD, y, "3 appointments", 12, 600, BRAND, anchor="end")
    s.link(MW - PAD - 120, y - 16, 120, 24, "i11")
    y += 12
    items = [("10:00", "Sarah Nambi", "Bring her account number", "Lead", "i03"),
             ("2:30", "Paul Kintu", "Top-up · Alpha Dollar Fund", "Investor", "i03"),
             ("4:00", "John Ssemakula", "Open his account with him", "Prospect", "i14")]
    for i, (t, nm, what, st, tgt) in enumerate(items):
        ry = y + i * 70
        s.rect(PAD, ry, MW - 2 * PAD, 62, fill=CARD, rx=16, stroke=LINE)
        s.rect(PAD + 10, ry + 10, 48, 42, fill=tint(STAGE_COL[st], 0.12), rx=12)
        s.text(PAD + 34, ry + 30, t, 13, 800, STAGE_COL[st], anchor="middle")
        s.text(PAD + 34, ry + 45, "pm" if t in ("2:30", "4:00") else "am", 10, 600, STAGE_COL[st], anchor="middle")
        s.text(PAD + 70, ry + 27, nm, 13.5, 700, INK, maxw=150)
        s.text(PAD + 70, ry + 45, what, 11, 400, MUTED, maxw=170)
        _stage_chip(s, MW - PAD - 10, ry + 19, st, anchor_end=True, h=22, size=11)
        s.link(PAD, ry, MW - 2 * PAD, 62, tgt)
    bottom_nav(s, "Home", role="advisor")
    return s


def i05_clients():
    s = _phone("I5 Investments: clients")
    app_bar(s, "Clients", sub="48 people · yours", right="search")
    x = PAD
    for i, (lab, n) in enumerate([("All", "48"), ("Prospects", "31"), ("Leads", "9"), ("Investors", "8")]):
        w = tw(f"{lab} {n}", 12, 600) + 22
        on = i == 0
        s.rect(x, 92, w, 30, fill=BRAND if on else CARD, rx=15, stroke=None if on else LINE)
        s.text(x + w / 2, 112, f"{lab} {n}", 12, 600, "#FFFFFF" if on else INK2, anchor="middle")
        x += w + 8
    y = 138
    rows = [("Sarah Nambi", "Lead · APP-77310 · Thu 10:00 am", "Lead", "i03"),
            ("John Ssemakula", "Prospect · today 4:00 pm", "Prospect", "i14"),
            ("Paul Kintu", "Investor · 2 accounts", "Investor", "i03"),
            ("Ivan Mutebi", "Prospect · met at a wedding", "Prospect", "i14"),
            ("Diana Akello", "Prospect · Fri 5:00 pm", "Prospect", "i14"),
            ("Grace Atuhaire", "Investor · Alpha Dollar Fund", "Investor", "i03"),
            ("Halima Nakato", "Lead · APP-77298", "Lead", "i03")]
    for nm, sub, st, tgt in rows:
        s.rect(PAD, y, MW - 2 * PAD, 62, fill=CARD, rx=16, stroke=LINE)
        avatar(s, PAD + 28, y + 31, 17, "".join(w[0] for w in nm.split()[:2]), STAGE_COL[st])
        s.text(PAD + 54, y + 27, nm, 13.5, 700, INK, maxw=160)
        s.text(PAD + 54, y + 45, sub, 11, 400, MUTED, maxw=190)
        _stage_chip(s, MW - PAD - 10, y + 19, st, anchor_end=True, h=22, size=11)
        s.link(PAD, y, MW - 2 * PAD, 62, tgt)
        y += 68
    # floating button: add a prospect
    s.rect(MW - PAD - 150, MH - 148, 150, 48, fill=BRAND, rx=24)
    s.icon("userplus", MW - PAD - 136, MH - 136, 22, "#FFFFFF", 2)
    s.text(MW - PAD - 106, MH - 118, "Add prospect", 13.5, 700, "#FFFFFF")
    s.link(MW - PAD - 150, MH - 148, 150, 48, "i09")
    bottom_nav(s, "Clients", role="advisor")
    return s


def _record(key, name, ini, stage, phone_, place, steps, details, next_appt, accounts, primary):
    s = _phone(f"{key} Investments: {name}")
    app_bar(s, name, back="i05", sub=f"{stage} · {place}", right="more", history=True)
    with s.g("head"):
        avatar(s, PAD + 26, 112, 26, ini, STAGE_COL[stage])
        s.text(PAD + 64, 108, name, 16, 700, INK)
        s.text(PAD + 64, 128, phone_, 12, 400, MUTED)
        s.rect(MW - PAD - 84, 92, 84, 38, fill=tint(GREEN, 0.12), rx=12)
        s.icon("call", MW - PAD - 74, 101, 18, GREEN_D, 2)
        s.text(MW - PAD - 50, 116, "Call", 12.5, 700, GREEN_D)
    # the stages
    y = 150
    s.rect(PAD, y, MW - 2 * PAD, 84, fill=CARD, rx=16, stroke=LINE, name="stages")
    sw_ = (MW - 2 * PAD - 24) / 3
    for i, (st, sub, done) in enumerate(steps):
        cx = PAD + 12 + i * sw_ + sw_ / 2
        col = STAGE_COL[st]
        if i < 2:
            s.line(cx + 14, y + 28, cx + sw_ - 14, y + 28, col if steps[i + 1][2] else LINE2, sw=3)
        s.circle(cx, y + 28, 12, fill=col if done else CARD, stroke=col, sw=2.2)
        if done:
            s.icon("check", cx - 7, y + 21, 14, "#FFFFFF", 2.6)
        s.text(cx, y + 58, st, 12, 700, INK if done else MUTED, anchor="middle")
        s.text(cx, y + 74, sub, 10, 400, MUTED, anchor="middle", maxw=sw_ - 6)
    # next appointment
    y = 248
    s.rect(PAD, y, MW - 2 * PAD, 54, fill=tint(AMBER, 0.1), rx=14)
    s.icon("calendar", PAD + 14, y + 16, 22, AMBER, 2)
    s.text(PAD + 46, y + 23, "Next: " + next_appt[0], 13, 700, INK, maxw=MW - 2 * PAD - 120)
    s.text(PAD + 46, y + 41, next_appt[1], 11.5, 400, INK2, maxw=MW - 2 * PAD - 120)
    s.text(MW - PAD - 14, y + 32, "Change", 12, 600, BRAND, anchor="end")
    s.link(PAD, y, MW - 2 * PAD, 54, "i12")
    # details
    y = 316
    s.rect(PAD, y, MW - 2 * PAD, len(details) * 34 + 8, fill=CARD, rx=16, stroke=LINE)
    for i, (k, v) in enumerate(details):
        ry = y + 4 + i * 34
        if i:
            s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
        s.text(PAD + 14, ry + 22, k, 12, 400, MUTED)
        s.text(MW - PAD - 14, ry + 22, v, 12.5, 600, BRAND if "↗" in v else INK, anchor="end", maxw=210)
    y += len(details) * 34 + 8 + 30
    s.text(PAD, y, "Accounts at Alpha", 14, 700, INK)
    y += 12
    for t, sub, st in accounts:
        s.rect(PAD, y, MW - 2 * PAD, 52, fill=CARD, rx=14, stroke=LINE)
        s.icon("wallet", PAD + 14, y + 15, 20, BRAND, 2)
        s.text(PAD + 44, y + 22, t, 13, 700, INK, maxw=170)
        s.text(PAD + 44, y + 40, sub, 11, 400, MUTED, maxw=190)
        _status(s, MW - PAD - 10, y + 14, st, anchor_end=True)
        y += 58
    footer(s, primary[0], primary[1], icon=primary[2], secondary="Appointment", sec_target="i12")
    return s


def i03_record():
    return _record("I3", "Sarah Nambi", "SN", "Lead", "0772 55··· ·· · added 2 Dec", "Kirinya",
                   [("Prospect", "2 Dec", True), ("Lead", "APP-77310", True), ("Investor", "waiting", False)],
                   [("Goal", "School fees in 2030"), ("Place", "Kirinya · Bweyogerere"),
                    ("GPS", "0.3398, 32.6421 ↗"), ("Calculator", "UGX 28.4M in 5 years")],
                   ("Thu 20 Dec, 10:00 am", "Bring her Alpha account number"),
                   [("Alpha Income Fund", "APP-77310 · UGX 100,000 paid", "Application")],
                   ("Record account number", "i10", "wallet"))


def i14_prospect():
    return _record("I14", "John Ssemakula", "JS", "Prospect", "0701 23··· ·· · added 11 Dec", "Ntinda II",
                   [("Prospect", "11 Dec", True), ("Lead", "not yet", False), ("Investor", "not yet", False)],
                   [("Interested in", "Alpha Income Fund"), ("Place", "Ntinda II · Nakawa"),
                    ("GPS", "0.3542, 32.6143 ↗"), ("Met", "At his shop")],
                   ("Today, 4:00 pm", "Open his account on Alpha with him"),
                   [("No account yet", "Make him a lead after the first deposit", "Planned")],
                   ("Make lead", "i04", "usercheck"))


def i09_add_prospect():
    s = _phone("I9 Investments: add prospect")
    app_bar(s, "Add prospect", back="i05", sub="Saved on the phone, sent when online")
    y = 92
    y += m_field(s, y, "Full name", "John Ssemakula", icon="user") + 8
    y += m_field(s, y, "Phone", "0701 234 567", icon="phone") + 12
    s.rect(PAD, y, MW - 2 * PAD, 62, fill=tint(GREEN, 0.1), rx=14, name="gps")
    s.icon("crosshair", PAD + 14, y + 20, 22, GREEN_D, 2)
    s.text(PAD + 46, y + 26, "Location captured · ±6 m", 13, 700, GREEN_D)
    s.text(PAD + 46, y + 45, "0.3542, 32.6143 · Ntinda II", 11.5, 400, INK2)
    s.text(MW - PAD - 14, y + 35, "Again", 12, 600, BRAND, anchor="end")
    y += 94
    s.text(PAD, y, "Where (optional, for reports and the map)", 12.5, 700, INK)
    y += 12
    for i, (lab, val) in enumerate([("Region", "Central"), ("District", "Kampala"), ("Sub-county", "Nakawa"),
                                    ("Village", "Ntinda II")]):
        bx = PAD + (i % 2) * ((MW - 2 * PAD) / 2 + 4)
        by_ = y + (i // 2) * 52
        bw = (MW - 2 * PAD) / 2 - 4
        s.rect(bx, by_, bw, 46, fill=CARD, rx=12, stroke=LINE)
        s.text(bx + 12, by_ + 18, lab, 10.5, 600, MUTED)
        s.text(bx + 12, by_ + 36, val, 13, 600, INK, maxw=bw - 36)
        s.icon("chevdown", bx + bw - 26, by_ + 14, 16, MUTED, 2)
    y += 132
    s.text(PAD, y, "Next meeting", 12.5, 700, INK)
    y += 12
    s.rect(PAD, y, MW - 2 * PAD, 50, fill=CARD, rx=12, stroke=LINE)
    s.icon("calendar", PAD + 14, y + 15, 20, BRAND, 2)
    s.text(PAD + 44, y + 31, "Today, 4:00 pm · at his shop", 13, 600, INK, maxw=200)
    toggle(s, MW - PAD - 54, y + 13, True)
    y += 58
    s.text(PAD, y + 8, "Adds it to your calendar with a reminder", 11.5, 400, MUTED)
    footer(s, "Save prospect", "i14", icon="check", secondary="Cancel", sec_target="i05")
    return s


def i04_make_lead():
    s = _phone("I4 Investments: make lead")
    app_bar(s, "Make lead", back="i14", sub="John Ssemakula")
    y = 90
    s.rect(PAD, y, MW - 2 * PAD, 58, fill=tint(BLUE, 0.1), rx=14)
    s.icon("info", PAD + 14, y + 18, 20, BLUE, 2)
    s.text(PAD + 44, y + 25, "Open his account on Alpha's site with him,", 12, 600, INK, maxw=MW - 2 * PAD - 56)
    s.text(PAD + 44, y + 43, "take the first deposit, then record it here.", 12, 400, INK2, maxw=MW - 2 * PAD - 56)
    y += 90
    s.text(PAD, y, "Product", 13, 700, INK)
    y += 12
    for i, (nm, note) in enumerate(PRODUCTS[:3]):
        on = i == 0
        s.rect(PAD, y, MW - 2 * PAD, 50, fill=CARD, rx=12, stroke=BRAND if on else LINE)
        radio(s, PAD + 20, y + 25, on=on)
        s.text(PAD + 40, y + 22, nm, 13, 700 if on else 600, INK)
        s.text(PAD + 40, y + 39, note, 10.5, 400, MUTED, maxw=MW - 2 * PAD - 54)
        y += 56
    y += 8
    y += m_field(s, y, "First deposit paid", "UGX 100,000 · mobile money", icon="wallet") + 10
    y += m_field(s, y, "Alpha application number", "APP-77352", icon="file") + 8
    s.text(PAD, y + 8, "The number Alpha's site shows after the application", 11.5, 400, MUTED,
           maxw=MW - 2 * PAD)
    footer(s, "Save as lead", "i05", icon="check", secondary="Cancel", sec_target="i14")
    return s


def i10_account_number():
    s = _phone("I10 Investments: record account number")
    app_bar(s, "Account opened", back="i03", sub="Sarah Nambi · becomes an investor")
    y = 92
    s.rect(PAD, y, MW - 2 * PAD, 74, fill=CARD, rx=16, stroke=LINE)
    s.icon("file", PAD + 14, y + 16, 20, BLUE, 2)
    s.text(PAD + 44, y + 26, "Alpha Income Fund", 13.5, 700, INK)
    s.text(PAD + 44, y + 46, "Application APP-77310 · 12 Dec", 11.5, 400, MUTED)
    s.text(PAD + 44, y + 63, "First deposit UGX 100,000", 11.5, 400, MUTED)
    y += 90
    y += m_field(s, y, "Account number", "AIF-20418", icon="wallet") + 10
    y += m_field(s, y, "Opened on", "18 Dec 2026", icon="calendar", dropdown=True) + 10
    y += m_field(s, y, "Monthly plan (optional)", "UGX 300,000", icon="coins", required=False) + 10
    y += m_field(s, y, "Note (optional)", "Statement by email", icon="edit", required=False) + 14
    s.rect(PAD, y, MW - 2 * PAD, 48, fill=tint(GREEN, 0.1), rx=12)
    s.icon("usercheck", PAD + 14, y + 13, 20, GREEN_D, 2)
    s.text(PAD + 44, y + 30, "Sarah becomes an investor", 13, 700, GREEN_D)
    footer(s, "Save", "i03", icon="check", secondary="Cancel", sec_target="i03")
    return s


def i11_calendar():
    s = _phone("I11 Investments: calendar")
    app_bar(s, "Calendar", sub="December 2026 · synced with your phone")
    days = [("Mon", "17"), ("Tue", "18"), ("Wed", "19"), ("Thu", "20"), ("Fri", "21"), ("Sat", "22"), ("Sun", "23")]
    dw = (MW - 2 * PAD) / 7
    for i, (d, n) in enumerate(days):
        cx = PAD + i * dw + dw / 2
        on = i == 1
        if on:
            s.rect(cx - 20, 88, 40, 58, fill=BRAND, rx=14)
        s.text(cx, 108, d, 11, 600, "#FFFFFF" if on else MUTED, anchor="middle")
        s.text(cx, 132, n, 16, 800, "#FFFFFF" if on else INK, anchor="middle")
        if i in (1, 3, 4, 6):
            s.circle(cx, 140 if not on else 152, 2.5, fill=YELLOW if on else BRAND)
    y = 172
    s.text(PAD, y, "Tuesday 18 December", 15, 700, INK)
    y += 12
    ag = [("10:00 am", "Sarah Nambi", "Bring her account number · Kirinya", "Lead", "i03"),
          ("2:30 pm", "Paul Kintu", "Top-up · Alpha Dollar Fund · his office", "Investor", "i03"),
          ("4:00 pm", "John Ssemakula", "Open his account with him · his shop", "Prospect", "i14")]
    for t, nm, what, st, tgt in ag:
        s.text(PAD, y + 22, t, 12, 700, INK2)
        s.rect(PAD + 76, y, MW - 2 * PAD - 76, 64, fill=CARD, rx=14, stroke=LINE)
        s.rect(PAD + 76, y, 5, 64, fill=STAGE_COL[st], rx=2)
        s.text(PAD + 92, y + 26, nm, 13.5, 700, INK, maxw=150)
        s.text(PAD + 92, y + 46, what, 11, 400, MUTED, maxw=MW - 2 * PAD - 110)
        s.link(PAD + 76, y, MW - 2 * PAD - 76, 64, tgt)
        y += 76
    y += 4
    s.text(PAD, y + 10, "Thursday 20 December", 13, 700, MUTED)
    s.rect(PAD, y + 22, MW - 2 * PAD, 52, fill=CARD, rx=14, stroke=LINE)
    s.text(PAD + 16, y + 52, "3 appointments · Kira and Najjera", 12.5, 600, INK2)
    s.rect(MW - PAD - 170, MH - 148, 170, 48, fill=BRAND, rx=24)
    s.icon("plus", MW - PAD - 156, MH - 136, 22, "#FFFFFF", 2)
    s.text(MW - PAD - 126, MH - 118, "New appointment", 13.5, 700, "#FFFFFF")
    s.link(MW - PAD - 170, MH - 148, 170, 48, "i12")
    bottom_nav(s, "Calendar", role="advisor")
    return s


def i12_appointment():
    s = _phone("I12 Investments: new appointment")
    app_bar(s, "New appointment", back="i11", sub="They said: come back on Thursday")
    y = 92
    y += m_field(s, y, "Client", "Sarah Nambi · lead", icon="user", dropdown=True) + 26
    s.text(PAD, y, "Day", 12.5, 700, INK)
    y += 12
    for i, (d, n) in enumerate([("Wed", "19"), ("Thu", "20"), ("Fri", "21"), ("Mon", "24")]):
        w = (MW - 2 * PAD - 24) / 4
        x = PAD + i * (w + 8)
        on = i == 1
        s.rect(x, y, w, 54, fill=BRAND if on else CARD, rx=12, stroke=None if on else LINE)
        s.text(x + w / 2, y + 22, d, 11, 600, "#FFFFFF" if on else MUTED, anchor="middle")
        s.text(x + w / 2, y + 44, n, 17, 800, "#FFFFFF" if on else INK, anchor="middle")
    y += 68
    y += m_field(s, y, "Time", "10:00 am", icon="clock", dropdown=True) + 10
    y += m_field(s, y, "Where", "Her shop · Kirinya", icon="pin") + 10
    y += m_field(s, y, "What for", "Bring her account number", icon="edit", required=False) + 14
    for lab, on in [("Add to my phone's calendar", True), ("Remind me an hour before", True)]:
        s.text(PAD, y + 22, lab, 13, 400, INK)
        toggle(s, MW - PAD - 44, y + 6, on)
        y += 40
    footer(s, "Save appointment", "i11", icon="check", secondary="Cancel", sec_target="i11")
    return s


def i07_me():
    s = _phone("I7 Investments: me (financial advisor)")
    avatar(s, MW / 2, 96, 34, "EN", TEAL)
    s.text(MW / 2, 152, "Eva Nalubega", 18, 700, INK, anchor="middle")
    s.text(MW / 2, 172, f"{ROLE_FIELD} · Kira team", 12.5, 400, MUTED, anchor="middle")
    y = 210
    s.text(PAD, y, "December so far", 15, 700, INK)
    y += 12
    w = (MW - 2 * PAD - 16) / 3
    for i, (lab, val, col) in enumerate([("Prospects", "31", VIOLET), ("Leads", "9", TEAL), ("Investors", "6", GREEN),
                                         ("Meetings", "21", AMBER), ("Placed", "18.4M", GREEN_D),
                                         ("Rank", "#3 / 24", BRAND)]):
        x = PAD + (i % 3) * (w + 8)
        yy = y + (i // 3) * 74
        s.rect(x, yy, w, 66, fill=CARD, rx=16, stroke=LINE)
        s.text(x + 12, yy + 30, val, 18, 800, col, maxw=w - 16)
        s.text(x + 12, yy + 50, lab, 11, 600, MUTED)
    y += 176
    s.text(PAD, y, "Target: 10 investors", 13, 700, INK)
    s.text(MW - PAD, y, "6 of 10", 12, 600, BRAND, anchor="end")
    s.rect(PAD, y + 10, MW - 2 * PAD, 10, fill=LINE2, rx=5)
    s.rect(PAD, y + 10, (MW - 2 * PAD) * 0.6, 10, fill=BRAND, rx=5)
    y += 44
    for lab, ic, tgt in [("My accounts and applications", "wallet", "i05"), ("Calculator", "calculator", "i08")]:
        s.rect(PAD, y, MW - 2 * PAD, 48, fill=CARD, rx=14, stroke=LINE)
        s.icon(ic, PAD + 14, y + 13, 22, BRAND, 2)
        s.text(PAD + 48, y + 30, lab, 13.5, 600, INK)
        s.icon("chevright", MW - PAD - 30, y + 14, 18, MUTED, 2)
        s.link(PAD, y, MW - 2 * PAD, 48, tgt)
        y += 56
    s.rect(PAD, y, MW - 2 * PAD, 48, fill=CARD, rx=14, stroke=LINE)
    s.icon("logout", PAD + 14, y + 13, 22, RED, 2)
    s.text(PAD + 48, y + 30, "Sign out", 13.5, 600, RED)
    s.link(PAD, y, MW - 2 * PAD, 48, "i00b")
    bottom_nav(s, "Me", role="advisor")
    return s


def i08_calculator():
    s = _phone("I8 Investments: calculator")
    app_bar(s, "Calculator", back="i02", sub="Show a client how their money could grow")
    y = 96
    s.rect(PAD, y, MW - 2 * PAD, 42, fill=CARD, rx=12, stroke=BRAND)
    s.text(PAD + 14, y + 26, "Alpha Income Fund", 13.5, 700, INK)
    s.text(MW - PAD - 14, y + 26, "Change", 12, 600, BRAND, anchor="end")
    y += 54
    rows = [("Today", "UGX 2,000,000"), ("Every month", "UGX 300,000"), ("For", "5 years"),
            ("At", "12% a year (illustration)")]
    s.rect(PAD, y, MW - 2 * PAD, 4 * 40 + 8, fill=CARD, rx=14, stroke=LINE)
    for i, (lab, val) in enumerate(rows):
        ry = y + 4 + i * 40
        if i:
            s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
        s.text(PAD + 14, ry + 25, lab, 12.5, 400, MUTED)
        s.text(MW - PAD - 14, ry + 25, val, 13, 700, INK, anchor="end", maxw=220)
    y += 4 * 40 + 8 + 16
    _hero_defs(s, "fsCalc")
    s.rect(PAD, y, MW - 2 * PAD, 214, fill="url(#fsCalc)", rx=20, name="result")
    s.text(PAD + 18, y + 30, "IN 5 YEARS", 11, 700, "#9DB8DA", spacing=0.8)
    s.text(PAD + 18, y + 66, "UGX 28.4M", 30, 800, "#FFFFFF")
    s.text(PAD + 18, y + 88, "UGX 20.0M paid in · UGX 8.4M growth", 12, 600, YELLOW, maxw=MW - 2 * PAD - 36)
    bars = [6.1, 10.7, 15.9, 21.8, 28.4]
    bw = (MW - 2 * PAD - 36 - 4 * 14) / 5
    for i, v in enumerate(bars):
        h = 80 * v / bars[-1]
        bx = PAD + 18 + i * (bw + 14)
        s.rect(bx, y + 188 - h, bw, h, fill=YELLOW if i == 4 else "#FFFFFF", rx=6, op=1 if i == 4 else 0.3)
        s.text(bx + bw / 2, y + 205, f"Yr {i + 1}", 10.5, 600, "#BFD2EA", anchor="middle")
    y += 240
    s.text(PAD, y, "Illustration only: the rate is assumed and real returns vary.", 11, 400, MUTED,
           maxw=MW - 2 * PAD)
    footer(s, "Share with the client", "i03", icon="send", secondary="Save", sec_target="i03")
    return s


def i00_sign_in():
    return web_login(general=False)


def i00b_sign_in():
    return phone_login(general=False)


WEB_SCREENS = [i00_sign_in, i01_overview, i20_field_map, i21_clients, i22_client, i23_accounts, i25_advisors,
               i26_locations, i27_users, i28_roles, i29_audit]
MOBILE_SCREENS = [i00b_sign_in, i02_home, i05_clients, i03_record, i14_prospect, i09_add_prospect, i04_make_lead,
                  i10_account_number, i11_calendar, i12_appointment, i07_me, i08_calculator]
