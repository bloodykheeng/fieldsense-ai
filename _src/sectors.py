"""The industry switch: the same FieldSense AI core shown for other sectors than lending.

Lending is the full worked example (web.py, web2.py, mobile.py: the Letshego flow). Each sector here gets the four
screens that tell its story: the manager's overview (web), the field person's home, one record (an outlet, a household)
and the capture form (an order, a survey). Screen keys start with the sector's letter: d.. Distribution, n.. NGO; the
viewer's Sector selector shows one sector at a time (build.py).

Everything is drawn from one description per sector (SECTORS), so adding a sector is mostly words and numbers.
Sample data only: no real people, companies or figures (docs/decisions.md).
"""
from __future__ import annotations

from charts import funnel
from kit import (AMBER, BLUE, BRAND, BRAND_D, CARD, FAINT, GREEN, GREEN_D, INK, INK2, LINE, MUTED, RED, SVG, TEAL,
                 VIOLET, YELLOW, YELLOW_D, avatar, button, checkbox, chip, progress, radio, tint, tw)
from mobile import MH, MW, PAD, app_bar, bottom_nav, footer, hero_card, home_top, NAV_ITEMS, phone, stat_cards
from web import X0, X1, Y0, kpi, page_head, shell

# ------------------------------------------------------------------ the sectors
SECTORS = {
    "d": dict(
        name="Distribution",
        org="Demo Distributors Ltd",
        manager=("Grace Atim", "Sales Manager", "GA"),
        field_role="Sales rep", field_roles="Sales reps",
        rep=("David Okello", "DO"),
        search="Search outlets, orders, reps…",
        nav=[("SALES", [("Overview", "grid")]),
             ("PLANNING", [("Visit targets", "target"), ("Route plans", "route")]),
             ("FIELD", [("Sales reps", "users"), ("Field map", "map"), ("Outlets", "store")]),
             ("ORDERS", [("Orders", "listcheck"), ("Stock checks", "layers")]),
             ("ADMIN", [("Locations", "layers"), ("Users", "user"), ("Reports & audit", "history")])],
        badges={"Orders": ("23", YELLOW)},
        page=("Sales overview", "All 9 depots · 46 sales reps · Q3 2026 (1 Jul to 30 Sep) · sample data"),
        kpis=[("store", VIOLET, "Outlets visited", "18,940", "of 21,300 planned visits · 89%", 0.89, None, None),
              ("listcheck", TEAL, "Orders taken", "7,412", "39% of visits ended in an order", None, None, None),
              ("coins", GREEN, "Order value", "UGX 2.8B", "average UGX 378,000 an order", None, None, "+14% vs Q2"),
              ("check", GREEN_D, "Delivered", "6,955", "94% of orders delivered in 48 h", None, None, None),
              ("route", AMBER, "Route coverage", "87%", "outlets visited as planned", 0.87, None, None),
              ("users", RED, "Active reps", "44 / 46", "2 silent: no visit in 7+ days", 44 / 46, None, None)],
        funnel_title="Outlet to delivery", funnel_sub="Q3 2026 · all depots · visits that became delivered orders",
        funnel=[("Outlets visited", 18940, VIOLET), ("Ordered", 7412, TEAL), ("Delivered", 6955, GREEN)],
        funnel_of="of visits",
        table_title="Sales reps, best and weakest", table_sub="Q3 2026 · visits, orders and value",
        table_cols=[("SALES REP", 230, "start"), ("VISITS", 110, "end"), ("ORDERS", 110, "end"),
                    ("VALUE (UGX)", 140, "end"), ("STRIKE RATE", 120, "end")],
        table_rows=[("Brenda Akello", "BA", "Ntinda depot", "612", "301", "118.4M", "49%"),
                    ("Moses Kato", "MK", "Nakawa depot", "588", "276", "102.7M", "47%"),
                    ("David Okello", "DO", "Kireka depot", "540", "233", "91.2M", "43%"),
                    ("Esther Nabirye", "EN", "Mukono depot", "301", "71", "22.6M", "24%"),
                    ("Joseph Wasswa", "JW", "Wakiso depot", "188", "29", "8.9M", "15%")],
        side_title="Needs attention", side_sub="Flagged every morning from the visits and orders",
        side_rows=[("Kireka market route", "12 outlets not visited in 14 days", "Overdue"),
                   ("Joseph Wasswa", "No visit for 8 days", "Silent"),
                   ("Soda 500 ml", "Out of stock at 31 outlets", "At risk"),
                   ("Mukono depot", "Strike rate 24%, target 40%", "Behind")],
        hero=("TODAY'S ROUTE", "9", "/14", "outlets · 5 to go", 9 / 14, "Kireka market route", "6 orders",
              [(13, "Mon"), (12, "Tue"), (9, "Wed")], "Visits / day", "target 14 a day"),
        stats=[("Visits", "34", "this week", MUTED, VIOLET), ("Orders", "15", "UGX 5.7M", GREEN_D, TEAL),
               ("Stock", "3", "low-stock flags", MUTED, AMBER)],
        next_title="Next outlet", next_name="Mama Rose Shop", next_sub="Kireka market · 0.4 km · last order 9 days ago",
        actions=[("New order", "plus", "d04"), ("Stock check", "layers", None)],
        list_title="Today's outlets", list_rows=[("Kato Supermarket", "Ordered · UGX 640,000", "Visited"),
                                                 ("Mama Rose Shop", "Next · 0.4 km", "Due today"),
                                                 ("Nsimbi Wholesale", "Planned · 1.1 km", "Planned")],
        nav_role="rep", tabs=[("Home", "home", "d02"), ("Outlets", "store", "d03"), ("Orders", "listcheck", "d04"),
                              ("Me", "user", None)],
        record=dict(title="Mama Rose Shop", sub="Outlet · Kireka market route", ini="MR", color=TEAL,
                    chip=("Visited", GREEN), facts=[("Owner", "Rose Namubiru"), ("Phone", "0772 41··· ··"),
                                                     ("Type", "Retail shop · Kireka market"),
                                                     ("Location", "GPS verified · 6 m at check-in")],
                    sec_title="Last orders", rows=[("Order 18 Sep", "12 items · UGX 412,000", "Completed"),
                                                   ("Order 4 Sep", "9 items · UGX 298,500", "Completed"),
                                                   ("Order 21 Aug", "7 items · UGX 240,000", "Completed")],
                    extra_title="On the shelf today", extra=[("Soda 500 ml", 0.1, RED, "Low: 2 crates"),
                                                            ("Water 1 l", 0.7, GREEN, "7 crates"),
                                                            ("Juice 300 ml", 0.45, AMBER, "4 crates")],
                    primary=("New order", "d04")),
        form=dict(title="New order", sub="Mama Rose Shop · checked in 6 m away", lines=[
            ("Soda 500 ml (crate of 24)", "UGX 21,600", 6), ("Water 1 l (crate of 12)", "UGX 14,400", 4),
            ("Juice 300 ml (crate of 24)", "UGX 19,200", 2), ("Energy drink 250 ml (tray)", "UGX 31,000", 0)],
                  total=("Total", "UGX 225,600"), note="Delivery: tomorrow, Kireka van",
                  primary="Submit order"),
    ),
    "n": dict(
        name="NGO",
        org="Demo Community Programme",
        manager=("Ruth Achieng", "Programme Manager", "RA"),
        field_role="Field officer", field_roles="Field officers",
        rep=("Grace Nakato", "GN"),
        search="Search households, officers…",
        nav=[("PROGRAMME", [("Overview", "grid")]),
             ("PLANNING", [("Visit targets", "target"), ("Visit plans", "route")]),
             ("FIELD", [("Field officers", "users"), ("Field map", "map"), ("Households", "home")]),
             ("DATA", [("Surveys", "listcheck"), ("Donor reports", "file")]),
             ("ADMIN", [("Locations", "layers"), ("Users", "user"), ("Reports & audit", "history")])],
        badges={"Surveys": ("8", YELLOW)},
        page=("Programme overview", "4 districts · 38 field officers · Q3 2026 (1 Jul to 30 Sep) · sample data"),
        kpis=[("home", VIOLET, "Households registered", "6,420", "of 7,000 targeted · 92%", 0.92, None, None),
              ("listcheck", TEAL, "Surveys completed", "5,180", "81% of registered households", None, None, None),
              ("usercheck", GREEN, "Enrolled", "3,960", "in the programme · 62%", None, None, "+9% vs Q2"),
              ("calendar", AMBER, "Follow-ups due", "214", "this week · 37 overdue", None, None, None),
              ("pin", GREEN_D, "Geo-verified visits", "97%", "within 50 m of the household", 0.97, None, None),
              ("users", RED, "Active officers", "36 / 38", "2 silent: no visit in 7+ days", 36 / 38, None, None)],
        funnel_title="Household journey", funnel_sub="Q3 2026 · all districts · registered to followed up",
        funnel=[("Registered", 6420, VIOLET), ("Surveyed", 5180, TEAL), ("Enrolled", 3960, GREEN)],
        funnel_of="of registered",
        table_title="Field officers, best and weakest", table_sub="Q3 2026 · visits, surveys and enrolments",
        table_cols=[("FIELD OFFICER", 230, "start"), ("VISITS", 110, "end"), ("SURVEYS", 110, "end"),
                    ("ENROLLED", 140, "end"), ("VERIFIED", 120, "end")],
        table_rows=[("Grace Nakato", "GN", "Mityana", "402", "361", "288", "99%"),
                    ("Peter Ochieng", "PO", "Mubende", "388", "340", "251", "98%"),
                    ("Sarah Auma", "SA", "Kassanda", "351", "297", "214", "97%"),
                    ("Isaac Mugisha", "IM", "Mityana", "190", "121", "70", "91%"),
                    ("Annet Kyomuhendo", "AK", "Mubende", "142", "88", "41", "84%")],
        side_title="Needs attention", side_sub="Flagged every morning from the visits and surveys",
        side_rows=[("Kassanda parish 3", "37 follow-ups overdue", "Overdue"),
                   ("Annet Kyomuhendo", "No visit for 9 days", "Silent"),
                   ("Survey photos", "6 without a household photo", "At risk"),
                   ("Donor report Q3", "Ready to export: 4 districts", "Completed")],
        hero=("TODAY'S VISITS", "6", "/10", "households · 4 to go", 0.6, "Mityana parish 2", "5 surveys",
              [(9, "Mon"), (11, "Tue"), (6, "Wed")], "Visits / day", "target 10 a day"),
        stats=[("Visits", "26", "this week", MUTED, VIOLET), ("Surveys", "21", "completed", GREEN_D, TEAL),
               ("Follow-ups", "4", "due today", MUTED, AMBER)],
        next_title="Next household", next_name="Namusoke household", next_sub="Mityana parish 2 · 0.7 km · follow-up due",
        actions=[("New survey", "plus", "n04"), ("Register", "userplus", None)],
        list_title="Today's households", list_rows=[("Kizza household", "Surveyed · enrolled", "Visited"),
                                                    ("Namusoke household", "Next · follow-up · 0.7 km", "Due today"),
                                                    ("Ssali household", "Planned · new · 1.3 km", "Planned")],
        nav_role="ngo", tabs=[("Home", "home", "n02"), ("Households", "home", "n03"), ("Surveys", "listcheck", "n04"),
                              ("Me", "user", None)],
        record=dict(title="Namusoke household", sub="Household · Mityana parish 2", ini="NH", color=VIOLET,
                    chip=("Enrolled", GREEN), facts=[("Head of household", "Jane Namusoke"),
                                                     ("Members", "6 · 4 children under 15"),
                                                     ("Programme", "Nutrition support · since Jul"),
                                                     ("Location", "GPS verified · 11 m at check-in")],
                    sec_title="Visits", rows=[("Follow-up 22 Sep", "Survey 3 of 4 · photos 2", "Completed"),
                                              ("Follow-up 1 Sep", "Survey 2 of 4 · photos 2", "Completed"),
                                              ("Registration 12 Jul", "Baseline survey · consent signed", "Completed")],
                    extra_title="Programme progress", extra=[("Surveys done", 0.75, TEAL, "3 of 4"),
                                                            ("Visits on time", 0.9, GREEN, "9 of 10"),
                                                            ("Children weighed", 0.5, AMBER, "2 of 4")],
                    primary=("Start follow-up survey", "n04")),
        form=dict(title="Follow-up survey", sub="Namusoke household · checked in 11 m away", questions=[
            ("Meals eaten yesterday by the children", ["1", "2", "3 or more"], 2),
            ("Anyone sick in the last two weeks?", ["No", "Yes, treated", "Yes, not treated"], 0),
            ("Received this month's support pack?", ["Yes", "No"], 0)],
                  photo="Photo of the support pack", consent="Household head agreed to this visit",
                  primary="Submit survey"),
    ),
}

STATUS_COLOR = {"Visited": GREEN, "Due today": AMBER, "Planned": MUTED, "Completed": TEAL, "Overdue": RED,
                "Silent": RED, "At risk": AMBER, "Behind": RED, "Proposal shared": TEAL, "Proposal": TEAL,
                "New": BLUE, "Lost": MUTED, "Account opened": GREEN, "Waiting approval": AMBER, "Returned": RED,
                "Missed": RED, "Application": BLUE, "Follow-up": AMBER}


def _chip_status(s, x, y, label, anchor_end=True):
    col = STATUS_COLOR.get(label, BLUE)
    w = tw(label, 11.5, 600) + 24
    x0 = x - w if anchor_end else x
    chip(s, x0, y, label, col, h=22, size=11.5, dot=True)
    return w


# ------------------------------------------------------------------ web: the manager's overview
def overview(k):
    c = SECTORS[k]
    s = sector_shell(k, f"{k.upper()}1 {c['name']}: overview", "Overview", [c["name"], "Overview"])
    page_head(s, *c["page"])
    # KPI row
    n = len(c["kpis"])
    gap = 16
    kw = (X1 - X0 - gap * (n - 1)) / n
    y = Y0 + 84
    for i, (ic, col, lab, val, sub, frac, tag, delta) in enumerate(c["kpis"]):
        kpi(s, X0 + i * (kw + gap), y, kw, 150, ic, col, lab, val, sub, frac=frac, tag=tag, delta=delta)
    # funnel + attention
    y += 150 + 20
    fw = (X1 - X0) * 0.58
    s.rect(X0, y, fw, 300, fill=CARD, rx=12, stroke=LINE, name="funnel card")
    s.text(X0 + 24, y + 38, c["funnel_title"], 17, 600, INK)
    s.text(X0 + 24, y + 60, c["funnel_sub"], 13, 400, MUTED)
    funnel(s, X0 + 24, y + 92, fw - 48, c["funnel"], row_h=48, gap=16, label_w=170, of=c["funnel_of"])
    ax = X0 + fw + 20
    aw = X1 - ax
    s.rect(ax, y, aw, 300, fill=CARD, rx=12, stroke=LINE, name="attention card")
    s.text(ax + 24, y + 38, c["side_title"], 17, 600, INK)
    s.text(ax + 24, y + 60, c["side_sub"], 13, 400, MUTED, maxw=aw - 48)
    for i, (t, sub, st) in enumerate(c["side_rows"]):
        ry = y + 86 + i * 52
        if i:
            s.line(ax + 24, ry - 8, ax + aw - 24, ry - 8, LINE)
        s.text(ax + 24, ry + 14, t, 14, 600, INK, maxw=aw - 200)
        s.text(ax + 24, ry + 33, sub, 12.5, 400, MUTED, maxw=aw - 200)
        _chip_status(s, ax + aw - 24, ry + 6, st)
        s.link(ax, ry - 8, aw, 52, f"{k}09" if st == "Silent" else f"{k}10")
    s.link(X0, y, fw, 300, f"{k}10")
    # table
    y += 300 + 20
    th = 1080 - 24 - y
    s.rect(X0, y, X1 - X0, th, fill=CARD, rx=12, stroke=LINE, name="table card")
    s.text(X0 + 24, y + 38, c["table_title"], 17, 600, INK)
    s.text(X0 + 24, y + 60, c["table_sub"], 13, 400, MUTED)
    cols = c["table_cols"]
    tot = sum(w for _, w, _ in cols)
    scale = (X1 - X0 - 48) / tot
    hy = y + 78
    s.rect(X0 + 1, hy, X1 - X0 - 2, 34, fill="#F7F8FB", name="table head")
    cx = X0 + 24
    for lab, w, al in cols:
        w *= scale
        s.text(cx + (w - 16 if al == "end" else 0), hy + 22, lab, 11, 600, MUTED, anchor="end" if al == "end" else "start",
               spacing=0.6)
        cx += w
    rh = (th - 78 - 34 - 10) / len(c["table_rows"])
    for i, (nm, ini, sub, *vals) in enumerate(c["table_rows"]):
        ry = hy + 34 + i * rh
        cx = X0 + 24
        avatar(s, cx + 16, ry + rh / 2, 15, ini, [GREEN, TEAL, BLUE, AMBER, RED][i])
        s.text(cx + 42, ry + rh / 2 - 2, nm, 13.5, 600, INK)
        s.text(cx + 42, ry + rh / 2 + 15, sub, 11.5, 400, MUTED)
        cx += cols[0][1] * scale
        for j, v in enumerate(vals):
            w = cols[j + 1][1] * scale
            last = j == len(vals) - 1
            col = (GREEN if i < 3 else RED) if last else INK
            s.text(cx + w - 16, ry + rh / 2 + 5, v, 13.5, 700 if last else 400, col, anchor="end")
            cx += w
        s.link(X0, ry, X1 - X0, rh, f"{k}09")
    return s


# ------------------------------------------------------------------ phone: the field person's home
def home(k):
    c = SECTORS[k]
    NAV_ITEMS[c["nav_role"]] = c["tabs"]
    s = phone(f"{k.upper()}2 {c['name']}: home ({c['field_role'].lower()})")
    # Search, not the loan calculator: a distributor or an NGO has no loans (1 Dec 2026).
    home_top(s, c["rep"][1], c["rep"][0], tool="search", tool_link=c["tabs"][1][2])
    hero_card(s, 108, *c["hero"])
    s.text(PAD, 300, "This week", 15, 700, INK)
    stat_cards(s, 312, c["stats"])
    with s.g("next"):
        y = 418
        s.text(PAD, y, c["next_title"], 15, 700, INK)
        y += 12
        s.rect(PAD, y, MW - 2 * PAD, 112, fill=CARD, rx=20, stroke=LINE)
        s.rect(PAD + 14, y + 14, 36, 36, fill=tint(BRAND, 0.1), rx=11)
        s.icon({"d": "store", "i": "calendar"}.get(k, "home"), PAD + 22, y + 22, 20, BRAND, 2)
        s.text(PAD + 62, y + 30, c["next_name"], 14, 700, INK)
        s.text(PAD + 62, y + 48, c["next_sub"], 11.5, 400, GREEN_D, maxw=MW - 2 * PAD - 80)
        s.link(PAD, y, MW - 2 * PAD, 60, f"{k}03")
        bw = (MW - 2 * PAD - 38) / 2
        for i, (lab, ic, tgt) in enumerate(c["actions"]):
            x = PAD + 14 + i * (bw + 10)
            button(s, x, y + 64, lab, "primary" if i == 0 else "soft", icon=ic, w=bw, h=36, size=13)
            if tgt:
                s.link(x, y + 64, bw, 36, tgt)
    with s.g("today"):
        y = 566
        s.text(PAD, y, c["list_title"], 15, 700, INK)
        y += 12
        s.rect(PAD, y, MW - 2 * PAD, 3 * 42 + 8, fill=CARD, rx=18, stroke=LINE)
        for i, (t, sub, st) in enumerate(c["list_rows"]):
            ry = y + 4 + i * 42
            if i:
                s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
            s.text(PAD + 14, ry + 18, t, 13, 600, INK, maxw=170)
            s.text(PAD + 14, ry + 35, sub, 11, 400, MUTED, maxw=180)
            _chip_status(s, MW - PAD - 12, ry + 11, st)
            s.link(PAD, ry, MW - 2 * PAD, 42, f"{k}03")
    bottom_nav(s, "Home", role=c["nav_role"])
    return s


# ------------------------------------------------------------------ phone: one record
def record(k):
    c = SECTORS[k]
    r = c["record"]
    NAV_ITEMS[c["nav_role"]] = c["tabs"]
    s = phone(f"{k.upper()}3 {c['name']}: {r['title']}")
    app_bar(s, r["title"], back=f"{k}02", sub=r["sub"], right="more", history=True)
    with s.g("head"):
        y = 96
        avatar(s, PAD + 26, y + 26, 26, r["ini"], r["color"])
        s.text(PAD + 64, y + 22, r["title"], 16, 700, INK, maxw=MW - 2 * PAD - 150)
        lab, col = r["chip"]
        chip(s, PAD + 64, y + 32, lab, col, h=22, size=11.5, dot=True)
        s.rect(MW - PAD - 92, y + 6, 92, 40, fill=tint(GREEN, 0.12), rx=12)
        s.icon("pin", MW - PAD - 84, y + 16, 18, GREEN_D, 2)
        s.text(MW - PAD - 62, y + 31, "Check in", 12.5, 700, GREEN_D)
        s.link(MW - PAD - 92, y + 6, 92, 40, f"{k}04")
    with s.g("facts"):
        y = 170
        s.rect(PAD, y, MW - 2 * PAD, 4 * 40 + 8, fill=CARD, rx=18, stroke=LINE)
        for i, (lab, val) in enumerate(r["facts"]):
            ry = y + 4 + i * 40
            if i:
                s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
            s.text(PAD + 14, ry + 25, lab, 12, 400, MUTED)
            s.text(MW - PAD - 14, ry + 25, val, 12.5, 600, INK, anchor="end", maxw=200)
    with s.g("rows"):
        y = 356
        s.text(PAD, y, r["sec_title"], 15, 700, INK)
        y += 12
        s.rect(PAD, y, MW - 2 * PAD, 3 * 46 + 8, fill=CARD, rx=18, stroke=LINE)
        for i, (t, sub, st) in enumerate(r["rows"]):
            ry = y + 4 + i * 46
            if i:
                s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
            s.text(PAD + 14, ry + 20, t, 13, 600, INK, maxw=180)
            s.text(PAD + 14, ry + 37, sub, 11, 400, MUTED, maxw=200)
            _chip_status(s, MW - PAD - 12, ry + 13, st)
    with s.g("extra"):
        y = 538
        s.text(PAD, y, r["extra_title"], 15, 700, INK)
        y += 12
        s.rect(PAD, y, MW - 2 * PAD, 3 * 40 + 12, fill=CARD, rx=18, stroke=LINE)
        for i, (lab, frac, col, note) in enumerate(r["extra"]):
            ry = y + 10 + i * 40
            s.text(PAD + 14, ry + 14, lab, 12.5, 600, INK, maxw=170)
            s.text(MW - PAD - 14, ry + 14, note, 11.5, 600, col, anchor="end")
            progress(s, PAD + 14, ry + 22, MW - 2 * PAD - 28, frac, col, h=6)
    footer(s, r["primary"][0], r["primary"][1], icon="plus")
    return s


# ------------------------------------------------------------------ phone: the capture form
def form(k):
    c = SECTORS[k]
    f = c["form"]
    s = phone(f"{k.upper()}4 {c['name']}: {f['title'].lower()}")
    app_bar(s, f["title"], back=f"{k}03", sub=f["sub"], history=True)
    with s.g("verified"):
        y = 92
        s.rect(PAD, y, MW - 2 * PAD, 40, fill=tint(GREEN, 0.12), rx=12)
        s.icon("check", PAD + 12, y + 10, 20, GREEN_D, 2.4)
        s.text(PAD + 40, y + 25, "Visit verified by GPS · saved on the phone", 12.5, 600, GREEN_D,
               maxw=MW - 2 * PAD - 52)
    y = 150
    if k == "d":
        s.text(PAD, y, "Products", 15, 700, INK)
        y += 12
        for name, price, qty in f["lines"]:
            s.rect(PAD, y, MW - 2 * PAD, 60, fill=CARD, rx=14, stroke=LINE)
            s.text(PAD + 14, y + 25, name, 13, 600, INK, maxw=190)
            s.text(PAD + 14, y + 44, price, 11.5, 400, MUTED)
            bx = MW - PAD - 112
            s.rect(bx, y + 14, 100, 32, fill=tint(BRAND, 0.06), rx=10, stroke=LINE)
            s.text(bx + 18, y + 35, "−", 16, 700, INK2, anchor="middle")
            s.text(bx + 50, y + 35, str(qty), 14, 700, INK if qty else FAINT, anchor="middle")
            s.text(bx + 82, y + 35, "+", 16, 700, BRAND, anchor="middle")
            y += 68
        y += 4
        s.rect(PAD, y, MW - 2 * PAD, 76, fill=CARD, rx=14, stroke=LINE)
        s.text(PAD + 14, y + 28, f["total"][0], 13, 600, MUTED)
        s.text(MW - PAD - 14, y + 30, f["total"][1], 19, 700, INK, anchor="end")
        s.icon("route", PAD + 14, y + 44, 16, TEAL, 2)
        s.text(PAD + 36, y + 57, f["note"], 12, 600, TEAL, maxw=MW - 2 * PAD - 50)
    else:
        for q, opts, on in f["questions"]:
            s.text(PAD, y, q, 13.5, 700, INK, maxw=MW - 2 * PAD)
            y += 12
            for i, o in enumerate(opts):
                s.rect(PAD, y, MW - 2 * PAD, 36, fill=CARD, rx=10, stroke=BRAND if i == on else LINE)
                radio(s, PAD + 20, y + 18, on=i == on)
                s.text(PAD + 38, y + 23, o, 13, 600 if i == on else 400, INK)
                y += 42
            y += 16
        s.rect(PAD, y, MW - 2 * PAD, 52, fill=CARD, rx=12, stroke=LINE, dash="5 4")
        s.icon("camera", PAD + 14, y + 16, 20, BRAND, 2)
        s.text(PAD + 44, y + 31, f["photo"], 13, 600, BRAND, maxw=MW - 2 * PAD - 60)
        y += 64
        checkbox(s, PAD + 2, y, checked=True)
        s.text(PAD + 30, y + 14, f["consent"], 12.5, 400, INK2, maxw=MW - 2 * PAD - 34)
    footer(s, f["primary"], f"{k}02", icon="send", secondary="Draft", sec_target=f"!back:{k}03")
    return s


# ------------------------------------------------------------------ the screen functions
def d01_overview():
    return overview("d")


def d02_home():
    return home("d")


def d03_record():
    return record("d")


def d04_form():
    return form("d")


def n01_overview():
    return overview("n")


def n02_home():
    return home("n")


def n03_record():
    return record("n")


def n04_form():
    return form("n")


# ================================================================== more of each sector (1 Dec 2026, evening)
# The user: "Distribution Me isn't working, same to NGO... I can't log out... on the dashboard many pages not
# clicking". Every tab, menu item and button now opens a screen: the sector's own lists, people and Me, or the shared
# platform screens (locations, users, reports, targets, plans, field map), which are the same for every sector.
# 18 Dec 2026: each industry's menu opens only its own screens (the developer found Distribution's "Users" opening
# Lending's users and roles, with Lending's menu). Planning, field map and admin are drawn per industry below.
OWN = {"Route plans": "12", "Visit plans": "12", "Field map": "13", "Locations": "14", "Users": "15",
       "Roles & access": "16", "Reports & audit": "17"}

MORE = {
    "d": dict(
        people="Sales reps", records="Outlets", trans="Orders", rec_icon="store", trans_icon="listcheck",
        nav=[("SALES", [("Overview", "grid")]),
             ("PLANNING", [("Route plans", "route")]),
             ("FIELD", [("Sales reps", "users"), ("Field map", "map"), ("Outlets", "store")]),
             ("ORDERS", [("Orders", "listcheck")]),
             ("ADMIN", [("Locations", "layers"), ("Users", "user"), ("Roles & access", "shield"),
                        ("Reports & audit", "history")])],
        people_rows=[("Brenda Akello", "BA", "Ntinda depot", "612", "301", "118.4M", "49%"),
                     ("Moses Kato", "MK", "Nakawa depot", "588", "276", "102.7M", "47%"),
                     ("David Okello", "DO", "Kireka depot", "540", "233", "91.2M", "43%"),
                     ("Ruth Nantege", "RN", "Ntinda depot", "497", "201", "77.5M", "40%"),
                     ("Peter Ssemanda", "PS", "Wakiso depot", "455", "172", "61.0M", "38%"),
                     ("Esther Nabirye", "EN", "Mukono depot", "301", "71", "22.6M", "24%"),
                     ("Joseph Wasswa", "JW", "Wakiso depot", "188", "29", "8.9M", "15%")],
        rec_cols=[("OUTLET", 300, "start"), ("ROUTE", 220, "start"), ("LAST VISIT", 160, "start"),
                  ("ORDERS (Q3)", 140, "end"), ("VALUE (UGX)", 150, "end"), ("STATUS", 150, "end")],
        rec_rows=[("Kato Supermarket", "KS", "Ntinda", "Kireka market route", "Today 9:40 am", "11", "6.2M", "Visited"),
                  ("Mama Rose Shop", "MR", "Kireka", "Kireka market route", "9 days ago", "6", "2.1M", "Due today"),
                  ("Nsimbi Wholesale", "NW", "Kireka", "Kireka market route", "12 days ago", "4", "3.8M", "Overdue"),
                  ("Bweyogerere Mart", "BM", "Bweyogerere", "Namboole route", "Yesterday", "9", "4.4M", "Visited"),
                  ("Sseguku Traders", "ST", "Kira", "Kira road route", "3 days ago", "7", "2.9M", "Planned"),
                  ("Kyaliwajjala Stores", "KY", "Kira", "Kira road route", "Today 11:05 am", "5", "1.7M", "Visited")],
        trans_cols=[("ORDER", 260, "start"), ("OUTLET", 260, "start"), ("SALES REP", 200, "start"),
                    ("ITEMS", 110, "end"), ("VALUE (UGX)", 150, "end"), ("STATUS", 150, "end")],
        trans_rows=[("Order 1 Dec, 9:52 am", "OR", "today", "Kato Supermarket", "David Okello", "14", "640,000", "Submitted"),
                    ("Order 1 Dec, 9:10 am", "OR", "today", "Kyaliwajjala Stores", "Brenda Akello", "8", "312,000", "Submitted"),
                    ("Order 30 Nov, 4:20 pm", "OR", "yesterday", "Bweyogerere Mart", "Moses Kato", "12", "488,500", "Completed"),
                    ("Order 30 Nov, 11:45 am", "OR", "yesterday", "Sseguku Traders", "Ruth Nantege", "6", "201,000", "Completed"),
                    ("Order 29 Nov, 3:05 pm", "OR", "2 days ago", "Mama Rose Shop", "David Okello", "9", "298,500", "Completed")],
        list1=("Outlets", "Kireka market route · 14 outlets", [
            ("Kato Supermarket", "Visited today · ordered UGX 640,000", "Visited"),
            ("Mama Rose Shop", "Last order 9 days ago · 0.4 km", "Due today"),
            ("Nsimbi Wholesale", "Not visited in 12 days · 1.1 km", "Overdue"),
            ("Kireka Corner Shop", "Planned · 1.6 km", "Planned"),
            ("Bukasa Mini Mart", "Planned · 2.0 km", "Planned")]),
        list2=("Orders", "This week · UGX 5.7M · 15 orders", [
            ("Kato Supermarket", "Today 9:52 am · 14 items · UGX 640,000", "Submitted"),
            ("Kyaliwajjala Stores", "Yesterday · 8 items · UGX 312,000", "Completed"),
            ("Bweyogerere Mart", "Mon · 12 items · UGX 488,500", "Completed"),
            ("Mama Rose Shop", "Last week · 9 items · UGX 298,500", "Completed")]),
        list2_add="New order",
        me=dict(role="Sales rep · Kireka depot", month=[("Visits", "148"), ("Orders", "61"), ("Value (UGX)", "23.1M")],
                place=[("Depot", "Kireka"), ("Routes", "Kireka market, Namboole"), ("Manager", "Grace Atim")]),
    ),
    "n": dict(
        people="Field officers", records="Households", trans="Surveys", rec_icon="home", trans_icon="listcheck",
        nav=[("PROGRAMME", [("Overview", "grid")]),
             ("PLANNING", [("Visit plans", "route")]),
             ("FIELD", [("Field officers", "users"), ("Field map", "map"), ("Households", "home")]),
             ("DATA", [("Surveys", "listcheck")]),
             ("ADMIN", [("Locations", "layers"), ("Users", "user"), ("Roles & access", "shield"),
                        ("Reports & audit", "history")])],
        people_rows=[("Grace Nakato", "GN", "Mityana", "402", "361", "288", "99%"),
                     ("Peter Ochieng", "PO", "Mubende", "388", "340", "251", "98%"),
                     ("Sarah Auma", "SA", "Kassanda", "351", "297", "214", "97%"),
                     ("Denis Mugerwa", "DM", "Mityana", "322", "270", "190", "96%"),
                     ("Joan Akiror", "JA", "Mubende", "301", "246", "171", "95%"),
                     ("Isaac Mugisha", "IM", "Mityana", "190", "121", "70", "91%"),
                     ("Annet Kyomuhendo", "AK", "Mubende", "142", "88", "41", "84%")],
        rec_cols=[("HOUSEHOLD", 300, "start"), ("PARISH", 220, "start"), ("LAST VISIT", 160, "start"),
                  ("MEMBERS", 140, "end"), ("SURVEYS", 150, "end"), ("STATUS", 150, "end")],
        rec_rows=[("Namusoke household", "NH", "Mityana", "Mityana parish 2", "22 Sep", "6", "3 of 4", "Due today"),
                  ("Kizza household", "KH", "Mityana", "Mityana parish 2", "Today 10:15 am", "5", "4 of 4", "Visited"),
                  ("Ssali household", "SH", "Mityana", "Mityana parish 1", "New", "7", "0 of 4", "Planned"),
                  ("Achieng household", "AH", "Mubende", "Mubende parish 4", "3 days ago", "4", "2 of 4", "Visited"),
                  ("Okello household", "OH", "Kassanda", "Kassanda parish 3", "19 days ago", "8", "1 of 4", "Overdue"),
                  ("Nabukenya household", "NB", "Kassanda", "Kassanda parish 3", "Yesterday", "3", "3 of 4", "Visited")],
        trans_cols=[("SURVEY", 260, "start"), ("HOUSEHOLD", 260, "start"), ("FIELD OFFICER", 200, "start"),
                    ("PHOTOS", 110, "end"), ("GPS", 150, "end"), ("STATUS", 150, "end")],
        trans_rows=[("Follow-up 3 of 4", "SV", "today", "Kizza household", "Grace Nakato", "2", "8 m", "Submitted"),
                    ("Baseline survey", "SV", "today", "Nabukenya household", "Sarah Auma", "3", "14 m", "Submitted"),
                    ("Follow-up 2 of 4", "SV", "yesterday", "Achieng household", "Peter Ochieng", "2", "6 m", "Completed"),
                    ("Follow-up 3 of 4", "SV", "yesterday", "Namusoke household", "Grace Nakato", "2", "11 m", "Completed"),
                    ("Baseline survey", "SV", "2 days ago", "Okello household", "Annet Kyomuhendo", "0", "41 m", "At risk")],
        list1=("Households", "Mityana parish 2 · 38 households", [
            ("Kizza household", "Surveyed today · enrolled", "Visited"),
            ("Namusoke household", "Follow-up due · 0.7 km", "Due today"),
            ("Ssali household", "New · baseline survey · 1.3 km", "Planned"),
            ("Okello household", "Follow-up 19 days late · 2.2 km", "Overdue"),
            ("Nabukenya household", "Surveyed yesterday", "Visited")]),
        list2=("Surveys", "This week · 21 completed · 4 due", [
            ("Kizza household", "Today 10:15 am · follow-up 3 of 4", "Submitted"),
            ("Nabukenya household", "Yesterday · baseline · consent signed", "Completed"),
            ("Achieng household", "Mon · follow-up 2 of 4", "Completed"),
            ("Namusoke household", "Due today · follow-up 4 of 4", "Due today")]),
        list2_add="New survey",
        me=dict(role="Field officer · Mityana", month=[("Visits", "112"), ("Surveys", "96"), ("Enrolled", "31")],
                place=[("District", "Mityana"), ("Parishes", "Mityana 1, Mityana 2"), ("Manager", "Ruth Achieng")]),
    ),
}

STATUS_COLOR.update({"Submitted": BLUE})

for _k, _m in MORE.items():
    _c = SECTORS[_k]
    _c["nav"] = _m["nav"]
    _c["targets"] = {"Overview": f"{_k}01", _m["people"]: f"{_k}09", _m["records"]: f"{_k}10",
                     _m["trans"]: f"{_k}11", **{lab: f"{_k}{n}" for lab, n in OWN.items()}}
    _c["tabs"] = [("Home", "home", f"{_k}02"), (_m["records"], _m["rec_icon"], f"{_k}05"),
                  (_m["trans"], _m["trans_icon"], f"{_k}06"), ("Me", "user", f"{_k}07")]
    _c["actions"] = [(_c["actions"][0][0], _c["actions"][0][1], f"{_k}04"),
                     (_c["actions"][1][0], _c["actions"][1][1], {"d": f"{_k}03"}.get(_k, f"{_k}04"))]
    NAV_ITEMS[_c["nav_role"]] = _c["tabs"]

def sector_shell(k, title, active, crumbs):
    c = SECTORS[k]
    return shell(title, active, crumbs, user=c["manager"], nav=c["nav"], nav_target=c["targets"], badges=c["badges"],
                 search=c["search"], app_who=c["field_roles"], app_link=f"{k}00b", home_target=f"{k}01",
                 signout=f"{k}00", industry=c["name"])


def _web_table(s, k, y, cols, rows, status_last=False, link=None):
    """A full-width table card: rows are (name, initials, sub, *values)."""
    th = 1080 - 24 - y
    s.rect(X0, y, X1 - X0, th, fill=CARD, rx=12, stroke=LINE, name="table card")
    tot = sum(w for _, w, _ in cols)
    scale = (X1 - X0 - 48) / tot
    hy = y + 16
    s.rect(X0 + 1, hy, X1 - X0 - 2, 34, fill="#F7F8FB", name="table head")
    cx = X0 + 24
    for lab, w, al in cols:
        w *= scale
        s.text(cx + (w - 16 if al == "end" else 0), hy + 22, lab, 11, 600, MUTED,
               anchor="end" if al == "end" else "start", spacing=0.6)
        cx += w
    rh = min(72, (th - 16 - 34 - 10) / len(rows))
    palette = [GREEN, TEAL, BLUE, AMBER, RED, VIOLET, BRAND]
    for i, (nm, ini, sub, *vals) in enumerate(rows):
        ry = hy + 34 + i * rh
        if i:
            s.line(X0 + 24, ry, X1 - 24, ry, LINE)
        cx = X0 + 24
        avatar(s, cx + 16, ry + rh / 2, 15, ini, palette[i % len(palette)])
        s.text(cx + 42, ry + rh / 2 - 2, nm, 13.5, 600, INK, maxw=cols[0][1] * scale - 50)
        s.text(cx + 42, ry + rh / 2 + 15, sub, 11.5, 400, MUTED, maxw=cols[0][1] * scale - 50)
        cx += cols[0][1] * scale
        for j, v in enumerate(vals):
            w = cols[j + 1][1] * scale
            last = j == len(vals) - 1
            al = cols[j + 1][2]
            if last and status_last:
                _chip_status(s, cx + w - 16, ry + rh / 2 - 11, v)
            elif al == "end":
                col = (GREEN if i < len(rows) - 2 else RED) if last else INK
                s.text(cx + w - 16, ry + rh / 2 + 5, v, 13.5, 700 if last else 400, col, anchor="end")
            else:
                s.text(cx, ry + rh / 2 + 5, v, 13.5, 400, INK2, maxw=w - 16)
            cx += w
        if link:
            s.link(X0, ry, X1 - X0, rh, link)


def people(k):
    c, m = SECTORS[k], MORE[k]
    s = sector_shell(k, f"{k.upper()}9 {c['name']}: {m['people'].lower()}", m["people"], [c["name"], m["people"]])
    page_head(s, m["people"], f"{len(m['people_rows'])} of {c['page'][1].split(' · ')[1]} shown · Q3 2026 · "
                              "best first · sample data")
    _web_table(s, k, Y0 + 84, c["table_cols"], m["people_rows"], link=f"{k}10")
    return s


def records_web(k, which):
    c, m = SECTORS[k], MORE[k]
    if which == "records":
        title, cols, rows, key, sub = m["records"], m["rec_cols"], m["rec_rows"], f"{k}10", "every visit verified by GPS"
    else:
        title, cols, rows, key, sub = m["trans"], m["trans_cols"], m["trans_rows"], f"{k}11", "newest first"
    s = sector_shell(k, f"{k.upper()}{key[1:]} {c['name']}: {title.lower()}", title, [c["name"], title])
    page_head(s, title, f"{c['org']} · {sub} · sample data")
    _web_table(s, k, Y0 + 84, cols, rows, status_last=True, link=f"{k}09" if which == "trans" else None)
    return s


def phone_list(k, which):
    c, m = SECTORS[k], MORE[k]
    NAV_ITEMS[c["nav_role"]] = c["tabs"]
    title, sub, rows = m["list1"] if which == 1 else m["list2"]
    s = phone(f"{k.upper()}{4 + which} {c['name']}: {title.lower()}")
    app_bar(s, title, sub=sub, right="search")
    y = 96
    for t, d, st in rows:
        s.rect(PAD, y, MW - 2 * PAD, 62, fill=CARD, rx=16, stroke=LINE)
        s.rect(PAD + 12, y + 13, 36, 36, fill=tint(BRAND, 0.08), rx=11)
        s.icon(m["rec_icon"] if which == 1 else m["trans_icon"], PAD + 20, y + 21, 20, BRAND, 2)
        s.text(PAD + 60, y + 27, t, 13.5, 700, INK, maxw=150)
        s.text(PAD + 60, y + 45, d, 11, 400, MUTED, maxw=MW - 2 * PAD - 80)
        _chip_status(s, MW - PAD - 12, y + 10, st)
        s.link(PAD, y, MW - 2 * PAD, 62, f"{k}03")
        y += 70
    if which == 2:
        button(s, PAD, MH - 150, m["list2_add"], "primary", icon="plus", w=MW - 2 * PAD, h=46)
        s.link(PAD, MH - 150, MW - 2 * PAD, 46, f"{k}04")
    bottom_nav(s, title, role=c["nav_role"])
    return s


def me(k):
    c, m = SECTORS[k], MORE[k]
    NAV_ITEMS[c["nav_role"]] = c["tabs"]
    s = phone(f"{k.upper()}7 {c['name']}: me ({c['field_role'].lower()})")
    name, ini = c["rep"]
    avatar(s, MW / 2, 92, 34, ini, GREEN)
    s.text(MW / 2, 148, name, 18, 700, INK, anchor="middle")
    s.text(MW / 2, 168, m["me"]["role"], 12.5, 400, MUTED, anchor="middle")
    cw = 34 + tw(c["name"], 11.5, 600)
    chip(s, MW / 2 - cw / 2, 176, c["name"], YELLOW_D, h=22, size=11.5, dot=True, name="industry")
    y = 222
    s.text(PAD, y, "December 2026", 15, 700, INK)
    y += 12
    w = (MW - 2 * PAD - 16) / 3
    for i, (lab, val) in enumerate(m["me"]["month"]):
        x = PAD + i * (w + 8)
        s.rect(x, y, w, 66, fill=CARD, rx=16, stroke=LINE)
        s.text(x + 14, y + 30, val, 19, 700, INK, maxw=w - 20)
        s.text(x + 14, y + 50, lab, 11, 600, MUTED)
    y += 96
    s.text(PAD, y, "Where you work", 15, 700, INK)
    y += 12
    s.rect(PAD, y, MW - 2 * PAD, 3 * 38 + 8, fill=CARD, rx=16, stroke=LINE)
    for i, (lab, val) in enumerate(m["me"]["place"]):
        ry = y + 4 + i * 38
        if i:
            s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
        s.text(PAD + 14, ry + 24, lab, 12, 400, MUTED)
        s.text(MW - PAD - 14, ry + 24, val, 12.5, 600, INK, anchor="end", maxw=200)
    y += 3 * 38 + 36
    with s.g("row Sign out"):
        s.rect(PAD, y, MW - 2 * PAD, 48, fill=CARD, rx=14, stroke=LINE)
        s.icon("logout", PAD + 14, y + 13, 22, RED, 2)
        s.text(PAD + 48, y + 21, "Sign out", 13.5, 600, RED)
        s.text(PAD + 48, y + 38, "All sent · sign back in offline with your PIN", 11.5, 400, MUTED)
    s.link(PAD, y, MW - 2 * PAD, 48, f"{k}00b")
    bottom_nav(s, "Me", role=c["nav_role"])
    return s


def d05_outlets():
    return phone_list("d", 1)


def d06_orders():
    return phone_list("d", 2)


def d07_me():
    return me("d")


def d09_people():
    return people("d")


def d10_outlets():
    return records_web("d", "records")


def d11_orders():
    return records_web("d", "trans")


def n05_households():
    return phone_list("n", 1)


def n06_surveys():
    return phone_list("n", 2)


def n07_me():
    return me("n")


def n09_people():
    return people("n")


def n10_households():
    return records_web("n", "records")


def n11_surveys():
    return records_web("n", "trans")



# ================================================================== each industry's own planning and admin (18 Dec 2026)
# Before this, Distribution and NGO borrowed Lending's planning and admin pages, so one click put you in Lending's
# menu with loan roles. Now each industry draws its own, from the words and numbers below.
ADMIN = {
    "d": dict(
        plans=("Route plans", "This week · which outlets each sales rep visits, in order",
               [("SALES REP", 240, "start"), ("ROUTE", 240, "start"), ("OUTLETS", 110, "end"), ("VISITED", 110, "end"),
                ("ORDERS", 110, "end"), ("STATUS", 150, "end")],
               [("David Okello", "DO", "Kireka depot", "Kireka market route", "14", "9", "6", "Due today"),
                ("Brenda Akello", "BA", "Ntinda depot", "Ntinda stage route", "16", "16", "9", "Completed"),
                ("Moses Kato", "MK", "Nakawa depot", "Nakawa market route", "12", "7", "4", "Due today"),
                ("Ruth Nantege", "RN", "Ntinda depot", "Bukoto route", "15", "15", "7", "Completed"),
                ("Peter Ssemanda", "PS", "Wakiso depot", "Wakiso town route", "13", "4", "2", "Behind"),
                ("Joseph Wasswa", "JW", "Wakiso depot", "Nansana route", "12", "0", "0", "Silent")]),
        map=("Where each sales rep went today, outlet by outlet",
             [("Kireka", 0.22, 0.40), ("Ntinda", 0.52, 0.50), ("Nakawa", 0.62, 0.20), ("Mukono", 0.86, 0.60)],
             [("David Okello", "DO", "#7B4DDB", 6), ("Brenda Akello", "BA", "#D6336C", 9),
              ("Moses Kato", "MK", "#F18514", 4)], "outlets"),
        levels=["Region", "District", "Depot", "Route"],
        tree=[(0, "Central", "9 depots"), (1, "Kampala", "1,212"), (2, "Ntinda depot", "412"),
              (3, "Ntinda stage route", "38"), (3, "Bukoto route", "41"), (2, "Kireka depot", "388"),
              (3, "Kireka market route", "14"), (3, "Namboole route", "22"), (1, "Wakiso", "640"),
              (2, "Wakiso depot", "301"), (1, "Mukono", "402"), (0, "Eastern", "3 depots")],
        place=("Kireka market route", "Route · Kireka depot › Kampala › Central",
               [("Outlets", "14"), ("Visited this week", "9"), ("Orders", "6"), ("Value", "UGX 2.4M")], "outlets"),
        roles=[("Sales Rep", "46 users", "Android app, works offline", "Visits outlets on their routes, takes orders and "
                "stock checks"), ("Sales Manager", "9 users", "Dashboard", "Plans routes for their depots, watches "
                "the field map and reports"), ("Admin", "2 users", "Dashboard", "Users, roles, places, reports and "
                "the audit trail")],
        perms=[("Visit outlets, take orders and stock checks", [1, 0, 0]), ("Add and edit outlets", [1, 1, 1]),
               ("See outlets and orders", ["Own routes", "Their depots", "All"]), ("Plan routes", [0, 1, 1]),
               ("Field map and reports", [0, 1, 1]), ("Export reports", [0, 1, 1]), ("Users and roles", [0, 0, 1]),
               ("Places (depots and routes)", [0, 0, 1]), ("Audit trail", [0, 1, 1]),
               ("Works offline on the phone", [1, 0, 0])],
        users=[("Grace Atim", "GA", "g.atim@example.com", "Sales Manager", "Kampala depots", "Today 8:05 am", "Active"),
               ("Henry Lwanga", "HL", "h.lwanga@example.com", "Admin", "All places", "Mon", "Active"),
               ("David Okello", "DO", "d.okello@example.com", "Sales Rep", "Kireka depot", "Today 7:40 am", "Active"),
               ("Brenda Akello", "BA", "b.akello@example.com", "Sales Rep", "Ntinda depot", "Today 7:52 am", "Active"),
               ("Moses Kato", "MK", "m.kato@example.com", "Sales Rep", "Nakawa depot", "Today 8:12 am", "Active"),
               ("Joseph Wasswa", "JW", "j.wasswa@example.com", "Sales Rep", "Wakiso depot", "8 days ago", "Active"),
               ("Agnes Namata", "AN", "a.namata@example.com", "Sales Rep", "Mukono depot", "Not yet", "Invited")],
        audit=[("David Okello", "DO", "Android app", "1 Dec, 9:52 am", "Took an order", "Kato Supermarket",
                "14 items · UGX 640,000"),
               ("Brenda Akello", "BA", "Android app", "1 Dec, 9:10 am", "Checked in", "Kyaliwajjala Stores",
                "6 m from the outlet"),
               ("Grace Atim", "GA", "Dashboard", "30 Nov, 4:02 pm", "Changed a route plan", "Kireka market route",
                "Added Nsimbi Wholesale"),
               ("Henry Lwanga", "HL", "Dashboard", "30 Nov, 11:20 am", "Added user", "Agnes Namata",
                "Sales Rep · Mukono depot"),
               ("Moses Kato", "MK", "Android app", "29 Nov, 3:05 pm", "Stock check", "Bweyogerere Mart",
                "Soda 500 ml: out of stock")]),
    "n": dict(
        plans=("Visit plans", "This week · which households each field officer visits, in order",
               [("FIELD OFFICER", 240, "start"), ("PARISH", 240, "start"), ("HOUSEHOLDS", 120, "end"),
                ("VISITED", 110, "end"), ("SURVEYS", 110, "end"), ("STATUS", 150, "end")],
               [("Grace Nakato", "GN", "Mityana", "Mityana parish 2", "12", "8", "8", "Due today"),
                ("Peter Ochieng", "PO", "Mubende", "Mubende parish 4", "10", "10", "9", "Completed"),
                ("Sarah Auma", "SA", "Kassanda", "Kassanda parish 3", "11", "6", "5", "Due today"),
                ("Denis Mugerwa", "DM", "Mityana", "Mityana parish 1", "9", "9", "9", "Completed"),
                ("Isaac Mugisha", "IM", "Mityana", "Mityana parish 3", "10", "3", "2", "Behind"),
                ("Annet Kyomuhendo", "AK", "Mubende", "Mubende parish 1", "8", "0", "0", "Silent")]),
        map=("Where each field officer went today, household by household",
             [("Mityana", 0.30, 0.40), ("Busunju", 0.62, 0.18), ("Kassanda", 0.18, 0.82), ("Mubende", 0.86, 0.66)],
             [("Grace Nakato", "GN", "#7B4DDB", 5), ("Peter Ochieng", "PO", "#D6336C", 4),
              ("Sarah Auma", "SA", "#F18514", 4)], "households"),
        levels=["District", "Sub-county", "Parish", "Village"],
        tree=[(0, "Mityana", "1,940"), (1, "Mityana town", "812"), (2, "Mityana parish 1", "301"),
              (3, "Kabule", "88"), (3, "Ssekanyonyi", "71"), (2, "Mityana parish 2", "338"),
              (1, "Busunju", "520"), (0, "Mubende", "1,610"), (1, "Kiganda", "604"), (0, "Kassanda", "1,104")],
        place=("Mityana parish 2", "Parish · Mityana town › Mityana",
               [("Households", "38"), ("Visited this week", "21"), ("Surveys", "19"), ("Enrolled", "31")],
               "households"),
        roles=[("Field Officer", "38 users", "Android app, works offline", "Visits households, fills surveys with "
                "photos and consent"), ("Programme Manager", "6 users", "Dashboard", "Plans visits, watches the "
                "field map, checks data quality, donor reports"), ("Admin", "2 users", "Dashboard", "Users, roles, "
                "places, reports and the audit trail")],
        perms=[("Visit households and fill surveys", [1, 0, 0]), ("Add and edit households", [1, 1, 1]),
               ("See households and surveys", ["Own parishes", "Their districts", "All"]),
               ("Plan visits", [0, 1, 1]), ("Field map and reports", [0, 1, 1]), ("Donor reports and exports", [0, 1, 1]),
               ("Users and roles", [0, 0, 1]), ("Places (district to village)", [0, 0, 1]), ("Audit trail", [0, 1, 1]),
               ("Works offline on the phone", [1, 0, 0])],
        users=[("Ruth Achieng", "RA", "r.achieng@example.com", "Programme Manager", "Mityana, Mubende",
                "Today 8:20 am", "Active"),
               ("Paul Kirabo", "PK", "p.kirabo@example.com", "Admin", "All places", "Tue", "Active"),
               ("Grace Nakato", "GN", "g.nakato@example.com", "Field Officer", "Mityana", "Today 7:35 am", "Active"),
               ("Peter Ochieng", "PO", "p.ochieng@example.com", "Field Officer", "Mubende", "Today 7:58 am", "Active"),
               ("Sarah Auma", "SA", "s.auma@example.com", "Field Officer", "Kassanda", "Today 8:10 am", "Active"),
               ("Annet Kyomuhendo", "AK", "a.kyomuhendo@example.com", "Field Officer", "Mubende", "9 days ago",
                "Active"),
               ("Moses Tumusiime", "MT", "m.tumusiime@example.com", "Field Officer", "Kassanda", "Not yet",
                "Invited")],
        audit=[("Grace Nakato", "GN", "Android app", "1 Dec, 10:15 am", "Submitted a survey", "Kizza household",
                "Follow-up 3 of 4 · 2 photos · 8 m"),
               ("Sarah Auma", "SA", "Android app", "1 Dec, 9:40 am", "Enrolled a household", "Nabukenya household",
                "Consent signed"),
               ("Ruth Achieng", "RA", "Dashboard", "30 Nov, 3:30 pm", "Returned a survey", "Okello household",
                "GPS 41 m away: please revisit"),
               ("Paul Kirabo", "PK", "Dashboard", "30 Nov, 10:02 am", "Added user", "Moses Tumusiime",
                "Field Officer · Kassanda"),
               ("Peter Ochieng", "PO", "Android app", "29 Nov, 4:12 pm", "Checked in", "Achieng household",
                "6 m from the household")]),
}
ROLE_COL = {"Admin": VIOLET, "Sales Manager": TEAL, "Programme Manager": TEAL, "Sales Rep": BRAND,
            "Field Officer": BRAND}


def _admin_head(k, key, title, sub, button_label=None, target=None):
    c = SECTORS[k]
    s = sector_shell(k, f"{key.upper()} {c['name']}: {title.lower()}", title, [c["name"], title])
    page_head(s, title, sub)
    if button_label:
        bw = button(s, X1, Y0 + 10, button_label, "primary", icon="plus", anchor="end")
        s.link(X1 - bw, Y0 + 10, bw, 40, target)
    return s


def plans(k):
    title, sub, cols, rows = ADMIN[k]["plans"]
    s = _admin_head(k, f"{k}12", title, sub)
    _web_table(s, k, Y0 + 84, cols, rows, status_last=True, link=f"{k}13")
    return s


def field_map(k):
    from invest import CleanMap, _person_dot, _pts, _stop
    a = ADMIN[k]
    s = _admin_head(k, f"{k}13", "Field map", a["map"][0] + " · visits checked by GPS")
    y = Y0 + 84
    pw = 380
    mw = X1 - X0 - pw - 20
    mh = 1080 - 24 - y
    m = CleanMap(s, X0, y, mw, mh, areas=a["map"][1], rx=12)
    routes = [[(0.10, 0.70), (0.20, 0.56), (0.31, 0.50), (0.38, 0.38), (0.47, 0.34), (0.55, 0.40)],
              [(0.56, 0.12), (0.61, 0.24), (0.69, 0.30), (0.76, 0.20), (0.84, 0.28)],
              [(0.60, 0.72), (0.70, 0.78), (0.80, 0.70), (0.90, 0.84)]]
    for (nm, ini, col, n), pts in zip(a["map"][2], routes):
        xy = [m.P(*p) for p in pts[:max(n, 2)]]
        s.path("M" + _pts(xy), stroke=col, sw=4, sop=0.85, name=f"route {nm}")
        for j, (px, py) in enumerate(xy):
            _stop(s, px, py, j + 1, col)
        _person_dot(s, xy[-1][0] + 28, xy[-1][1] - 28, ini, col)
    px = X0 + mw + 20
    s.rect(px, y, pw, mh, fill=CARD, rx=12, stroke=LINE, name="people today")
    s.text(px + 20, y + 34, f"{MORE[k]['people']} today", 16, 700, INK)
    s.text(px + 20, y + 56, f"Stops today · {a['map'][3]} visited", 12.5, 400, MUTED)
    for i, (nm, ini, col, n) in enumerate(a["map"][2]):
        ry = y + 78 + i * 72
        if i:
            s.line(px + 20, ry, px + pw - 20, ry, LINE)
        s.rect(px + 20, ry + 18, 4, 36, fill=col, rx=2)
        avatar(s, px + 54, ry + 36, 18, ini, col)
        s.text(px + 82, ry + 41, nm, 14.5, 600, INK)
        s.text(px + pw - 20, ry + 43, str(n), 20, 800, INK, anchor="end")
        s.link(px, ry, pw, 72, f"{k}09")
    return s


def locations(k):
    a = ADMIN[k]
    lv = " › ".join(a["levels"])
    s = _admin_head(k, f"{k}14", "Locations", f"{lv} · every {MORE[k]['records'][:-1].lower()} and person sits in a place",
                    "Add place", f"{k}14b")
    y = Y0 + 84
    lw = 560
    s.rect(X0, y, lw, 1080 - 24 - y, fill=CARD, rx=12, stroke=LINE, name="places")
    s.text(X0 + 24, y + 34, "Places", 16, 700, INK)
    for j, (d, nm, n) in enumerate(a["tree"]):
        ry = y + 56 + j * 44
        on = nm == a["place"][0]
        if on:
            s.rect(X0 + 12, ry, lw - 24, 40, fill=tint(BRAND, 0.08), rx=8)
        s.icon("chevright", X0 + 24 + d * 22, ry + 11, 18, MUTED, 2)
        nw = s.text(X0 + 48 + d * 22, ry + 26, nm, 14.5, 700 if on else 400, INK)
        s.text(X0 + 58 + d * 22 + nw, ry + 26, a["levels"][d], 12, 400, FAINT)
        s.text(X0 + lw - 24, ry + 26, n, 13.5, 600, INK2, anchor="end")
    rx = X0 + lw + 20
    rw = X1 - rx
    s.rect(rx, y, rw, 1080 - 24 - y, fill=CARD, rx=12, stroke=LINE, name="place")
    title, path, stats, what = a["place"]
    s.text(rx + 24, y + 40, title, 24, 700, INK)
    s.text(rx + 24, y + 66, path, 14, 400, MUTED)
    kw = (rw - 48 - 48) / 4
    for i, (lab, v) in enumerate(stats):
        kx = rx + 24 + i * (kw + 16)
        col = [VIOLET, TEAL, GREEN, GREEN_D][i]
        s.rect(kx, y + 90, kw, 88, fill=tint(col, 0.08), rx=12)
        s.text(kx + 18, y + 130, v, 24, 800, col)
        s.text(kx + 18, y + 160, lab, 13.5, 600, INK2)
    from invest import CleanMap
    from charts import map_pin
    m = CleanMap(s, rx + 24, y + 198, rw - 48, 1080 - 24 - y - 222, lake=False, areas=[(title.split()[0], 0.5, 0.12)])
    for q in [(0.30, 0.40), (0.42, 0.52), (0.56, 0.36), (0.62, 0.62), (0.72, 0.46), (0.46, 0.72), (0.24, 0.62)]:
        map_pin(s, *m.P(*q), BRAND, size=1.2)
    return s


def add_place(k):
    from invest import _dialog, _dialog_footer
    s = locations(k)
    a = ADMIN[k]
    s.title = f"{k.upper()}14b {SECTORS[k]['name']}: add a place"
    w, h = 640, 470
    dx, dy = _dialog(s, "Add place", "Places are added from the top down", w, h, f"{k}14")
    x, fw = dx + 32, w - 64
    hw = (fw - 16) / 2
    from kit import field
    field(s, x, dy + 108, hw, "Level", a["levels"][-1], h=48, required=True, dropdown=True, size=15.5, icon="layers")
    field(s, x + hw + 16, dy + 108, hw, "Status", "Active", h=48, dropdown=True, size=15.5)
    parent = " › ".join(n for _, n, _ in a["tree"][:3])
    field(s, x, dy + 190, fw, f"Under (the {a['levels'][-2].lower()})", parent, h=48, required=True, dropdown=True,
          size=15.5, icon="pin")
    field(s, x, dy + 272, fw, "Name", "New " + a["levels"][-1].lower(), h=48, required=True, size=15.5, icon="edit")
    _dialog_footer(s, dx, dy, w, h, f"{k}14", "Save place", f"{k}14")
    return s


def users(k):
    a = ADMIN[k]
    s = _admin_head(k, f"{k}15", "Users", "Everyone who signs in · a person's role decides what they see · "
                                         "deactivate, never delete", "Add user", f"{k}15b")
    rows = [(nm, ini, mail, role, place, last, st) for nm, ini, mail, role, place, last, st in a["users"]]
    _web_table(s, k, Y0 + 84, [("USER", 280, "start"), ("ROLE", 180, "start"), ("PLACE", 220, "start"),
                                ("LAST SIGN-IN", 170, "start"), ("STATUS", 140, "end")], rows, status_last=True,
               link=f"{k}16")
    return s


def add_user(k):
    from invest import _dialog, _dialog_footer, _note
    from kit import field
    s = users(k)
    a = ADMIN[k]
    s.title = f"{k.upper()}15b {SECTORS[k]['name']}: add a user"
    w, h = 700, 560
    dx, dy = _dialog(s, "Add user", "They get an email to set their password", w, h, f"{k}15")
    x, fw = dx + 32, w - 64
    hw = (fw - 16) / 2
    nm, _ini, mail, role, place, _l, _s = a["users"][-1]
    field(s, x, dy + 108, hw, "Full name", nm, h=48, required=True, size=15.5, icon="user")
    field(s, x + hw + 16, dy + 108, hw, "Email", mail, h=48, required=True, size=15.5, icon="mail")
    field(s, x, dy + 190, hw, "Role", role, h=48, required=True, dropdown=True, size=15.5, icon="shield")
    field(s, x + hw + 16, dy + 190, hw, "Place they work", place, h=48, dropdown=True, size=15.5, icon="pin")
    first = a["roles"][0]
    _note(s, x, dy + 286, fw, f"A {first[0]} signs in on the {first[2].split(',')[0]} and sees only their own "
                              "work. The other roles use the dashboard.", BRAND, h=60)
    _dialog_footer(s, dx, dy, w, h, f"{k}15", "Send invitation", f"{k}15", icon="send")
    return s


def roles(k):
    a = ADMIN[k]
    s = _admin_head(k, f"{k}16", "Roles & access", f"{len(a['roles'])} roles · the server checks every action, the "
                                                  "screens only hide what a role cannot use")
    y = Y0 + 84
    n = len(a["roles"])
    cw = (X1 - X0 - 16 * (n - 1)) / n
    for i, (nm, cnt, where, what) in enumerate(a["roles"]):
        x = X0 + i * (cw + 16)
        col = ROLE_COL.get(nm, BRAND)
        s.rect(x, y, cw, 118, fill=CARD, rx=12, stroke=LINE, name=f"role {nm}")
        s.rect(x + 20, y + 20, 40, 40, fill=tint(col, 0.14), rx=10)
        s.icon("shield", x + 30, y + 30, 20, col, 2)
        s.text(x + 74, y + 40, nm, 17, 700, INK)
        s.text(x + 74 + tw(nm, 17, 700) + 10, y + 40, cnt, 13, 600, MUTED)
        s.text(x + 74, y + 62, where, 13, 400, INK2)
        s.text(x + 20, y + 98, what, 12.5, 400, MUTED, maxw=cw - 40)
    y += 138
    s.rect(X0, y, X1 - X0, 1080 - 24 - y, fill=CARD, rx=12, stroke=LINE, name="matrix")
    s.rect(X0 + 1, y + 12, X1 - X0 - 2, 42, fill="#F7F8FB")
    s.text(X0 + 24, y + 38, "PERMISSION", 11.5, 600, MUTED, spacing=0.6)
    cxs = [X0 + 900 + i * 250 for i in range(n)]
    for cx, (nm, *_r) in zip(cxs, a["roles"]):
        s.text(cx, y + 38, nm.upper(), 11.5, 600, MUTED, anchor="middle", spacing=0.6)
    rh = (1080 - 24 - y - 70) / len(a["perms"])
    for j, (p, vals) in enumerate(a["perms"]):
        ry = y + 54 + j * rh
        if j:
            s.line(X0 + 24, ry, X1 - 24, ry, LINE)
        s.text(X0 + 24, ry + rh / 2 + 5, p, 14.5, 400, INK)
        for cx, v in zip(cxs, vals):
            if v == 1:
                s.rect(cx - 13, ry + rh / 2 - 13, 26, 26, fill=tint(GREEN, 0.15), rx=7)
                s.icon("check", cx - 9, ry + rh / 2 - 9, 18, GREEN_D, 2.6)
            elif v == 0:
                s.circle(cx, ry + rh / 2, 3.5, fill="#D5D8E3")
            else:
                s.text(cx, ry + rh / 2 + 5, v, 13.5, 600, INK2, anchor="middle")
    return s


def audit(k):
    a = ADMIN[k]
    s = _admin_head(k, f"{k}17", "Reports & audit", "Every change: who, when, from which device · kept, never edited")
    rows = [(nm, ini, dev, when, act, rec, chg) for nm, ini, dev, when, act, rec, chg in a["audit"]]
    _web_table(s, k, Y0 + 84, [("WHO · DEVICE", 240, "start"), ("WHEN", 160, "start"), ("ACTION", 190, "start"),
                                ("RECORD", 210, "start"), ("CHANGE", 300, "start")], rows, link=f"{k}10")
    return s


def d12_plans():
    return plans("d")


def d13_field_map():
    return field_map("d")


def d14_locations():
    return locations("d")


def d14b_add_place():
    return add_place("d")


def d15_users():
    return users("d")


def d15b_add_user():
    return add_user("d")


def d16_roles():
    return roles("d")


def d17_audit():
    return audit("d")


def n12_plans():
    return plans("n")


def n13_field_map():
    return field_map("n")


def n14_locations():
    return locations("n")


def n14b_add_place():
    return add_place("n")


def n15_users():
    return users("n")


def n15b_add_user():
    return add_user("n")


def n16_roles():
    return roles("n")


def n17_audit():
    return audit("n")


WEB_SCREENS = [d01_overview, d09_people, d10_outlets, d11_orders, d12_plans, d13_field_map, d14_locations, d14b_add_place,
               d15_users, d15b_add_user, d16_roles, d17_audit,
               n01_overview, n09_people, n10_households, n11_surveys, n12_plans, n13_field_map, n14_locations,
               n14b_add_place, n15_users, n15b_add_user, n16_roles, n17_audit]
MOBILE_SCREENS = [d02_home, d03_record, d04_form, d05_outlets, d06_orders, d07_me,
                  n02_home, n03_record, n04_form, n05_households, n06_surveys, n07_me]
SCREENS = WEB_SCREENS + MOBILE_SCREENS

# Shared platform screens (the same for every sector): the viewer keeps the chosen sector while on them.
# No screen is shared between industries any more (18 Dec 2026): the w.. planning and admin screens are Lending's.
CORE_KEYS: list[str] = []
