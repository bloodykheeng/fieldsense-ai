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
        field_role="Sales rep", field_roles="Sales reps · merchandisers",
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
        field_role="Field officer", field_roles="Field officers · enumerators",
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
    # Investments (18 Dec 2026): a fund manager's advisers (Alpha Asset Managers' demo). The workflow follows how an
    # insurer's agents sell (contacts, appointments, meetings, a proposal, an application with ID and signature
    # photos, the first deposit, a standing order, approval by operations) and Letshego's base (GPS-verified meetings,
    # maker-checker approvals, targets). Fund names and figures are illustrative, not Alpha's.
    "i": dict(
        name="Investments",
        org="Alpha Asset Managers",
        manager=("Agnes Nabwire", "Head of Sales", "AN"),
        field_role="Investment Adviser", field_roles="Investment Advisers",
        rep=("Esther Namata", "EN"),
        search="Search clients, accounts, advisers…",
        nav=[("OVERVIEW", [("Overview", "grid")])],
        badges={},
        page=("Business development", "6 teams · 62 investment advisers · Q3 2026 (1 Jul to 30 Sep) · sample data"),
        kpis=[("calendar", VIOLET, "Meetings held", "3,412", "of 3,800 planned · 90%", 0.90, None, None),
              ("users", TEAL, "Clients met", "2,286", "1,540 of them new", None, None, None),
              ("file", BLUE, "Applications", "1,302", "57% of clients met", None, None, None),
              ("usercheck", GREEN, "Accounts opened", "1,108", "85% of applications", None, None, "+18% vs Q2"),
              ("coins", GREEN_D, "Money placed", "UGX 9.6B", "across the funds", None, None, None),
              ("user", RED, "Active advisers", "58 / 62", "4 below 20 meetings a month", 58 / 62, None, None)],
        funnel_title="Client to account", funnel_sub="Q3 2026 · all teams · clients met who opened an account",
        funnel=[("Clients met", 2286, VIOLET), ("Applications", 1302, TEAL), ("Accounts opened", 1108, GREEN)],
        funnel_of="of clients met",
        table_title="Advisers, best and weakest", table_sub="Q3 2026 · meetings, accounts opened and money placed",
        table_cols=[("ADVISER", 230, "start"), ("MEETINGS", 110, "end"), ("ACCOUNTS", 110, "end"),
                    ("PLACED (UGX)", 140, "end"), ("CONVERSION", 120, "end")],
        table_rows=[("Esther Namata", "EN", "Kampala Road team", "96", "38", "412.5M", "40%"),
                    ("Daniel Okiror", "DO", "Ntinda team", "91", "34", "366.0M", "37%"),
                    ("Brenda Achan", "BA", "Wandegeya team", "88", "31", "298.4M", "35%"),
                    ("Peter Mugisha", "PM", "Entebbe team", "41", "6", "52.0M", "15%"),
                    ("Brian Ouma", "BO", "Mukono team", "22", "2", "11.5M", "9%")],
        side_title="Needs attention", side_sub="Flagged every morning from meetings, applications and accounts",
        side_rows=[("No account number yet", "9 applications older than 7 days", "At risk"),
                   ("Follow-ups this week", "26 clients to call back", "Due today"),
                   ("Peter Mugisha", "9 meetings this month, rule is 20", "Behind"),
                   ("Brian Ouma", "No meeting for 8 days", "Silent")],
        hero=("TODAY'S MEETINGS", "3", "/5", "appointments · 2 to go", 0.6, "Kololo and Nakasero", "1 application",
              [(4, "Mon"), (5, "Tue"), (3, "Wed")], "Meetings / day", "rule: 20 a month"),
        stats=[("Meetings", "14", "this week", MUTED, VIOLET), ("Applications", "5", "recorded", GREEN_D, TEAL),
               ("Accounts", "3", "opened", MUTED, GREEN)],
        next_title="Next appointment", next_name="Sarah Nambi", next_sub="2:30 pm · Acacia Mall · school fees",
        actions=[("Record application", "plus", "i04"), ("Calculator", "coins", "i08")],
        list_title="Today's appointments", list_rows=[("John Ssemakula", "Met · calculator shared", "Completed"),
                                                      ("Sarah Nambi", "2:30 pm · Acacia Mall", "Due today"),
                                                      ("Diana Akello", "5:00 pm · her office", "Planned")],
        nav_role="adviser", tabs=[("Home", "home", "i02")],
        record=dict(title="Sarah Nambi", sub="Client · met through a colleague", ini="SN", color=VIOLET,
                    chip=("Account opened", GREEN), facts=[("Phone", "0772 55··· ··"),
                                                          ("Goal", "School fees in 2030"),
                                                          ("Adviser", "Esther Namata"),
                                                          ("Last meeting", "12 Dec · GPS verified, 9 m")],
                    sec_title="Her accounts at Alpha", rows=[
                        ("Alpha Income Fund", "Account AIF-20418 · UGX 2,000,000", "Account opened"),
                        ("Alpha Dollar Fund", "Application APP-77310 · USD 1,000", "Application"),
                        ("Pension mandate", "Talked about · follow up in March", "Follow-up")],
                    extra_title="Her plan (from the calculator)", extra=[("Today", 0.25, AMBER, "UGX 2,000,000"),
                                                                       ("Every month", 0.35, GREEN, "UGX 300,000"),
                                                                       ("By 2030 at 12% a year", 0.75, TEAL, "UGX 28.4M")],
                    primary=("Record application", "i04")),
        form=dict(title="Record application", sub="Sarah Nambi · a new account",
                  funds=[("Alpha Income Fund", "UGX · low risk · from UGX 100,000"),
                         ("Alpha Dollar Fund", "USD · low to medium risk · from USD 1,000"),
                         ("Separately managed account", "UGX / USD · bespoke · from UGX 200M"),
                         ("Pension mandate", "for retirement benefit schemes")], fund_on=1,
                  amounts=[("Amount", "USD 1,000"), ("Every month", "USD 100")],
                  ids=[("Alpha application ID", "APP-77310", "From Alpha's system when the application is made"),
                       ("Account number", "", "Enter it when Alpha opens the account")],
                  primary="Save"),
    ),
}

# The adviser's investment calculator (the same growth sum Alpha's own site shows: a deposit and a monthly
# top-up growing at an assumed yearly rate, compounding daily); shared with the client, saved on their record.
CALC = dict(product="Alpha Income Fund", rows=[("Today", "UGX 2,000,000"), ("Every month", "UGX 300,000"),
                                                 ("For", "5 years"), ("At", "12% a year (illustration)")],
               result="UGX 28.4M", paid_in="UGX 20.0M paid in", growth="UGX 8.4M growth",
               bars=[(6.1, "1"), (10.7, "2"), (15.9, "3"), (21.8, "4"), (28.4, "5")])

# Editions that are shown on their own (the Alpha demo): their screens draw no in-screen sector switch.
NO_SWITCH = {"i"}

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
    if k not in NO_SWITCH:
        sector_switch_web(s, X1, Y0 + 10, k)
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
    if k == "i":
        home_top(s, c["rep"][1], c["rep"][0], tool="calculator", tool_link="i08")
    else:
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
    if k == "i":
        _investment_form(s, f)
        footer(s, f["primary"], f"{k}06", icon="send", secondary="Draft", sec_target=f"{k}03")
        return s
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
    footer(s, f["primary"], f"{k}02", icon="send", secondary="Draft", sec_target=f"{k}03")
    return s


def _investment_form(s, f):
    """Record an application (18 Dec 2026): the adviser picks the product, the amounts, and types the application ID
    Alpha's own system gave; the account number is added when Alpha opens the account. No approvals here: Alpha's
    system decides; this app watches the field work and links each client to their accounts."""
    y = 150
    s.text(PAD, y, "Product", 14, 700, INK)
    y += 10
    for i, (name, note) in enumerate(f["funds"]):
        on = i == f["fund_on"]
        s.rect(PAD, y, MW - 2 * PAD, 44, fill=CARD, rx=10, stroke=BRAND if on else LINE)
        radio(s, PAD + 20, y + 22, on=on)
        s.text(PAD + 38, y + 20, name, 13, 700 if on else 600, INK)
        s.text(PAD + 38, y + 36, note, 11, 400, MUTED, maxw=MW - 2 * PAD - 50)
        y += 50
    y += 8
    s.rect(PAD, y, MW - 2 * PAD, 2 * 38 + 8, fill=CARD, rx=12, stroke=LINE)
    for i, (lab, val) in enumerate(f["amounts"]):
        ry = y + 4 + i * 38
        if i:
            s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
        s.text(PAD + 14, ry + 24, lab, 12, 400, MUTED)
        s.text(MW - PAD - 14, ry + 24, val, 13, 700, INK, anchor="end", maxw=220)
    y += 2 * 38 + 8 + 16
    for lab, val, hint in f["ids"]:
        s.text(PAD, y, lab, 12.5, 700, INK)
        y += 8
        s.rect(PAD, y, MW - 2 * PAD, 40, fill=CARD, rx=10, stroke=BRAND if val else LINE, dash=None if val else "5 4")
        s.text(PAD + 14, y + 25, val or "Not opened yet", 13, 600 if val else 400, INK if val else FAINT)
        y += 54
        s.text(PAD, y - 6, hint, 11, 400, MUTED, maxw=MW - 2 * PAD)
        y += 14


def calculator():
    """I8: the adviser's investment calculator, shown to the client on the phone and shared (18 Dec 2026)."""
    c = CALC
    NAV_ITEMS["adviser"] = SECTORS["i"]["tabs"]
    s = phone("I8 Investments: calculator")
    app_bar(s, "Calculator", back="i02", sub="Show a client how their money could grow")
    y = 96
    s.rect(PAD, y, MW - 2 * PAD, 40, fill=CARD, rx=12, stroke=BRAND)
    s.text(PAD + 14, y + 25, c["product"], 13.5, 700, INK)
    s.text(MW - PAD - 14, y + 25, "Change", 12, 600, BRAND, anchor="end")
    y += 52
    s.rect(PAD, y, MW - 2 * PAD, 4 * 40 + 8, fill=CARD, rx=14, stroke=LINE)
    for i, (lab, val) in enumerate(c["rows"]):
        ry = y + 4 + i * 40
        if i:
            s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
        s.text(PAD + 14, ry + 25, lab, 12.5, 400, MUTED)
        s.text(MW - PAD - 14, ry + 25, val, 13, 700, INK, anchor="end", maxw=220)
    y += 4 * 40 + 8 + 16
    s.rect(PAD, y, MW - 2 * PAD, 210, fill=tint(BRAND, 0.06), rx=18, stroke=LINE)
    s.text(PAD + 16, y + 28, "IN 5 YEARS", 11, 700, MUTED, spacing=0.8)
    s.text(PAD + 16, y + 62, c["result"], 28, 800, BRAND)
    s.text(PAD + 16, y + 84, f"{c['paid_in']} · {c['growth']}", 12, 600, GREEN_D, maxw=MW - 2 * PAD - 32)
    top = max(v for v, _ in c["bars"])
    bw = (MW - 2 * PAD - 32 - 4 * 14) / 5
    for i, (v, lab) in enumerate(c["bars"]):
        h = 84 * v / top
        bx = PAD + 16 + i * (bw + 14)
        s.rect(bx, y + 186 - h, bw, h, fill=BRAND if i == 4 else tint(BRAND, 0.35), rx=6)
        s.text(bx + bw / 2, y + 202, f"Yr {lab}", 10.5, 600, MUTED, anchor="middle")
    y += 222
    s.text(PAD, y, "Illustration only: the rate is assumed and real returns vary.", 11, 400, MUTED,
           maxw=MW - 2 * PAD)
    footer(s, "Share with the client", "i03", icon="send", secondary="Save", sec_target="i03")
    return s


def i_web_sign_in():
    """I0: the console's sign-in in the Alpha edition: no sector chips, signs in to the overview."""
    from web import W, H
    from kit import wordmark
    s = SVG(W, H, "I0 Investments: sign in")
    s.rect(0, 0, W, H, fill="#F4F6FA")
    wordmark(s, 64, 78, 26)
    s.text(66, 104, "for Alpha Asset Managers", 13, 400, MUTED)
    cw, ch = 480, 420
    cx, cy = (W - cw) / 2, (H - ch) / 2 - 20
    s.rect(cx, cy, cw, ch, fill=CARD, rx=28, stroke=LINE)
    s.text(cx + 48, cy + 70, "Welcome back", 28, 700, INK)
    s.text(cx + 48, cy + 98, "Sign in to follow your advisers' field work.", 14, 400, MUTED)
    for i, (lab, val) in enumerate([("Email or username", "agnes.nabwire"), ("Password", "••••••••••••")]):
        fy = cy + 130 + i * 86
        s.text(cx + 48, fy, lab, 13, 600, INK2)
        s.rect(cx + 48, fy + 10, cw - 96, 46, fill=CARD, rx=12, stroke=LINE)
        s.text(cx + 66, fy + 39, val, 14, 400, INK)
    button(s, cx + 48, cy + 320, "Sign in", "primary", w=cw - 96, h=48, size=15)
    s.link(cx + 48, cy + 320, cw - 96, 48, "i01")
    s.text(cx + cw / 2, cy + ch + 40, "Advisers in the field? Open the Android app →", 14, 600, BRAND, anchor="middle")
    s.link(cx, cy + ch + 20, cw, 34, "i00b")
    s.text(W / 2, H - 28, "FieldSense AI by Nexa AI · sample data", 12, 400, MUTED, anchor="middle")
    return s


def i_phone_sign_in():
    """I0b: the adviser's sign-in in the Alpha edition: no sector chips, signs in to the adviser's home."""
    from kit import triangle
    from mobile import BG, m_field, gesture
    s = phone("I0b Investments: adviser sign in", bg=BG, time="08:02")
    s.rect(MW / 2 - 30, 90, 60, 60, fill=BRAND, rx=18)
    triangle(s, MW / 2 - 17, 102, 34)
    s.text(MW / 2, 186, "Sign in", 22, 700, INK, anchor="middle")
    s.text(MW / 2, 210, "FieldSense AI · for Alpha's advisers", 13, 400, MUTED, anchor="middle")
    y = 248
    y += m_field(s, y, "Username, email or phone", "esther.namata", icon="user") + 12
    y += m_field(s, y, "Password", "••••••••••", icon="lock", suffix="Show") + 24
    button(s, PAD, y, "Sign in", "primary", w=MW - 2 * PAD, h=48, size=15)
    s.link(PAD, y, MW - 2 * PAD, 48, "i02")
    s.text(MW / 2, y + 80, "Works offline after the first sign-in", 12, 400, MUTED, anchor="middle")
    gesture(s)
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
CORE = {"Visit targets": "w10", "Visit plans": "w10d", "Route plans": "w10d", "Field map": "w04", "Locations": "w11",
        "Users": "w12", "Reports & audit": "w13"}

MORE = {
    "d": dict(
        people="Sales reps", records="Outlets", trans="Orders", rec_icon="store", trans_icon="listcheck",
        nav=[("SALES", [("Overview", "grid")]),
             ("PLANNING", [("Visit targets", "target"), ("Route plans", "route")]),
             ("FIELD", [("Sales reps", "users"), ("Field map", "map"), ("Outlets", "store")]),
             ("ORDERS", [("Orders", "listcheck")]),
             ("ADMIN", [("Locations", "layers"), ("Users", "user"), ("Reports & audit", "history")])],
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
             ("PLANNING", [("Visit targets", "target"), ("Visit plans", "route")]),
             ("FIELD", [("Field officers", "users"), ("Field map", "map"), ("Households", "home")]),
             ("DATA", [("Surveys", "listcheck")]),
             ("ADMIN", [("Locations", "layers"), ("Users", "user"), ("Reports & audit", "history")])],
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
    "i": dict(
        people="Advisers", records="Clients", trans="Accounts", rec_icon="user", trans_icon="file",
        nav=[("OVERVIEW", [("Overview", "grid")]),
             ("FIELD", [("Advisers", "users"), ("Clients", "user")]),
             ("BUSINESS", [("Accounts", "file")])],
        people_rows=[("Esther Namata", "EN", "Kampala Road team", "96", "38", "412.5M", "40%"),
                     ("Daniel Okiror", "DO", "Ntinda team", "91", "34", "366.0M", "37%"),
                     ("Brenda Achan", "BA", "Wandegeya team", "88", "31", "298.4M", "35%"),
                     ("Ivan Ssebunya", "IS", "Kampala Road team", "80", "27", "251.0M", "34%"),
                     ("Juliet Atim", "JA", "Ntinda team", "74", "22", "198.2M", "30%"),
                     ("Peter Mugisha", "PM", "Entebbe team", "41", "6", "52.0M", "15%"),
                     ("Brian Ouma", "BO", "Mukono team", "22", "2", "11.5M", "9%")],
        rec_cols=[("CLIENT", 280, "start"), ("ADVISER", 200, "start"), ("LAST MEETING", 170, "start"),
                  ("ACCOUNTS", 120, "end"), ("PLACED (UGX)", 150, "end"), ("STATUS", 170, "end")],
        rec_rows=[("Sarah Nambi", "SN", "Bugolobi", "Esther Namata", "12 Dec", "1 + 1 applied", "7,300,000", "Account opened"),
                  ("Paul Kintu", "PK", "Kololo", "Esther Namata", "Today 9:40 am", "2", "12,000,000", "Account opened"),
                  ("John Ssemakula", "JS", "Naguru", "Esther Namata", "Yesterday", "0", "-", "Follow-up"),
                  ("Grace Atuhaire", "GA", "Ntinda", "Daniel Okiror", "16 Dec", "0 + 1 applied", "-", "Application"),
                  ("Halima Nakato", "HN", "Mukono", "Brian Ouma", "3 weeks ago", "1", "800,000", "Overdue"),
                  ("Ivan Mutebi", "IM", "Kira", "Brenda Achan", "New contact", "0", "-", "New")],
        trans_cols=[("ACCOUNT / APPLICATION", 250, "start"), ("CLIENT", 210, "start"), ("PRODUCT", 200, "start"),
                    ("ADVISER", 170, "start"), ("AMOUNT", 130, "end"), ("STATUS", 170, "end")],
        trans_rows=[("Application APP-77310", "AP", "18 Dec", "Sarah Nambi", "Alpha Dollar Fund", "Esther Namata", "USD 1,000", "Application"),
                    ("Account AIF-20431", "AC", "opened 18 Dec", "Paul Kintu", "Alpha Income Fund", "Esther Namata", "UGX 2.0M", "Account opened"),
                    ("Application APP-77298", "AP", "16 Dec", "Grace Atuhaire", "Alpha Dollar Fund", "Daniel Okiror", "USD 2,500", "Application"),
                    ("Account AIF-20418", "AC", "opened 14 Dec", "Sarah Nambi", "Alpha Income Fund", "Esther Namata", "UGX 2.0M", "Account opened"),
                    ("Account SMA-00317", "AC", "opened 9 Dec", "Kintu Holdings Ltd", "Separately managed", "Brenda Achan", "UGX 250M", "Account opened")],
        list1=("Clients", "This week's list · 24 people", [
            ("Sarah Nambi", "Appointment today 2:30 pm", "Due today"),
            ("John Ssemakula", "Met yesterday · calculator shared", "Follow-up"),
            ("Diana Akello", "Appointment Friday 5:00 pm", "Planned"),
            ("Ivan Mutebi", "New contact · met at a wedding", "New"),
            ("Paul Kintu", "2 accounts · Income, Dollar", "Account opened")]),
        list2=("Accounts", "December · 9 applications · 6 opened", [
            ("Sarah Nambi", "Alpha Dollar Fund · APP-77310", "Application"),
            ("Paul Kintu", "Alpha Income Fund · AIF-20431", "Account opened"),
            ("Grace Atuhaire", "Alpha Dollar Fund · APP-77298", "Application"),
            ("Sarah Nambi", "Alpha Income Fund · AIF-20418", "Account opened")]),
        list2_add="Record application",
        me=dict(role="Investment Adviser · Kampala Road team", month=[("Meetings", "21"), ("Clients", "17"),
                                                                      ("Accounts", "6")],
                place=[("Team", "Kampala Road"), ("Area", "Kololo, Nakasero"), ("Team leader", "Agnes Nabwire")]),
    ),
}

STATUS_COLOR.update({"Submitted": BLUE})

for _k, _m in MORE.items():
    _c = SECTORS[_k]
    _c["nav"] = _m["nav"]
    _c["targets"] = {"Overview": f"{_k}01", _m["people"]: f"{_k}09", _m["records"]: f"{_k}10",
                     _m["trans"]: f"{_k}11", **CORE}
    _c["tabs"] = [("Home", "home", f"{_k}02"), (_m["records"], _m["rec_icon"], f"{_k}05"),
                  (_m["trans"], _m["trans_icon"], f"{_k}06"), ("Me", "user", f"{_k}07")]
    _c["actions"] = [(_c["actions"][0][0], _c["actions"][0][1], f"{_k}04"),
                     (_c["actions"][1][0], _c["actions"][1][1], {"d": f"{_k}03", "i": f"{_k}08"}.get(_k, f"{_k}04"))]
    NAV_ITEMS[_c["nav_role"]] = _c["tabs"]

SWITCH = [("Lending", "w01", "m03"), ("Distribution", "d01", "d02"), ("NGO", "n01", "n02"),
          ("Investments", "i01", "i02")]
_ACTIVE = {"w": "Lending", "m": "Lending", "d": "Distribution", "n": "NGO", "i": "Investments"}


def sector_switch_web(s, x_right, y, k):
    """Lending | Distribution | NGO, right-aligned at x_right: each opens that sector's overview."""
    widths = [tw(n, 13, 600) + 28 for n, _, _ in SWITCH]
    total = sum(widths) + 8
    x = x_right - total
    s.text(x - 12, y + 21, "Sector", 12.5, 600, MUTED, anchor="end")
    s.rect(x, y, total, 34, fill=CARD, rx=17, stroke=LINE, name="sector switch")
    cx = x + 4
    for (n, web_key, _), w in zip(SWITCH, widths):
        on = n == _ACTIVE.get(k)
        if on:
            s.rect(cx, y + 4, w, 26, fill=BRAND, rx=13, name=f"sector {n}")
        s.text(cx + w / 2, y + 21.5, n, 13, 600, "#FFFFFF" if on else INK2, anchor="middle")
        s.link(cx, y + 2, w, 30, web_key)
        cx += w


def sector_switch_phone(s, y, k, label="Switch sector (demo)"):
    """A card with Lending, Distribution, NGO: each opens that sector's field home."""
    s.text(PAD, y, label, 15, 700, INK)
    y += 12
    s.rect(PAD, y, MW - 2 * PAD, 52, fill=CARD, rx=16, stroke=LINE)
    w = (MW - 2 * PAD - 16) / len(SWITCH)
    for i, (n, _, phone_key) in enumerate(SWITCH):
        x = PAD + 8 + i * w
        on = n == _ACTIVE.get(k)
        if on:
            s.rect(x, y + 8, w, 36, fill=BRAND, rx=12)
        s.text(x + w / 2, y + 31, n, 11.5, 600, "#FFFFFF" if on else INK2, anchor="middle")
        s.link(x, y + 6, w, 40, phone_key)


def sector_shell(k, title, active, crumbs):
    c = SECTORS[k]
    return shell(title, active, crumbs, user=c["manager"], nav=c["nav"], nav_target=c["targets"], badges=c["badges"],
                 search=c["search"], app_who=c["field_roles"], app_link=f"{k}02", home_target=f"{k}01",
                 signout="i00" if k == "i" else "w00")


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
    if k not in NO_SWITCH:
        sector_switch_web(s, X1, Y0 + 10, k)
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
    if k not in NO_SWITCH:
        sector_switch_web(s, X1, Y0 + 10, k)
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
    y = 196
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
    if k not in NO_SWITCH:
        sector_switch_phone(s, y, k)
        y += 92
    with s.g("row Sign out"):
        s.rect(PAD, y, MW - 2 * PAD, 48, fill=CARD, rx=14, stroke=LINE)
        s.icon("logout", PAD + 14, y + 13, 22, RED, 2)
        s.text(PAD + 48, y + 21, "Sign out", 13.5, 600, RED)
        s.text(PAD + 48, y + 38, "All sent · sign back in offline with your PIN", 11.5, 400, MUTED)
    s.link(PAD, y, MW - 2 * PAD, 48, "i00b" if k == "i" else "m02")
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


def i01_overview():
    return overview("i")


def i02_home():
    return home("i")


def i03_record():
    return record("i")


def i04_record_application():
    return form("i")


def i05_clients():
    return phone_list("i", 1)


def i06_accounts():
    return phone_list("i", 2)


def i07_me():
    return me("i")


def i09_advisers():
    return people("i")


def i10_clients():
    return records_web("i", "records")


def i11_accounts():
    return records_web("i", "trans")


def i00_sign_in():
    return i_web_sign_in()


def i00b_sign_in():
    return i_phone_sign_in()


def i08_calculator():
    return calculator()


WEB_SCREENS = [d01_overview, d09_people, d10_outlets, d11_orders, n01_overview, n09_people, n10_households, n11_surveys,
               i00_sign_in, i01_overview, i09_advisers, i10_clients, i11_accounts]
MOBILE_SCREENS = [d02_home, d03_record, d04_form, d05_outlets, d06_orders, d07_me,
                  n02_home, n03_record, n04_form, n05_households, n06_surveys, n07_me,
                  i00b_sign_in, i02_home, i03_record, i04_record_application, i05_clients, i06_accounts, i07_me, i08_calculator]
SCREENS = WEB_SCREENS + MOBILE_SCREENS

# Shared platform screens (the same for every sector): the viewer keeps the chosen sector while on them.
CORE_KEYS = ["w04", "w10", "w10b", "w10c", "w10d", "w10e", "w10f", "w11", "w11b", "w12", "w12b", "w12c", "w13"]
