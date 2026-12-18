"""The Investments edition (Alpha Asset Managers' demo). Rebuilt 18 Dec 2026 (late night) after the developer tested it.

The words a fund manager's sales team uses:
  Client pipeline     everyone the advisors have met: Prospect -> Lead -> Investor.
  Prospect            added in the field (or by an Admin on the dashboard): name, phone, the GPS point, a few details,
                      and optionally where: Region > District > County > Sub-county > Parish > Village (for reports
                      and the map only).
  Lead                the advisor helped them open an account on Alpha's own system and pay the first deposit (from
                      UGX 100,000 on the Alpha Income Fund); Alpha's application number is recorded.
  Investor            Alpha opened the account; its account number is recorded.
  Additional account  an investor opens another account (another fund): recorded the same way (application number,
                      then account number) and counted on its own in the reports.

Two roles only: Admin (the dashboard: monitors, reports, and can do all an advisor does) and Financial Advisor (the
Android app). A Financial Advisor is a user with that role; their figures are a report, not a page of their own.
Every button, tab and menu item opens a screen. Type is set to read at a normal distance (body 16 px on the web,
14 to 15 px on the phone). Light first; dark mode is derived from the colours (theme.py), so light surfaces here
become dark there. Sample data only.
"""
from __future__ import annotations

import math

from charts import map_pin
from kit import (AMBER, BRAND, BRAND_D, CARD, FAINT, GREEN, GREEN_D, INK, INK2, LINE, LINE2, MUTED, RED, SVG, TEAL,
                 VIOLET, YELLOW, YELLOW_D, avatar, button, checkbox, chip, field, radio, tint, toggle, tw, wordmark)
from mobile import BG, MH, MW, NAV_ITEMS, PAD, app_bar, bottom_nav, footer, gesture, m_field, phone, status_bar

W, H = 1920, 1080
SBW, TOPH = 272, 72
CX0, CX1 = SBW + 36, W - 36
CY0 = TOPH + 28
CW = CX1 - CX0
PAGE = "#F6F7F9"
HEAD_BG = "#F7F8FB"
PURPLE = "#7B4DDB"

ORG = "Alpha Asset Managers"
ROLE_FIELD = "Financial Advisor"
ADMIN = ("Robert Katuntu", "Admin", "RK")
STAGE_COL = {"Prospect": VIOLET, "Lead": TEAL, "Investor": GREEN}
STATUS_COL = {**STAGE_COL, "Application": AMBER, "Opened": GREEN, "Active": GREEN, "Invited": AMBER,
              "Silent": RED, "Overdue": RED, "Due today": AMBER, "Planned": BRAND, "Done": TEAL,
              "First account": BRAND, "Additional account": PURPLE, "Admin": PURPLE, "Financial Advisor": BRAND}

# name, initials, colour (their route on the map), area, prospects, leads, investors, additional accounts, placed,
# appointments kept, planned, last check-in, visits today
ADVISORS = [
    ("Eva Nalubega", "EN", PURPLE, "Kira · Wakiso", 48, 14, 11, 3, "41.2M", 62, 66, "10:42 am, Bweyogerere", 5),
    ("Betty Akello", "BA", "#D6336C", "Nakawa · Kampala", 44, 12, 9, 2, "36.5M", 58, 60, "10:15 am, Ntinda", 4),
    ("Victory Ainembabazi", "VA", "#F18514", "Goma · Mukono", 39, 11, 8, 2, "30.0M", 55, 61, "9:58 am, Seeta", 4),
    ("Daniel Okiror", "DO", "#0E9AA7", "Entebbe · Wakiso", 31, 7, 5, 1, "18.4M", 47, 60, "Yesterday 5:20 pm", 2),
    ("Juliet Atim", "JA", "#2F9E44", "Kira · Wakiso", 28, 6, 4, 0, "12.9M", 41, 52, "9:30 am, Najjera", 3),
    ("Brian Ouma", "BO", "#868E96", "Nansana · Wakiso", 9, 1, 0, 0, "0", 12, 40, "6 days ago", 0),
]
ADV = {a[0]: a for a in ADVISORS}

PRODUCTS = [("Alpha Income Fund", "UGX · low risk · from UGX 100,000"),
            ("Alpha Dollar Fund", "USD · low to medium risk · from USD 1,000"),
            ("Separately managed account", "UGX or USD · bespoke · from UGX 200M"),
            ("Pension mandate", "for retirement benefit schemes")]
LEVELS = ["Region", "District", "County", "Sub-county", "Parish", "Village"]

# The dashboard's menu: every item opens a screen of this edition. No item repeats its group's name.
NAV = [("MONITOR", [("Overview", "grid", "i01"), ("Field map", "map", "i20"), ("Reports", "trendup", "i40")]),
       ("SALES", [("Client pipeline", "users", "i21"), ("Accounts", "wallet", "i23")]),
       ("ADMIN", [("Users", "user", "i27"), ("Roles & permissions", "shield", "i28"), ("Locations", "layers", "i26"),
                  ("Audit trail", "history", "i29")])]

# The advisor's phone: four tabs, each a screen.
NAV_ITEMS["advisor"] = [("Home", "home", "i02"), ("Clients", "users", "i05"), ("Calendar", "calendar", "i11"),
                        ("Me", "user", "i07")]


# ------------------------------------------------------------------ small pieces
def _chip(s, x, y, label, end=False, h=28, size=13.5):
    w = 34 + tw(label, size, 600)
    chip(s, x - w if end else x, y, label, STATUS_COL.get(label, BRAND), h=h, size=size, dot=True)
    return w


def _pill(s, x, y, label, value, target=None, end=False):
    """A filter: 'Label: value' with a caret. Returns its width."""
    w = tw(label + ":", 14.5) + tw(value, 14.5, 600) + 66
    if end:
        x -= w
    s.rect(x, y, w, 44, fill=CARD, rx=12, stroke=LINE, shadow=False, name=f"filter {label}")
    lw = s.text(x + 16, y + 28, label + ":", 14.5, 400, MUTED)
    s.text(x + 22 + lw, y + 28, value, 14.5, 600, INK)
    s.icon("chevdown", x + w - 34, y + 13, 18, MUTED, 2)
    s.link(x, y, w, 44, target)
    return w


def _pills_right(s, y, pills):
    x = CX1
    for lab, val, tgt in reversed(pills):
        x -= _pill(s, x, y, lab, val, tgt, end=True) + 10


def _tabs(s, x, y, items, active=0):
    """Rounded tabs with counts. items: (label, target)."""
    for i, (lab, tgt) in enumerate(items):
        w = tw(lab, 15, 600) + 40
        on = i == active
        s.rect(x, y, w, 44, fill=BRAND if on else CARD, rx=22, stroke=None if on else LINE, shadow=False)
        s.text(x + w / 2, y + 28, lab, 15, 600, "#FFFFFF" if on else INK2, anchor="middle")
        s.link(x, y, w, 44, tgt)
        x += w + 10
    return x


def _utabs(s, y, items, active):
    """Underlined page tabs (a report's views)."""
    s.line(CX0, y + 44, CX1, y + 44, LINE)
    x = CX0
    for i, (lab, tgt) in enumerate(items):
        on = i == active
        w = s.text(x, y + 28, lab, 16.5, 600 if on else 400, BRAND if on else MUTED)
        if on:
            s.rect(x, y + 41, w, 3, fill=BRAND, rx=1.5)
        s.link(x - 8, y, w + 16, 44, tgt)
        x += w + 40


def _actions(s, y, actions):
    """Buttons right-aligned at y, given left to right: (label, kind, icon, target)."""
    x = CX1
    for label, kind, icon, tgt in reversed(actions):
        w = button(s, x, y, label, kind, icon=icon, h=46, size=15, anchor="end")
        s.link(x - w, y, w, 46, tgt)
        x -= w + 12


def _card(s, x, y, w, h, title=None, sub=None, more=None, target=None, name=None):
    s.rect(x, y, w, h, fill=CARD, rx=16, stroke=LINE, name=name or title or "card")
    mw = tw(more, 14.5, 600) if more else 0
    if title:
        s.text(x + 24, y + 38, title, 19, 700, INK, maxw=w - 60 - mw)
    if sub:
        s.text(x + 24, y + 62, sub, 14, 400, MUTED, maxw=w - 48)
    if more:
        s.text(x + w - 24, y + 38, more, 14.5, 600, BRAND, anchor="end")
        s.link(x + w - 32 - mw, y + 14, mw + 16, 34, target)


def _arrow_link(s, x, y, target):
    """The quiet corner arrow that opens what a card counted."""
    s.icon("arrowupright", x - 30, y + 14, 18, FAINT, 2)
    s.link(x - 42, y + 4, 38, 38, target)


def _kpi(s, x, y, w, h, icon, col, label, value, sub, delta=None, target=None):
    s.rect(x, y, w, h, fill=CARD, rx=16, stroke=LINE, name=f"kpi {label}")
    s.rect(x + 20, y + 20, 44, 44, fill=tint(col, 0.14), rx=12, shadow=False)
    s.icon(icon, x + 31, y + 31, 22, col, 2)
    s.text(x + 78, y + 48, label, 15.5, 600, INK2, maxw=w - 120)
    vw = s.text(x + 20, y + 108, value, 32, 800, INK)
    if delta:
        s.icon("trendup", x + 32 + vw, y + 90, 18, GREEN_D, 2.2)
        s.text(x + 56 + vw, y + 106, delta, 14, 600, GREEN_D)
    s.text(x + 20, y + 134, sub, 14, 400, MUTED, maxw=w - 40)
    if target:
        _arrow_link(s, x + w - 8, y + 6, target)


def _table(s, x, y, w, cols, rows, row_h=84, links=None):
    """cols: (label, width, align); widths scale to fill w. A cell is a str or a tuple:
    ("person", name, sub, initials, colour) · ("two", main, sub) · ("chip", label)."""
    k = (w - 48) / sum(c[1] for c in cols)
    gap = [28 if j and al == "start" and cols[j - 1][2] == "end" else 0 for j, (_l, _w, al) in enumerate(cols)]
    s.rect(x + 1, y, w - 2, 46, fill=HEAD_BG, name="table head")
    cx = x + 24
    xs = []
    for j, (lab, cw, al) in enumerate(cols):
        cw *= k
        xs.append((cx, cw))
        s.text(cx + cw - 12 if al == "end" else cx + gap[j], y + 29, lab, 12.5, 600, MUTED,
               anchor="end" if al == "end" else "start", spacing=0.6)
        cx += cw
    for i, row in enumerate(rows):
        ry = y + 46 + i * row_h
        if i:
            s.line(x + 24, ry, x + w - 24, ry, LINE)
        mid = ry + row_h / 2
        for j, cell in enumerate(row):
            cx, cw = xs[j]
            al, g = cols[j][2], gap[j]
            if isinstance(cell, tuple):
                kind = cell[0]
                if kind == "person":
                    _, nm, sub, ini, col = cell
                    avatar(s, cx + g + 20, mid, 20, ini, col)
                    s.text(cx + g + 52, mid - 3, nm, 16, 600, INK, maxw=cw - g - 60)
                    s.text(cx + g + 52, mid + 18, sub, 14, 400, MUTED, maxw=cw - g - 60)
                elif kind == "two":
                    if al == "end":
                        s.text(cx + cw - 12, mid - 3, cell[1], 16, 600, INK, anchor="end")
                        s.text(cx + cw - 12, mid + 18, cell[2], 14, 400, MUTED, anchor="end")
                    else:
                        s.text(cx + g, mid - 3, cell[1], 16, 600, INK, maxw=cw - g - 16)
                        s.text(cx + g, mid + 18, cell[2], 14, 400, MUTED, maxw=cw - g - 16)
                elif kind == "chip":
                    if al == "end":
                        _chip(s, cx + cw - 12, mid - 14, cell[1], end=True)
                    else:
                        _chip(s, cx + g, mid - 14, cell[1])
            elif al == "end":
                s.text(cx + cw - 12, mid + 6, cell, 16, 400, INK, anchor="end")
            else:
                s.text(cx + g, mid + 6, cell, 16, 400, INK2, maxw=cw - g - 16)
        tgt = links[i] if links and i < len(links) else None
        if tgt:
            s.link(x, ry, w, row_h, tgt)
    return y + 46 + len(rows) * row_h


# ------------------------------------------------------------------ the map (calm, like today's light map styles)
def _pts(pts):
    return " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def _smooth(pts):
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(1, len(pts) - 1):
        nx, ny = pts[i + 1] if i == len(pts) - 2 else ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        d += f" Q{pts[i][0]:.1f} {pts[i][1]:.1f} {nx:.1f} {ny:.1f}"
    if len(pts) == 2:
        d += f" L{pts[1][0]:.1f} {pts[1][1]:.1f}"
    return d


class CleanMap:
    """Land, water, a few parks, named main roads and quiet side roads, area names in small capitals. Nothing else:
    what the map is for (routes, clients, counts) is drawn on top and stands out."""

    MAJOR = [[(-0.02, 0.30), (0.25, 0.26), (0.55, 0.33), (0.80, 0.28), (1.02, 0.22)],
             [(0.36, -0.02), (0.40, 0.30), (0.34, 0.62), (0.42, 1.02)],
             [(-0.02, 0.80), (0.25, 0.70), (0.55, 0.66), (0.75, 0.50), (1.02, 0.46)]]
    MINOR = [[(0.62, -0.02), (0.66, 0.30), (0.72, 0.62)], [(0.04, 0.50), (0.20, 0.46), (0.36, 0.47)],
             [(0.40, 0.30), (0.50, 0.48), (0.56, 0.66)], [(0.80, 0.28), (0.88, 0.12), (0.95, -0.02)],
             [(0.10, 0.08), (0.20, 0.18), (0.25, 0.26)], [(0.22, 0.70), (0.17, 0.88), (0.14, 1.02)],
             [(0.75, 0.50), (0.84, 0.66), (0.90, 0.78)]]
    PARKS = [(0.16, 0.62, 0.07, 0.06), (0.48, 0.15, 0.06, 0.07), (0.82, 0.40, 0.05, 0.08), (0.58, 0.82, 0.06, 0.05)]

    def __init__(self, s, x, y, w, h, areas=(), lake=True, rx=12, flip=False):
        self.s, self.x, self.y, self.w, self.h, self.flip = s, x, y, w, h, flip
        n = getattr(s, "_maps", 0) + 1
        s._maps = n
        s.raw(f'<defs><clipPath id="mapclip{n}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
              f'rx="{rx}"/></clipPath></defs>')
        s.raw(f'<g clip-path="url(#mapclip{n})">')
        s.rect(x, y, w, h, fill="#EEF1F5", name="land")
        P = self.P
        for fx, fy, a, b in self.PARKS:
            cx, cy = P(fx, fy)
            a, b = a * w, b * h
            s.path(f"M{cx - a:.1f} {cy:.1f} A{a:.1f} {b:.1f} 0 1 0 {cx + a:.1f} {cy:.1f} "
                   f"A{a:.1f} {b:.1f} 0 1 0 {cx - a:.1f} {cy:.1f} Z", fill="#DDEBDA", name="park")
        if lake:
            a, b, c, d = P(0.58, 1.05), P(0.78, 0.80), P(1.05, 0.66), P(1.05, 1.05)
            s.path(f"M{a[0]:.1f} {a[1]:.1f} Q{b[0]:.1f} {b[1]:.1f} {c[0]:.1f} {c[1]:.1f} L{d[0]:.1f} {d[1]:.1f} Z",
                   fill="#CFDFF2", name="lake")
            lx, ly = P(0.88, 0.93)
            s.text(lx, ly, "Lake Victoria", 13, 400, "#7D97BA", anchor="middle", italic=True)
        for road in self.MINOR:
            d = _smooth([P(*p) for p in road])
            s.path(d, stroke="#E0E4EB", sw=7, name="side road casing")
            s.path(d, stroke="#FFFFFE", sw=4, name="side road")
        for road in self.MAJOR:
            d = _smooth([P(*p) for p in road])
            s.path(d, stroke="#EEDDBA", sw=12, name="main road casing")
            s.path(d, stroke="#FBEBCB", sw=8, name="main road")
        for name, fx, fy in areas:
            px, py = P(fx, fy)
            s.text(px, py, name.upper(), 12.5, 700, "#98A0B0", anchor="middle", spacing=1.4)
        s.raw("</g>")
        s.rect(x, y, w, h, fill="none", rx=rx, stroke=LINE, name="map frame")

    def P(self, fx, fy):
        if self.flip:
            fx = 1 - fx
        return self.x + fx * self.w, self.y + fy * self.h


def _cluster(s, x, y, n, col=BRAND):
    r = 15 + min(n, 400) ** 0.5 * 0.8
    s.circle(x, y, r + 7, fill=col, op=0.16)
    s.circle(x, y, r, fill=col, stroke="#FFFFFF", sw=2.5)
    s.text(x, y + 5, f"{n:,}", 14, 700, "#FFFFFF", anchor="middle")


def _stop(s, x, y, n, col):
    s.circle(x, y, 14, fill=col, stroke="#FFFFFF", sw=3)
    s.text(x, y + 5, str(n), 13, 700, "#FFFFFF", anchor="middle")


def _person_dot(s, x, y, ini, col):
    s.circle(x, y, 27, fill=col, op=0.18)
    s.circle(x, y, 20, fill=col, stroke="#FFFFFF", sw=3)
    s.text(x, y + 5, ini, 13, 700, "#FFFFFF", anchor="middle")


def _gps_pin(s, x, y, col=BRAND, acc=34):
    s.circle(x, y, acc, fill=col, op=0.12, stroke=col, sw=1)
    map_pin(s, x, y, col, size=1.5)


# ------------------------------------------------------------------ the console frame
def _frame(title, active, crumbs):
    s = SVG(W, H, title)
    s.soft = True
    s.rect(0, 0, W, H, fill=PAGE, name="page background")
    with s.g("sidebar"):
        s.rect(0, 0, SBW, H, fill=CARD, name="sidebar bg")
        s.line(SBW, 0, SBW, H, LINE)
        wordmark(s, 26, 56, 25)
        cw = chip(s, 26, 70, "Investments", BRAND, h=24, size=12, dot=True, name="industry")
        s.text(34 + cw, 87, "Alpha Asset Managers", 12.5, 400, MUTED)
        s.link(26, 66, cw, 30, "i00")
        y = 130
        for group, items in NAV:
            s.text(28, y, group, 12, 700, FAINT, spacing=1.4, name=f"nav group {group}")
            y += 14
            for label, icon, tgt in items:
                on = label == active
                if on:
                    s.rect(14, y, SBW - 28, 48, fill=tint(BRAND, 0.09), rx=12, shadow=False, name="active bg")
                    s.rect(14, y + 12, 4, 24, fill=BRAND, rx=2, name="active bar")
                s.icon(icon, 34, y + 13, 22, BRAND if on else MUTED, 2)
                s.text(68, y + 30, label, 16, 600 if on else 400, BRAND if on else INK2)
                s.link(14, y, SBW - 28, 48, tgt)
                y += 52
            y += 22
        ay = H - 196
        s.rect(16, ay, SBW - 32, 84, fill=tint(YELLOW, 0.14), rx=14, shadow=False, name="advisor app")
        s.rect(30, ay + 22, 40, 40, fill=YELLOW, rx=11, shadow=False)
        s.icon("phone", 40, ay + 32, 20, "#FFFFFF", 2)
        s.text(84, ay + 38, "Advisor app", 15.5, 700, INK)
        s.text(84, ay + 60, "Android · works offline →", 13, 600, YELLOW_D)
        s.link(16, ay, SBW - 32, 84, "i02")
        s.line(16, H - 92, SBW - 16, H - 92, LINE)
        s.circle(48, H - 46, 22, fill=YELLOW)
        s.text(48, H - 40.5, ADMIN[2], 15, 700, BRAND_D, anchor="middle")
        s.text(82, H - 51, ADMIN[0], 16, 600, INK)
        s.text(82, H - 28, ADMIN[1], 13.5, 400, MUTED)
        s.rect(SBW - 62, H - 68, 44, 44, fill="#FDECEC", rx=12, shadow=False, name="sign out")
        s.icon("logout", SBW - 51, H - 57, 22, RED, 2)
        s.link(SBW - 62, H - 68, 44, 44, "i00")
    with s.g("top bar"):
        s.rect(SBW, 0, W - SBW, TOPH, fill=CARD, name="top bar bg")
        s.line(SBW, TOPH, W, TOPH, LINE)
        x = CX0
        for i, c in enumerate(crumbs):
            last = i == len(crumbs) - 1
            x += s.text(x, 43, c, 15, 600 if last else 400, INK if last else MUTED)
            if not last:
                s.icon("chevright", x + 8, 29, 16, FAINT, 2)
                x += 32
        s.circle(W - 60, 36, 21, fill=YELLOW)
        s.text(W - 60, 41.5, ADMIN[2], 14, 700, BRAND_D, anchor="middle")
        s.circle(W - 116, 36, 21, fill=PAGE)
        s.icon("moon", W - 127, 25, 22, INK2, 2)
        s.link(W - 138, 14, 44, 44, "!theme")
        sx = W - 156 - 400
        s.rect(sx, 14, 400, 44, fill=PAGE, rx=12, stroke=LINE, shadow=False, name="search")
        s.icon("search", sx + 16, 26, 20, MUTED, 2)
        s.text(sx + 48, 41, "Search clients, accounts, users…", 14.5, 400, FAINT)
    return s


def _head(s, title, sub, actions=()):
    s.text(CX0, CY0 + 34, title, 30, 700, INK, name="page title")
    s.text(CX0, CY0 + 62, sub, 16, 400, MUTED, name="page subtitle", maxw=CW - 460)
    _actions(s, CY0 + 10, actions)
    return CY0 + 96


def _dialog(s, title, sub, w, h, close):
    """Dim the page under it and drop its hotspots: only the dialog answers."""
    s.links = []
    s.rect(0, 0, W, H, fill="#0B1220", op=0.45, name="dim")
    dx, dy = (W - w) / 2, (H - h) / 2
    s.rect(dx, dy, w, h, fill=CARD, rx=20, stroke=LINE, name="dialog")
    s.text(dx + 32, dy + 50, title, 23, 700, INK)
    s.text(dx + 32, dy + 78, sub, 15, 400, MUTED, maxw=w - 100)
    s.icon("x", dx + w - 54, dy + 28, 24, MUTED, 2)
    s.link(dx + w - 62, dy + 20, 40, 40, close)
    return dx, dy


def _dialog_footer(s, dx, dy, w, h, cancel, primary, target, icon="check"):
    s.line(dx, dy + h - 84, dx + w, dy + h - 84, LINE)
    bw = button(s, dx + w - 32, dy + h - 66, primary, "primary", icon=icon, h=48, size=15.5, anchor="end")
    s.link(dx + w - 32 - bw, dy + h - 66, bw, 48, target)
    cw = button(s, dx + w - 44 - bw, dy + h - 66, "Cancel", "outline", h=48, size=15.5, anchor="end")
    s.link(dx + w - 44 - bw - cw, dy + h - 66, cw, 48, cancel)


def _note(s, x, y, w, text, col=BRAND, icon="info", h=56):
    s.rect(x, y, w, h, fill=tint(col, 0.09), rx=12, shadow=False, name="note")
    s.icon(icon, x + 16, y + h / 2 - 10, 20, col, 2)
    two = tw(text, 14.5) > w - 70
    s.para(x + 48, y + h / 2 + (-4 if two else 5), text, w - 70, 14.5, 400, INK2, lh=20, max_lines=2)


# ------------------------------------------------------------------ the sign-in (every edition, 18 Dec 2026)
def _pin_shape(s, cx, cy, r, fill=BRAND, dot=YELLOW):
    t = cy + 1.8125 * r
    s.path(f"M{cx:.1f} {t:.1f} C{cx:.1f} {t:.1f} {cx - r:.1f} {cy + 0.8 * r:.1f} {cx - r:.1f} {cy:.1f} "
           f"A{r:.1f} {r:.1f} 0 1 1 {cx + r:.1f} {cy:.1f} C{cx + r:.1f} {cy + 0.8 * r:.1f} {cx:.1f} {t:.1f} "
           f"{cx:.1f} {t:.1f} Z", fill=fill, name="pin")
    s.circle(cx, cy, 0.41 * r, fill=dot)


def _light_hero(s, gid, x, y, w, h):
    """A light morning gradient (blue to warm). theme.py turns light stops dark, so dark mode gets its own look."""
    s.raw(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
          '<stop offset="0" stop-color="#E8F0FD"/><stop offset="0.55" stop-color="#F2F0FB"/>'
          '<stop offset="1" stop-color="#FDEBDA"/></linearGradient></defs>')
    s.rect(x, y, w, h, fill=f"url(#{gid})", name="hero")


# One sign-in per industry, its chip selected (18 Dec 2026, "how do I know I'm in Distribution or Lending"): the chips
# move between them, Sign in goes into that industry, and every industry signs out to its own. Lending is the one
# industry with two app roles, chosen after the code (m02c). Alpha's own sign-ins (no chips) are i00a and i00ab,
# shown only in alpha.html, where build.py gives them the keys i00 and i00b.
IND = {  # name, web sign-in, app sign-in, web home, app code screen, dashboard user, app user
    "lending": ("Lending", "w00", "m02", "w01", "m02b", "LU-0142", "sarah.namuli"),
    "distribution": ("Distribution", "d00", "d00b", "d01", "d00c", "grace.atim", "david.okello"),
    "ngo": ("NGO", "n00", "n00b", "n01", "n00c", "ruth.achieng", "grace.nakato"),
    "investments": ("Investments", "i00", "i00b", "i01", "i00c", "robert.katuntu", "eva.nalubega"),
}


def web_login(sel="lending", title=None):
    """Split screen: the field on the left (the pin sending signal, moments from the field as cards), a calm form on
    the right. sel=None is Alpha's own sign-in: no industry chips."""
    s = SVG(W, H, title or "00 Sign in")
    s.soft = True
    lw = 1040
    name, _w, app_key, home, _c, user, _a = IND[sel or "investments"]
    s.rect(0, 0, W, H, fill=CARD, name="page")
    _light_hero(s, "fsHero", 0, 0, lw, H)
    pcx, pcy = 560, 650
    with s.g("signal rings", opacity=0.55):
        for r in (130, 220, 315, 410, 510):
            s.circle(pcx, pcy, r, fill="none", stroke="#C4D4EC", sw=1.6)
    s.circle(pcx, pcy, 96, fill=BRAND, op=0.07)
    _pin_shape(s, pcx, pcy - 22, 46)
    with s.g("brand"):
        wordmark(s, 80, 104, 30)
        s.text(82, 136, ("for " + ORG) if sel is None else "Field Force · by Nexa AI", 15, 400, MUTED)
    with s.g("headline"):
        s.text(80, 252, "See the field.", 56, 800, INK)
        s.text(80, 320, "Grow every client.", 56, 800, YELLOW)
        s.text(80, 366, "Visits checked by GPS, a pipeline that fills itself, the whole team on one map.", 19, 400,
               INK2)

    def card(x, y, w, h, name_):
        s.rect(x, y, w, h, fill=CARD, rx=18, stroke=LINE, name=name_)

    with s.g("moment: check-in"):
        card(700, 470, 300, 88, "check-in card")
        s.circle(740, 514, 20, fill=PURPLE)
        s.text(740, 519, "EN", 13, 700, "#FFFFFF", anchor="middle")
        s.text(772, 508, "Eva checked in", 16, 700, INK)
        s.text(772, 531, "Bweyogerere · 8 m from the client", 13.5, 400, MUTED)
        s.circle(982, 490, 5, fill=GREEN)
    with s.g("moment: new investor"):
        card(140, 700, 316, 88, "investor card")
        s.rect(160, 722, 44, 44, fill=tint(YELLOW, 0.16), rx=12, shadow=False)
        s.icon("wallet", 171, 733, 22, YELLOW_D, 2)
        s.text(218, 738, "New investor", 16, 700, INK)
        s.text(218, 761, "Alpha Income Fund · AIF-20431", 13.5, 400, MUTED)
    with s.g("moment: today"):
        card(640, 800, 290, 116, "today card")
        s.text(662, 832, "APPOINTMENTS TODAY", 12, 700, MUTED, spacing=0.8)
        s.text(662, 880, "128", 38, 800, INK)
        for i, h in enumerate([18, 26, 22, 34, 30, 42, 50]):
            s.rect(780 + i * 18, 900 - h, 11, h, fill=YELLOW if i == 6 else TEAL, rx=3, op=1 if i == 6 else 0.55)
    with s.g("promises"):
        for i, t_ in enumerate(["Works offline", "GPS-checked visits", "Audit trail on every change"]):
            x = 80 + i * 250
            s.icon("check", x, H - 92, 20, TEAL, 2.6)
            s.text(x + 28, H - 76, t_, 15.5, 600, INK2)
    with s.g("theme switch"):
        s.circle(W - 72, 72, 22, fill=PAGE)
        s.icon("moon", W - 83, 61, 22, INK2, 2)
    s.link(W - 96, 48, 48, 48, "!theme")
    fx, fw = lw + 160, 560
    top = 150 if sel else 250
    if sel:
        with s.g("industry"):
            s.text(fx, top + 6, "DEMO · INDUSTRY", 12, 700, FAINT, spacing=0.8)
            x = fx
            for key, (nm, wkey, *_r) in IND.items():
                on = key == sel
                w = tw(nm, 14.5, 600) + 36
                s.rect(x, top + 20, w, 40, fill=BRAND if on else tint(BRAND, 0.07), rx=20,
                       stroke=None if on else tint(BRAND, 0.35), shadow=False)
                s.text(x + w / 2, top + 45, nm, 14.5, 600, "#FFFFFF" if on else BRAND, anchor="middle")
                s.link(x, top + 20, w, 40, None if on else wkey)
                x += w + 10
        top += 110
    with s.g("form"):
        s.text(fx, top + 10, "Sign in" if sel is None else f"Sign in to {name}", 40, 800, INK)
        s.text(fx, top + 48, "Welcome back. Use your work account.", 17, 400, MUTED)
        y = top + 90
        field(s, fx, y, fw, "Work email or staff ID", user, h=54, icon="user", size=15.5)
        field(s, fx, y + 100, fw, "Password", "••••••••••••", h=54, icon="lock", suffix="Show", size=15.5)
        checkbox(s, fx, y + 194, True, size=20)
        s.text(fx + 30, y + 210, "Keep me signed in on this computer", 15, 400, INK2)
        s.text(fx + fw, y + 210, "Forgot password?", 15, 600, BRAND, anchor="end")
        button(s, fx, y + 246, "Sign in", "primary", icon="arrowright", w=fw, h=56, size=17)
        s.link(fx, y + 246, fw, 56, home)
        s.line(fx, y + 340, fx + fw / 2 - 30, y + 340, LINE)
        s.line(fx + fw / 2 + 30, y + 340, fx + fw, y + 340, LINE)
        s.text(fx + fw / 2, y + 345, "or", 14, 400, MUTED, anchor="middle")
        hw = (fw - 12) / 2
        button(s, fx, y + 368, "Microsoft", "outline", icon="grid", w=hw, h=52, size=15.5)
        button(s, fx + hw + 12, y + 368, "Google", "outline", icon="globe", w=hw, h=52, size=15.5)
        s.link(fx, y + 368, fw, 52, home)
        s.icon("shield", fx, y + 450, 20, GREEN_D, 2)
        s.text(fx + 28, y + 466, "Protected by two-step verification", 14.5, 400, MUTED)
        who = "Financial Advisors" if sel in (None, "investments") else "In the field"
        s.text(fx, y + 530, f"{who}? Open the Android app →", 15.5, 600, BRAND)
        s.link(fx, y + 508, 380, 32, "i00ab" if sel is None else app_key)
    s.text(lw + (W - lw) / 2, H - 36, "FieldSense AI by Nexa AI · sample data", 13, 400, FAINT, anchor="middle")
    return s


def phone_login(sel="lending", title=None):
    s = phone(title or "M2 Sign in", bg=BG, time="08:02")
    name, _w, app_key, _h, code_key, _u, user = IND[sel or "investments"]
    _light_hero(s, "fsPh", 0, 0, MW, 330)
    with s.g("signal rings", opacity=0.6):
        for r in (60, 104, 150):
            s.circle(MW / 2, 160, r, fill="none", stroke="#C4D4EC", sw=1.4)
    s.circle(MW / 2, 160, 44, fill=BRAND, op=0.07)
    _pin_shape(s, MW / 2, 146, 23)
    status_bar(s, dark=False, time="08:02")
    wordmark(s, MW / 2, 254, 23, anchor="middle", mark=False)
    s.text(MW / 2, 280, "See the field. Grow every client.", 14, 400, INK2, anchor="middle")
    s.rect(0, 300, MW, MH - 300, fill=CARD, rx=28, name="sheet")
    y = 330
    if sel:
        s.text(PAD, y, "DEMO · INDUSTRY", 11.5, 700, FAINT, spacing=0.8)
        w = (MW - 2 * PAD - 18) / 4
        for i, (key, (nm, _w2, akey, *_r)) in enumerate(IND.items()):
            on = key == sel
            x = PAD + i * (w + 6)
            s.rect(x, y + 10, w, 34, fill=BRAND if on else tint(BRAND, 0.07), rx=17,
                   stroke=None if on else tint(BRAND, 0.35), shadow=False)
            s.text(x + w / 2, y + 32, nm, 11.5, 600, "#FFFFFF" if on else BRAND, anchor="middle")
            s.link(x, y + 10, w, 34, None if on else akey)
        y += 74
    else:
        y += 20
    s.text(PAD, y, "Sign in" if sel is None else f"Sign in to {name}", 22, 800, INK)
    s.text(PAD, y + 24, "Works offline after the first sign-in", 13.5, 400, MUTED)
    y += 40
    y += m_field(s, y, "Username, email or phone", user, icon="user") + 10
    y += m_field(s, y, "Password", "••••••••••", icon="lock", suffix="Show") + 18
    button(s, PAD, y, "Sign in", "primary", w=MW - 2 * PAD, h=50, size=16)
    s.link(PAD, y, MW - 2 * PAD, 50, code_key)
    y += 80
    s.icon("fingerprint", MW / 2 - 104, y - 15, 18, BRAND, 2)
    s.text(MW / 2 + 12, y, "Use your fingerprint next time", 13.5, 600, BRAND, anchor="middle")
    if sel is None:
        s.text(MW / 2, y + 44, "For " + ORG + "' " + ROLE_FIELD + "s", 13, 400, MUTED, anchor="middle")
    elif sel == "lending":
        s.text(MW / 2, y + 44, "After the code: Sales Agent or Relationship Officer", 12, 400, MUTED,
               anchor="middle")
    gesture(s)
    return s


def d00_sign_in():
    return web_login("distribution", "D0 Distribution: sign in")


def n00_sign_in():
    return web_login("ngo", "N0 NGO: sign in")


def d00b_sign_in():
    return phone_login("distribution", "D0b Distribution: app sign in")


def n00b_sign_in():
    return phone_login("ngo", "N0b NGO: app sign in")


def i00a_sign_in():
    return web_login(None, "I0 Investments: sign in")


def i00ab_sign_in():
    return phone_login(None, "I0b Investments: app sign in")


def d00c_code():
    from mobile import code_screen
    return code_screen("D0c Distribution: sign-in code", "d00b", "d02", "your sales manager")


def n00c_code():
    from mobile import code_screen
    return code_screen("N0c NGO: sign-in code", "n00b", "n02", "your programme manager")


def i00c_code():
    from mobile import code_screen
    return code_screen("I0c Investments: sign-in code", "i00b", "i02", "your manager")


def m02c_lending_role():
    """Lending is the one industry with two app roles. In real use the account decides the role; the demo asks here,
    after the sign-in code, so the sign-in itself only asks which industry (18 Dec 2026)."""
    s = phone("M2c Lending: sign in as", bg=BG, time="08:03")
    app_bar(s, "Lending", back="m02b", sub="Demo · who are you in the field?")
    s.text(PAD, 120, "Sign in as", 22, 800, INK)
    s.para(PAD, 146, "Lending has two roles on the app. In real use your account decides; here you choose.",
           MW - 2 * PAD, 13.5, 400, MUTED, lh=20)
    y = 200
    for ini, nm, role, what, col, tgt in [
            ("SN", "Sarah Namuli", "Sales Agent", "Finds prospects on her routes and turns them into leads", BRAND,
             "m03"),
            ("JB", "Joel Byaruhanga", "Relationship Officer", "Visits leads, completes KYC, takes loan applications",
             TEAL, "m20")]:
        s.rect(PAD, y, MW - 2 * PAD, 132, fill=CARD, rx=18, stroke=LINE)
        avatar(s, PAD + 36, y + 42, 22, ini, col)
        s.text(PAD + 70, y + 38, role, 16.5, 700, INK)
        s.text(PAD + 70, y + 58, nm, 13, 400, MUTED)
        s.icon("chevright", MW - PAD - 34, y + 30, 20, MUTED, 2)
        s.para(PAD + 18, y + 94, what, MW - 2 * PAD - 36, 13.5, 400, INK2, lh=19, max_lines=2)
        s.link(PAD, y, MW - 2 * PAD, 132, tgt)
        y += 148
    s.text(MW / 2, y + 20, "Distribution, NGO and Investments have one app role", 12.5, 400, MUTED, anchor="middle")
    s.text(MW / 2, y + 40, "each: they go straight in.", 12.5, 400, MUTED, anchor="middle")
    gesture(s)
    return s


def i00_sign_in():
    return web_login("investments", "I0 Investments: sign in")


def i00b_sign_in():
    return phone_login("investments", "I0b Investments: app sign in")


# ------------------------------------------------------------------ web: overview
def i01_overview():
    s = _frame("I1 Investments: overview", "Overview", ["Overview"])
    y = _head(s, "Overview", f"{ORG} · 24 Financial Advisors · December 2026 · sample data",
              [("Reports", "outline", "trendup", "i40"), ("Add client", "primary", "userplus", "i30")])
    kp = [("userplus", VIOLET, "Prospects", "1,284", "added this month · 31 a day", "12%", "i21"),
          ("file", TEAL, "Leads", "412", "first deposit paid · 32% of prospects", None, "i21"),
          ("usercheck", GREEN, "Investors", "318", "account opened · 77% of leads", "18%", "i21"),
          ("layers", PURPLE, "Additional accounts", "46", "investors who opened another", None, "i23"),
          ("wallet", GREEN_D, "Money placed", "UGX 3.2B", "first deposits this month", None, "i40")]
    gap = 20
    kw = (CW - gap * 4) / 5
    for i, k in enumerate(kp):
        _kpi(s, CX0 + i * (kw + gap), y, kw, 150, *k)
    # the pipeline and the map
    y2 = y + 170
    fw = 600
    _card(s, CX0, y2, fw, 340, "Client pipeline", "December · every advisor", "Open →", "i21")
    bx0, bmax = CX0 + 150, fw - 190
    for i, (lab, v, col, conv) in enumerate([("Prospects", 1284, VIOLET, None),
                                             ("Leads", 412, TEAL, "32% of prospects"),
                                             ("Investors", 318, GREEN, "77% of leads")]):
        ry = y2 + 88 + i * 70
        s.text(CX0 + 24, ry + 31, lab, 16, 600, INK2)
        bw = max(bmax * v / 1284, 70)
        s.rect(bx0, ry + 4, bw, 42, fill=col, rx=10)
        s.text(bx0 + 16, ry + 31, f"{v:,}", 17, 700, "#FFFFFF")
        if conv:
            s.text(bx0 + bw + 14, ry + 31, conv, 14.5, 600, MUTED)
    s.circle(CX0 + 30, y2 + 308, 5, fill=PURPLE)
    s.text(CX0 + 44, y2 + 313, "and 46 additional accounts from investors who opened another", 14.5, 400, INK2,
           maxw=fw - 64)
    mx, mw = CX0 + fw + 20, CW - fw - 20
    _card(s, mx, y2, mw, 340, "Where the team is today", "Clients met by area · each advisor's last check-in",
          "Open the field map →", "i20")
    m = CleanMap(s, mx + 20, y2 + 82, mw - 40, 238, areas=[("Nansana", 0.12, 0.14), ("Kira", 0.62, 0.10),
                                                          ("Ntinda", 0.47, 0.90), ("Mukono", 0.92, 0.40),
                                                          ("Entebbe", 0.10, 0.94)])
    for fx, fy, n in [(0.18, 0.36, 96), (0.55, 0.24, 301), (0.30, 0.66, 188), (0.80, 0.66, 173), (0.66, 0.50, 120)]:
        _cluster(s, *m.P(fx, fy), n)
    for (fx, fy), a in zip([(0.62, 0.36), (0.40, 0.48), (0.90, 0.72), (0.70, 0.16)], ADVISORS):
        _person_dot(s, *m.P(fx, fy), a[1], a[2])
    # by district and what needs attention
    y3 = y2 + 360
    h3 = H - 28 - y3
    dw = 900
    _card(s, CX0, y3, dw, h3, "Client pipeline by district", "Where each client stands today", "Reports →", "i40")
    lx = CX0 + dw - 24
    for lab, col in reversed([("Prospect", VIOLET), ("Lead", TEAL), ("Investor", GREEN)]):
        lx -= s.text(lx, y3 + 63, lab, 14, 400, INK2, anchor="end") + 10
        s.circle(lx - 6, y3 + 58, 6, fill=col)
        lx -= 32
    data = [("Wakiso", 372, 41, 141), ("Kampala", 298, 30, 112), ("Mukono", 121, 14, 40), ("Jinja", 52, 6, 15),
            ("Mbarara", 29, 3, 10)]
    bx0, bmax = CX0 + 140, dw - 140 - 110
    for i, (d, p, l_, inv) in enumerate(data):
        ry = y3 + 88 + i * 44
        s.text(CX0 + 24, ry + 21, d, 15.5, 600, INK2)
        x = bx0
        for v, col in ((inv, GREEN), (l_, TEAL), (p, VIOLET)):
            w = bmax * v / 554
            s.rect(x, ry + 3, max(w, 2), 26, fill=col, rx=4)
            x += w + 2
        s.text(x + 10, ry + 22, f"{p + l_ + inv:,}", 15.5, 700, INK)
    ax, aw = CX0 + dw + 20, CW - dw - 20
    _card(s, ax, y3, aw, h3, "Needs attention", "Checked every morning")
    for i, (t, sub, st, tgt) in enumerate([("Leads waiting for an account", "23 leads, application older than 14 days",
                                            "Overdue", "i23"),
                                           ("Appointments today", "41 across the team", "Due today", "i11"),
                                           ("Brian Ouma", "No visit for 6 days", "Silent", "i41"),
                                           ("Ritah Namata", "Invited, has not signed in yet", "Invited", "i27")]):
        ry = y3 + 82 + i * 60
        if i:
            s.line(ax + 24, ry - 6, ax + aw - 24, ry - 6, LINE)
        s.text(ax + 24, ry + 18, t, 16, 600, INK, maxw=aw - 190)
        s.text(ax + 24, ry + 40, sub, 14, 400, MUTED, maxw=aw - 190)
        _chip(s, ax + aw - 24, ry + 8, st, end=True)
        s.link(ax, ry - 6, aw, 60, tgt)
    return s


# ------------------------------------------------------------------ web: field map
ROUTES = [(0, [(0.10, 0.70), (0.20, 0.56), (0.31, 0.50), (0.38, 0.38), (0.47, 0.34)]),
          (1, [(0.56, 0.12), (0.61, 0.24), (0.69, 0.30), (0.76, 0.20)]),
          (2, [(0.68, 0.70), (0.77, 0.77), (0.86, 0.69), (0.92, 0.84)])]


def i20_field_map():
    s = _frame("I20 Investments: field map", "Field map", ["Field map"])
    y = _head(s, "Field map", "Where each Financial Advisor went today, in order · click a stop to see the client")
    x = CX0
    for lab, val in [("Date", "Today"), ("Advisor", "All 6"), ("Stage", "All stages"), ("Place", "Central › Wakiso")]:
        x += _pill(s, x, y, lab, val) + 10
    my = y + 64
    mh = H - 28 - my
    pw = 420
    mw = CW - pw - 20
    m = CleanMap(s, CX0, my, mw, mh, rx=16,
                 areas=[("Bweyogerere", 0.20, 0.40), ("Kira", 0.52, 0.52), ("Ntinda", 0.62, 0.44),
                        ("Seeta", 0.84, 0.60), ("Namanve", 0.60, 0.90), ("Najjera", 0.88, 0.10),
                        ("Kyaliwajjala", 0.16, 0.86)])
    for ai, pts in ROUTES:
        col = ADVISORS[ai][2]
        xy = [m.P(*p) for p in pts]
        s.path("M" + _pts(xy), stroke=col, sw=4, sop=0.85, name=f"route {ADVISORS[ai][0]}")
        for j, (px, py) in enumerate(xy):
            _stop(s, px, py, j + 1, col)
        px, py = xy[-1]
        _person_dot(s, px + 30, py - 30, ADVISORS[ai][1], col)
    with s.g("stop card"):
        px, py = m.P(0.38, 0.38)
        bx, by_ = px + 28, py + 24
        s.rect(bx, by_, 360, 172, fill=CARD, rx=14, stroke=LINE)
        s.text(bx + 20, by_ + 34, "Stop 4 · Sarah Nambi", 17, 700, INK)
        _chip(s, bx + 340, by_ + 16, "Lead", end=True)
        s.text(bx + 20, by_ + 62, "Eva Nalubega · 10:42 am · 38 minutes", 14.5, 400, INK2)
        s.text(bx + 20, by_ + 86, "GPS checked · 8 m from her saved point", 14.5, 600, GREEN_D)
        s.text(bx + 20, by_ + 110, "Kirinya · Bweyogerere · Kira · Kyadondo", 14.5, 400, MUTED)
        s.text(bx + 20, by_ + 148, "Open the client →", 15, 600, BRAND)
        s.link(bx, by_, 360, 172, "i22")
    with s.g("legend"):
        lx, ly = CX0 + 20, my + mh - 176
        s.rect(lx, ly, 320, 156, fill=CARD, rx=14, stroke=LINE)
        s.text(lx + 20, ly + 32, "Today's routes", 15.5, 700, INK)
        for i, (ai, pts) in enumerate(ROUTES):
            a = ADVISORS[ai]
            yy = ly + 62 + i * 30
            s.line(lx + 20, yy - 5, lx + 50, yy - 5, a[2], sw=4, cap="round")
            s.text(lx + 62, yy, a[0], 14.5, 400, INK2)
            s.text(lx + 300, yy, f"{len(pts)} stops", 14, 600, MUTED, anchor="end")
    px_ = CX0 + mw + 20
    _card(s, px_, my, pw, mh, "Advisors today", "Visits today · last check-in")
    for i, a in enumerate(ADVISORS):
        ry = my + 84 + i * 92
        if i:
            s.line(px_ + 24, ry, px_ + pw - 24, ry, LINE)
        s.rect(px_ + 24, ry + 24, 4, 44, fill=a[2], rx=2)
        avatar(s, px_ + 62, ry + 46, 22, a[1], a[2])
        s.text(px_ + 96, ry + 41, a[0], 16, 600, INK, maxw=230)
        s.text(px_ + 96, ry + 64, a[11], 14, 400, RED if a[12] == 0 else MUTED, maxw=250)
        s.text(px_ + pw - 24, ry + 54, str(a[12]), 22, 800, RED if a[12] == 0 else INK, anchor="end")
        s.link(px_, ry, pw, 92, "i41")
    return s


# ------------------------------------------------------------------ web: the client pipeline
PIPE_ROWS = [
    (("person", "Sarah Nambi", "0772 551 204", "SN", TEAL), ("chip", "Lead"), "Eva Nalubega",
     ("two", "Kirinya · Bweyogerere", "Kira · Kyadondo · Wakiso"), "Thu 20 Dec, 10:00 am",
     ("two", "APP-77310", "Alpha Income Fund · waiting")),
    (("person", "John Ssemakula", "0701 234 567", "JS", VIOLET), ("chip", "Prospect"), "Betty Akello",
     ("two", "Ntinda II · Ntinda", "Nakawa · Kampala"), "Today, 4:00 pm", "None yet"),
    (("person", "Paul Kintu", "0752 310 088", "PK", GREEN), ("chip", "Investor"), "Eva Nalubega",
     ("two", "Kyaliwajjala · Kira", "Kyadondo · Wakiso"), "Fri 21 Dec, 11:00 am",
     ("two", "ADF-00912", "and APP-77355, additional")),
    (("person", "Grace Atuhaire", "0782 455 019", "GA", GREEN), ("chip", "Investor"), "Victory Ainembabazi",
     ("two", "Seeta · Goma", "Mukono"), "None", ("two", "ADF-00977, AIF-20431", "2 accounts")),
    (("person", "Ivan Mutebi", "0706 118 342", "IM", VIOLET), ("chip", "Prospect"), "Juliet Atim",
     ("two", "Najjera I · Kira", "Kyadondo · Wakiso"), "Fri 21 Dec, 9:00 am", "None yet"),
    (("person", "Halima Nakato", "0774 902 615", "HN", TEAL), ("chip", "Lead"), "Victory Ainembabazi",
     ("two", "Namanve · Goma", "Mukono"), "Mon 24 Dec, 2:00 pm", ("two", "APP-77298", "Alpha Income Fund · waiting")),
    (("person", "Kintu Holdings Ltd", "0414 250 300", "KH", GREEN), ("chip", "Investor"), "Betty Akello",
     ("two", "Ntinda · Nakawa", "Kampala"), "None", ("two", "SMA-00317", "Separately managed")),
]


def _pipeline(title):
    s = _frame(title, "Client pipeline", ["Client pipeline"])
    y = _head(s, "Client pipeline", "Everyone your Financial Advisors have met, from prospect to investor · newest "
                                    "first", [("Add client", "primary", "userplus", "i30")])
    _tabs(s, CX0, y, [("All  1,284", None), ("Prospects  872", None), ("Leads  94", None), ("Investors  318", None)])
    _pills_right(s, y, [("Advisor", "All", None), ("Place", "All places", "i21b"), ("Added", "This month", None)])
    ty = y + 64
    s.rect(CX0, ty, CW, H - 28 - ty, fill=CARD, rx=16, stroke=LINE, name="table card")
    _table(s, CX0, ty + 12, CW, [("CLIENT", 300, "start"), ("STAGE", 150, "start"), ("ADVISOR", 220, "start"),
                                 ("PLACE", 320, "start"), ("NEXT APPOINTMENT", 230, "start"),
                                 ("ACCOUNTS", 280, "start")], PIPE_ROWS, row_h=100,
           links=["i22", "i19", "i24"])
    return s, y


def i21_pipeline():
    return _pipeline("I21 Investments: client pipeline")[0]


def _place_picker(s, x, y, back):
    """The place filter: one level under the other, from the top down."""
    w, h = 560, 600
    s.rect(x, y, w, h, fill=CARD, rx=16, stroke=LINE, name="place picker")
    s.text(x + 24, y + 40, "Place", 19, 700, INK)
    s.text(x + 24, y + 64, "Pick from the top down; a level with one choice fills itself", 14, 400, MUTED)
    vals = ["Central", "Wakiso", "Kyadondo", "Kira", "All parishes", "All villages"]
    cw = (w - 48 - 16) / 2
    for i, (lab, val) in enumerate(zip(LEVELS, vals)):
        fx = x + 24 + (i % 2) * (cw + 16)
        fy = y + 88 + (i // 2) * 80
        field(s, fx, fy, cw, lab, val, h=48, dropdown=True, placeholder=val.startswith("All"), size=15)
    _note(s, x + 24, y + 340, w - 48, "Clients with no place saved show under 'No place' in reports.")
    s.line(x, y + h - 84, x + w, y + h - 84, LINE)
    bw = button(s, x + w - 24, y + h - 66, "Apply", "primary", icon="check", h=48, size=15.5, anchor="end")
    s.link(x + w - 24 - bw, y + h - 66, bw, 48, back)
    cw2 = button(s, x + w - 36 - bw, y + h - 66, "Clear", "outline", h=48, size=15.5, anchor="end")
    s.link(x + w - 36 - bw - cw2, y + h - 66, cw2, 48, back)


def i21b_pipeline_place():
    s, y = _pipeline("I21b Investments: client pipeline, filter by place")
    _place_picker(s, CX1 - 560, y + 52, "i21")
    return s


# ------------------------------------------------------------------ web: a client
SARAH = dict(
    key="I22", name="Sarah Nambi", ini="SN", stage="Lead", phone="0772 551 204", added="2 Dec by Eva Nalubega",
    advisor="Eva Nalubega", place=["Central", "Wakiso", "Kyadondo", "Kira", "Bweyogerere", "Kirinya"],
    gps="0.3398, 32.6421", acc="±6 m", saved="2 Dec", extra=[("Goal", "School fees in 2030")],
    steps=[("Prospect", "2 Dec · met at her shop", True), ("Lead", "12 Dec · APP-77310 · UGX 100,000 paid", True),
           ("Investor", "Waiting for Alpha's account number", False)],
    accounts=[("Alpha Income Fund", "First account · APP-77310 · UGX 100,000", "Application")],
    appts=[("Thu 20 Dec, 10:00 am", "Bring her account number · her shop", "Planned"),
           ("12 Dec, 10:42 am", "Opened her account with her on Alpha's site", "Done"),
           ("5 Dec, 4:00 pm", "Showed the calculator: UGX 28.4M in 5 years", "Done")],
    history=[("12 Dec, 10:58 am", "Eva Nalubega", "Made a lead: Alpha Income Fund, APP-77310, UGX 100,000 paid"),
             ("12 Dec, 10:42 am", "Eva Nalubega", "Checked in at the client · 8 m from her saved point"),
             ("5 Dec, 4:20 pm", "Eva Nalubega", "Shared the calculator: UGX 2,000,000 + 300,000 a month"),
             ("2 Dec, 11:15 am", "Eva Nalubega", "Added the prospect · GPS 0.3398, 32.6421 · Kirinya")],
    actions=[("Edit", "outline", "edit", "i34"), ("Record account number", "primary", "wallet", "i32")])
JOHN = dict(
    key="I19", name="John Ssemakula", ini="JS", stage="Prospect", phone="0701 234 567",
    added="11 Dec by Betty Akello", advisor="Betty Akello",
    place=["Central", "Kampala", "Nakawa", "Nakawa", "Ntinda", "Ntinda II"], gps="0.3542, 32.6143", acc="±5 m",
    saved="11 Dec", extra=[("Interested in", "Alpha Income Fund")],
    steps=[("Prospect", "11 Dec · met at his shop", True), ("Lead", "Not yet", False), ("Investor", "Not yet", False)],
    accounts=[],
    appts=[("Today, 4:00 pm", "Open his account with him · his shop", "Planned"),
           ("11 Dec, 3:05 pm", "First meeting · left a brochure", "Done")],
    history=[("11 Dec, 3:05 pm", "Betty Akello", "Added the prospect · GPS 0.3542, 32.6143 · Ntinda II"),
             ("11 Dec, 3:07 pm", "Betty Akello", "Set an appointment: today, 4:00 pm")],
    actions=[("Edit", "outline", "edit", "i35"), ("Make lead", "primary", "usercheck", "i31")])
PAUL = dict(
    key="I24", name="Paul Kintu", ini="PK", stage="Investor", phone="0752 310 088", added="28 Nov by Eva Nalubega",
    advisor="Eva Nalubega", place=["Central", "Wakiso", "Kyadondo", "Kira", "Kira", "Kyaliwajjala"],
    gps="0.3721, 32.6358", acc="±4 m", saved="28 Nov", extra=[("Goal", "Savings in dollars")],
    steps=[("Prospect", "28 Nov · met at his office", True), ("Lead", "2 Dec · APP-77120", True),
           ("Investor", "9 Dec · ADF-00912", True)],
    accounts=[("Alpha Dollar Fund", "First account · ADF-00912 · USD 2,500", "Opened"),
              ("Alpha Income Fund", "Additional account · APP-77355 · UGX 500,000", "Application")],
    appts=[("Fri 21 Dec, 11:00 am", "Bring the Income Fund account number", "Planned"),
           ("18 Dec, 10:40 am", "Opened an Alpha Income Fund account too", "Done"),
           ("9 Dec, 2:00 pm", "Dollar Fund account opened", "Done")],
    history=[("18 Dec, 10:58 am", "Eva Nalubega", "Additional account: Alpha Income Fund, APP-77355, UGX 500,000"),
             ("9 Dec, 2:10 pm", "Eva Nalubega", "Recorded the account number ADF-00912: now an investor"),
             ("2 Dec, 9:30 am", "Eva Nalubega", "Made a lead: Alpha Dollar Fund, APP-77120, USD 2,500"),
             ("28 Nov, 4:15 pm", "Eva Nalubega", "Added the prospect · GPS 0.3721, 32.6358")],
    actions=[("Edit", "outline", "edit", "i36"), ("Open another account", "primary", "plus", "i33")])


def _client_web(c):
    s = _frame(f"{c['key']} Investments: {c['name']}", "Client pipeline", ["Client pipeline", c["name"]])
    y = CY0
    avatar(s, CX0 + 34, y + 40, 34, c["ini"], STAGE_COL[c["stage"]])
    nw = s.text(CX0 + 84, y + 38, c["name"], 30, 700, INK)
    _chip(s, CX0 + 100 + nw, y + 16, c["stage"])
    s.text(CX0 + 84, y + 68, f"{c['phone']} · added {c['added']}", 15.5, 400, MUTED)
    _actions(s, y + 14, c["actions"])
    # the stages
    y = CY0 + 100
    s.rect(CX0, y, CW, 112, fill=CARD, rx=16, stroke=LINE, name="stages")
    sw = (CW - 48) / 3
    for i, (st, sub, done) in enumerate(c["steps"]):
        sx = CX0 + 24 + i * sw
        col = STAGE_COL[st]
        if i < 2:
            s.line(sx + 44, y + 34, sx + sw - 8, y + 34, col if c["steps"][i + 1][2] else LINE2, sw=3)
        s.circle(sx + 18, y + 34, 17, fill=col if done else CARD, stroke=col, sw=2.5)
        s.icon("check" if done else "clock", sx + 8, y + 24, 20, "#FFFFFF" if done else col, 2.6 if done else 2)
        s.text(sx, y + 78, st, 16.5, 700, INK if done else MUTED)
        s.text(sx, y + 99, sub, 14, 400, MUTED, maxw=sw - 24)
    # details, location, accounts
    y += 132
    h = 400
    dw, lw = 500, 560
    aw = CW - dw - lw - 40
    _card(s, CX0, y, dw, h, "Details")
    rows = [("Phone", c["phone"]), ("Advisor", c["advisor"])] + c["extra"] + list(zip(LEVELS, c["place"]))
    for i, (k, v) in enumerate(rows):
        ry = y + 66 + i * 33
        s.text(CX0 + 24, ry + 20, k, 14.5, 400, MUTED)
        s.text(CX0 + dw - 24, ry + 20, v, 15, 600, INK, anchor="end", maxw=dw * 0.55)
    lx = CX0 + dw + 20
    _card(s, lx, y, lw, h, "Location", f"GPS {c['acc']} · saved {c['saved']} by {c['advisor']}")
    m = CleanMap(s, lx + 20, y + 80, lw - 40, h - 140, lake=False,
                 areas=[(c["place"][5], 0.26, 0.20), (c["place"][3], 0.76, 0.86)])
    _gps_pin(s, *m.P(0.52, 0.56), col=STAGE_COL[c["stage"]])
    s.text(lx + 24, y + h - 24, c["gps"], 15, 600, INK)
    s.text(lx + lw - 24, y + h - 24, "Open in Google Maps ↗", 15, 600, BRAND, anchor="end")
    ax = lx + lw + 20
    n_open = sum(1 for a in c["accounts"] if a[2] == "Opened")
    sub = (f"{len(c['accounts'])} account{'s' if len(c['accounts']) != 1 else ''} · {n_open} opened"
           if c["accounts"] else "No account yet")
    _card(s, ax, y, aw, h, "Accounts at Alpha", sub)
    if not c["accounts"]:
        s.para(ax + 24, y + 104, "Make them a lead once they have opened an account on Alpha's site and paid the "
                                 "first deposit.", aw - 48, 15, 400, INK2, lh=22)
    for i, (prod, line, st) in enumerate(c["accounts"]):
        ry = y + 84 + i * 92
        col = STATUS_COL[st]
        s.rect(ax + 24, ry, aw - 48, 80, fill=tint(col, 0.06), rx=12, shadow=False)
        s.icon("wallet", ax + 40, ry + 16, 22, col, 2)
        s.text(ax + 74, ry + 33, prod, 16, 700, INK, maxw=aw - 230)
        s.text(ax + 74, ry + 58, line, 13.5, 400, MUTED, maxw=aw - 110)
        _chip(s, ax + aw - 38, ry + 12, st, end=True)
    if c["stage"] == "Investor":
        s.text(ax + 24, y + h - 28, "+ Open another account", 15.5, 600, BRAND)
        s.link(ax + 16, y + h - 52, 240, 36, "i33")
    # appointments and history
    y += h + 20
    h = H - 28 - y
    pw = 620
    _card(s, CX0, y, pw, h, "Appointments", "In the advisor's calendar")
    for i, (t, what, st) in enumerate(c["appts"]):
        ry = y + 80 + i * 64
        if i:
            s.line(CX0 + 24, ry - 8, CX0 + pw - 24, ry - 8, LINE)
        s.text(CX0 + 24, ry + 16, t, 16, 600, INK)
        s.text(CX0 + 24, ry + 38, what, 14, 400, MUTED, maxw=pw - 170)
        _chip(s, CX0 + pw - 24, ry + 6, st, end=True)
    hx, hw = CX0 + pw + 20, CW - pw - 20
    _card(s, hx, y, hw, h, "History", "Every change, as the audit trail keeps it", "Audit trail →", "i29")
    for i, (t, who, what) in enumerate(c["history"]):
        ry = y + 92 + i * 44
        s.circle(hx + 30, ry - 5, 5, fill=BRAND)
        s.text(hx + 46, ry, t, 14.5, 600, INK)
        s.text(hx + 220, ry, who, 14.5, 600, INK2)
        s.text(hx + 380, ry, what, 14.5, 400, INK2, maxw=hw - 404)
    return s


def i22_sarah():
    return _client_web(SARAH)


def i19_john():
    return _client_web(JOHN)


def i24_paul():
    return _client_web(PAUL)


def _product_grid(s, x, y, w, on, has=()):
    cw = (w - 16) / 2
    for i, (nm, note) in enumerate(PRODUCTS):
        px = x + (i % 2) * (cw + 16)
        py = y + (i // 2) * 76
        sel, taken = nm == on, nm in has
        s.rect(px, py, cw, 66, fill=tint(BRAND, 0.05) if sel else CARD, rx=12, stroke=BRAND if sel else LINE,
               sw=1.5 if sel else 1, shadow=False)
        radio(s, px + 24, py + 33, on=sel)
        s.text(px + 46, py + 29, nm, 15.5, 600, FAINT if taken else INK, maxw=cw - 60)
        s.text(px + 46, py + 50, "Already has it" if taken else note, 13, 400, MUTED, maxw=cw - 60)
    return y + 152


def i31_make_lead():
    s = _client_web(JOHN)
    s.title = "I31 Investments: make John Ssemakula a lead"
    w, h = 760, 650
    dx, dy = _dialog(s, "Make lead", "John Ssemakula opened an account on Alpha's site and paid the first deposit",
                     w, h, "i19")
    x, fw = dx + 32, w - 64
    _note(s, x, dy + 104, fw, "Record what Alpha's site showed: the product, the deposit paid and the application "
                              "number.", TEAL)
    s.text(x, dy + 194, "Product", 15, 600, INK2)
    y = _product_grid(s, x, dy + 208, fw, "Alpha Income Fund")
    hw = (fw - 16) / 2
    field(s, x, y + 12, hw, "First deposit paid", "UGX 100,000", h=48, required=True, size=15.5, icon="wallet")
    field(s, x + hw + 16, y + 12, hw, "Paid on", "18 Dec 2026", h=48, required=True, size=15.5, icon="calendar")
    field(s, x, y + 94, hw, "Alpha application number", "APP-77352", h=48, required=True, size=15.5, icon="file")
    field(s, x + hw + 16, y + 94, hw, "Advisor", "Betty Akello", h=48, dropdown=True, size=15.5, icon="user")
    _dialog_footer(s, dx, dy, w, h, "i19", "Save as lead", "i21")
    return s


def i32_account_number():
    s = _client_web(SARAH)
    s.title = "I32 Investments: record Sarah Nambi's account number"
    w, h = 720, 560
    dx, dy = _dialog(s, "Record account number", "Alpha opened the account: Sarah Nambi becomes an investor", w, h,
                     "i22")
    x, fw = dx + 32, w - 64
    s.rect(x, dy + 104, fw, 74, fill=tint(AMBER, 0.08), rx=12, shadow=False)
    s.icon("file", x + 18, dy + 130, 22, AMBER, 2)
    s.text(x + 54, dy + 134, "Alpha Income Fund · APP-77310", 16, 700, INK)
    s.text(x + 54, dy + 158, "Applied 12 Dec · first deposit UGX 100,000", 14, 400, MUTED)
    hw = (fw - 16) / 2
    field(s, x, dy + 200, hw, "Account number", "AIF-20418", h=48, required=True, size=15.5, icon="wallet")
    field(s, x + hw + 16, dy + 200, hw, "Opened on", "18 Dec 2026", h=48, required=True, size=15.5, icon="calendar")
    field(s, x, dy + 282, hw, "Monthly plan (optional)", "UGX 300,000", h=48, size=15.5, icon="coins")
    field(s, x + hw + 16, dy + 282, hw, "Note (optional)", "Statement by email", h=48, size=15.5, icon="edit")
    _note(s, x, dy + 372, fw, "Saving makes Sarah an investor. Her history keeps who did it and when.", GREEN,
          "usercheck", h=52)
    _dialog_footer(s, dx, dy, w, h, "i22", "Save", "i21")
    return s


def i33_another_account():
    s = _client_web(PAUL)
    s.title = "I33 Investments: Paul Kintu opens another account"
    w, h = 760, 650
    dx, dy = _dialog(s, "Open another account", "An additional account for Paul Kintu, an investor already", w, h,
                     "i24")
    x, fw = dx + 32, w - 64
    _note(s, x, dy + 104, fw, "Paul has the Alpha Dollar Fund (ADF-00912). Record the new one the same way: "
                              "application number now, account number when Alpha opens it.", PURPLE, "layers")
    s.text(x, dy + 194, "Product", 15, 600, INK2)
    y = _product_grid(s, x, dy + 208, fw, "Alpha Income Fund", has=("Alpha Dollar Fund",))
    hw = (fw - 16) / 2
    field(s, x, y + 12, hw, "First deposit paid", "UGX 500,000", h=48, required=True, size=15.5, icon="wallet")
    field(s, x + hw + 16, y + 12, hw, "Paid on", "18 Dec 2026", h=48, required=True, size=15.5, icon="calendar")
    field(s, x, y + 94, hw, "Alpha application number", "APP-77355", h=48, required=True, size=15.5, icon="file")
    field(s, x + hw + 16, y + 94, hw, "Advisor", "Eva Nalubega", h=48, dropdown=True, size=15.5, icon="user")
    _dialog_footer(s, dx, dy, w, h, "i24", "Save additional account", "i24")
    return s


# ------------------------------------------------------------------ web: add or edit a client
def _client_form(key, title, c=None, cancel="i21", save="i19"):
    crumbs = ["Client pipeline", c["name"], "Edit"] if c else ["Client pipeline", "Add client"]
    s = _frame(f"{key} Investments: {title}", "Client pipeline", crumbs)
    sub = ("Changes are kept in the audit trail with who made them" if c else
           "A new client starts as a Prospect. Name, phone and the GPS point are needed; the place is optional.")
    y = _head(s, title, sub, [("Cancel", "outline", None, cancel),
                              ("Save changes" if c else "Save client", "primary", "check", save)])
    lw = 760
    rx, rw = CX0 + lw + 20, CW - lw - 20
    v = c or dict(name="John Ssemakula", phone="0701 234 567", advisor="Betty Akello",
                  place=["Central", "Kampala", "Nakawa", "Nakawa", "Ntinda", "Ntinda II"], gps="0.3542, 32.6143")
    # 1 the person
    _card(s, CX0, y, lw, 344, "1   The person")
    hw = (lw - 48 - 20) / 2
    field(s, CX0 + 24, y + 70, hw, "Full name", v["name"], h=48, required=True, size=15.5, icon="user")
    field(s, CX0 + 44 + hw, y + 70, hw, "Phone", v["phone"], h=48, required=True, size=15.5, icon="phone")
    field(s, CX0 + 24, y + 152, hw, "Interested in", "Alpha Income Fund", h=48, dropdown=True, size=15.5)
    field(s, CX0 + 44 + hw, y + 152, hw, "Advisor", v["advisor"], h=48, dropdown=True, required=True, size=15.5)
    field(s, CX0 + 24, y + 234, lw - 48, "Note (optional)", "Owns a hardware shop; prefers evenings", h=48,
          size=15.5, icon="edit")
    # 2 where
    _card(s, rx, y, rw, H - 28 - y, "2   Where")
    m = CleanMap(s, rx + 24, y + 64, rw - 48, 300, lake=False,
                 areas=[(v["place"][5], 0.30, 0.22), (v["place"][4], 0.74, 0.84)])
    _gps_pin(s, *m.P(0.52, 0.55), col=VIOLET)
    s.rect(rx + 40, y + 316, 300, 34, fill=CARD, rx=10, stroke=LINE, shadow=False)
    s.icon("crosshair", rx + 52, y + 323, 20, BRAND, 2)
    s.text(rx + 80, y + 338, "Drag the pin, or type the GPS point", 13.5, 600, INK2)
    lat, lng = v["gps"].split(", ")
    hw2 = (rw - 48 - 20) / 2
    field(s, rx + 24, y + 380, hw2, "Latitude", lat, h=48, required=True, size=15.5)
    field(s, rx + 44 + hw2, y + 380, hw2, "Longitude", lng, h=48, required=True, size=15.5)
    s.text(rx + 24, y + 486, "Place", 16, 700, INK)
    s.text(rx + 80, y + 486, "optional, for reports and the map; pick from the top down", 14, 400, MUTED)
    for i, (lab, val) in enumerate(zip(LEVELS, v["place"])):
        fx = rx + 24 + (i % 2) * (hw2 + 20)
        fy = y + 504 + (i // 2) * 80
        field(s, fx, fy, hw2, lab, val, h=48, dropdown=True, size=15.5)
    # 3 next appointment (new) or the stage (edit)
    y3 = y + 364
    _card(s, CX0, y3, lw, H - 28 - y3, "3   Stage" if c else "3   Next appointment")
    if c:
        _chip(s, CX0 + 24, y3 + 66, c["stage"], h=32, size=15)
        s.para(CX0 + 24, y3 + 134, "The stage moves with the work, not by editing: Make lead records Alpha's "
                                   "application number; Record account number makes an investor; an investor can "
                                   "open another account.", lw - 48, 15.5, 400, INK2, lh=24)
        lab, kind, icon, tgt = c["actions"][1]
        bw = button(s, CX0 + 24, y3 + 228, lab, "soft", icon=icon, h=46, size=15)
        s.link(CX0 + 24, y3 + 228, bw, 46, tgt)
    else:
        field(s, CX0 + 24, y3 + 70, hw, "Day", "Today, 18 Dec 2026", h=48, size=15.5, icon="calendar")
        field(s, CX0 + 44 + hw, y3 + 70, hw, "Time", "4:00 pm", h=48, size=15.5, icon="clock", dropdown=True)
        field(s, CX0 + 24, y3 + 152, lw - 48, "Where", "His shop, Ntinda II", h=48, size=15.5, icon="pin")
        s.text(CX0 + 24, y3 + 266, "Add it to the advisor's calendar, with a reminder", 15.5, 400, INK2)
        toggle(s, CX0 + lw - 64, y3 + 252, True)
        s.text(CX0 + 24, y3 + 296, "The advisor sees it in the app's calendar and on their phone's.", 14, 400, MUTED)
    return s


def i30_add_client():
    return _client_form("I30", "Add client", save="i19")


def i34_edit_sarah():
    return _client_form("I34", "Edit Sarah Nambi", SARAH, cancel="i22", save="i22")


def i35_edit_john():
    return _client_form("I35", "Edit John Ssemakula", JOHN, cancel="i19", save="i19")


def i36_edit_paul():
    return _client_form("I36", "Edit Paul Kintu", PAUL, cancel="i24", save="i24")


# ------------------------------------------------------------------ web: accounts
def i23_accounts():
    s = _frame("I23 Investments: accounts", "Accounts", ["Accounts"])
    y = _head(s, "Accounts", "Applications made on Alpha's system and the accounts Alpha opened · an investor can "
                             "hold several")
    _tabs(s, CX0, y, [("All  7", None), ("Waiting for Alpha  3", None), ("Opened  4", None)])
    _pills_right(s, y, [("Product", "All", None), ("Kind", "All", None), ("Advisor", "All", None)])
    ty = y + 64
    s.rect(CX0, ty, CW, H - 28 - ty, fill=CARD, rx=16, stroke=LINE, name="table card")
    rows = [
        [("two", "AIF-20431", "opened 18 Dec"), "Grace Atuhaire", "Alpha Income Fund", ("chip", "Additional account"),
         "Victory Ainembabazi", "UGX 2,000,000", ("chip", "Opened")],
        [("two", "APP-77355", "applied 18 Dec"), "Paul Kintu", "Alpha Income Fund", ("chip", "Additional account"),
         "Eva Nalubega", "UGX 500,000", ("chip", "Application")],
        [("two", "APP-77310", "applied 12 Dec"), "Sarah Nambi", "Alpha Income Fund", ("chip", "First account"),
         "Eva Nalubega", "UGX 100,000", ("chip", "Application")],
        [("two", "ADF-00977", "opened 16 Dec"), "Grace Atuhaire", "Alpha Dollar Fund", ("chip", "First account"),
         "Victory Ainembabazi", "USD 1,000", ("chip", "Opened")],
        [("two", "APP-77298", "applied 10 Dec"), "Halima Nakato", "Alpha Income Fund", ("chip", "First account"),
         "Victory Ainembabazi", "UGX 150,000", ("chip", "Application")],
        [("two", "ADF-00912", "opened 9 Dec"), "Paul Kintu", "Alpha Dollar Fund", ("chip", "First account"),
         "Eva Nalubega", "USD 2,500", ("chip", "Opened")],
        [("two", "SMA-00317", "opened 4 Dec"), "Kintu Holdings Ltd", "Separately managed account",
         ("chip", "First account"), "Betty Akello", "UGX 250,000,000", ("chip", "Opened")]]
    _table(s, CX0, ty + 12, CW, [("ACCOUNT", 220, "start"), ("CLIENT", 230, "start"), ("PRODUCT", 260, "start"),
                                 ("KIND", 230, "start"), ("ADVISOR", 230, "start"), ("FIRST DEPOSIT", 200, "end"),
                                 ("STATUS", 170, "end")], rows, row_h=96,
           links=[None, "i24", "i22", None, None, "i24", None])
    return s


# ------------------------------------------------------------------ web: reports
def _report_filters(s, y, target):
    x = CX0
    for lab, val in [("Stage", "All stages"), ("Place", "Central › Wakiso"), ("Advisor", "All"), ("Product", "All"),
                     ("Period", "Jul to Dec 2026")]:
        x += _pill(s, x, y, lab, val, target) + 10
    bw = button(s, CX1, y, "Filters", "outline", icon="sliders", h=44, size=15, anchor="end")
    s.link(CX1 - bw, y, bw, 44, target)


def _stat(s, x, y, w, h, label, value, sub, col):
    s.rect(x, y, w, h, fill=CARD, rx=16, stroke=LINE, name=f"stat {label}")
    s.rect(x, y + 20, 5, h - 40, fill=col, rx=2.5)
    s.text(x + 26, y + 36, label, 15.5, 600, INK2)
    s.text(x + 26, y + 80, value, 30, 800, INK)
    s.text(x + 26, y + 104, sub, 14, 400, MUTED, maxw=w - 50)


def _donut(s, cx, cy, r, thick, parts):
    a0 = -math.pi / 2
    for f, col in parts:
        a1 = a0 + f * 2 * math.pi
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1 - 0.02), cy + r * math.sin(a1 - 0.02)
        s.path(f"M{x0:.1f} {y0:.1f} A{r} {r} 0 {1 if f > 0.5 else 0} 1 {x1:.1f} {y1:.1f}", stroke=col, sw=thick,
               cap="butt", name="donut part")
        a0 = a1


def _report_pipeline(title):
    s = _frame(title, "Reports", ["Reports", "Client pipeline"])
    y = _head(s, "Reports", "Filter, read, export · every figure comes from the advisors' field work",
              [("Export", "outline", "download", "i42")])
    _utabs(s, y - 8, [("Client pipeline", None), ("Advisor performance", "i41")], 0)
    y += 56
    _report_filters(s, y, "i40b")
    y += 64
    gap = 20
    tw4 = (CW - gap * 3) / 4
    for i, (lab, val, sub, col) in enumerate([("Prospects", "372", "still at prospect", VIOLET),
                                              ("Leads", "41", "waiting for Alpha's account number", TEAL),
                                              ("Investors", "141", "with at least one account", GREEN),
                                              ("Money placed", "UGX 1.4B", "first deposits and additional accounts",
                                               GREEN_D)]):
        _stat(s, CX0 + i * (tw4 + gap), y, tw4, 124, lab, val, sub, col)
    # new each month / by sub-county
    y += 144
    h = 312
    lw = 900
    _card(s, CX0, y, lw, h, "New each month", "Prospects added, leads made, investors gained")
    lx = CX0 + lw - 24
    for lab, col in reversed([("Prospects", VIOLET), ("Leads", TEAL), ("Investors", GREEN)]):
        lx -= s.text(lx, y + 40, lab, 14, 400, INK2, anchor="end") + 10
        s.circle(lx - 6, y + 35, 6, fill=col)
        lx -= 32
    P = [74, 82, 90, 96, 101, 111]
    L = [24, 27, 29, 31, 34, 37]
    I = [18, 20, 22, 24, 27, 30]
    base, top = y + h - 44, y + 92
    for v in (0, 50, 100):
        gy = base - (base - top) * v / 120
        s.line(CX0 + 64, gy, CX0 + lw - 24, gy, LINE)
        s.text(CX0 + 52, gy + 5, str(v), 13, 400, FAINT, anchor="end")
    gw = (lw - 88) / 6
    for i, mo in enumerate(["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]):
        gx = CX0 + 64 + i * gw + gw / 2 - 37
        for j, (vals, col) in enumerate(((P, VIOLET), (L, TEAL), (I, GREEN))):
            bh = (base - top) * vals[i] / 120
            s.rect(gx + j * 26, base - bh, 22, bh, fill=col, rx=4)
        s.text(gx + 37, base + 24, mo, 14, 600 if i == 5 else 400, INK if i == 5 else MUTED, anchor="middle")
    rx_, rw = CX0 + lw + 20, CW - lw - 20
    _card(s, rx_, y, rw, h, "By sub-county", "Wakiso · where each client stands today")
    rows = [("Kira", "Kyadondo", 130, 16, 52), ("Nansana", "Kyadondo", 98, 10, 36),
            ("Makindye Ssabagabo", "Busiro", 70, 7, 25), ("Wakiso", "Busiro", 44, 5, 18), ("Entebbe", "Busiro", 30, 3, 10)]
    bx0, bmax = rx_ + 230, rw - 230 - 70
    for i, (sc, county, p, l_, inv) in enumerate(rows):
        ry = y + 84 + i * 44
        s.text(rx_ + 24, ry + 16, sc, 15, 600, INK2, maxw=196)
        s.text(rx_ + 24, ry + 34, county + " county", 12.5, 400, MUTED)
        x = bx0
        for v, col in ((inv, GREEN), (l_, TEAL), (p, VIOLET)):
            w = bmax * v / 198
            s.rect(x, ry + 6, max(w, 2), 22, fill=col, rx=4)
            x += w + 2
        s.text(x + 10, ry + 23, str(p + l_ + inv), 15, 700, INK)
    # by product / top villages
    y += h + 20
    h = H - 28 - y
    dw = 560
    _card(s, CX0, y, dw, h, "Accounts by product", "364 accounts: 318 first, 46 additional")
    parts = [(0.64, BRAND), (0.29, TEAL), (0.05, YELLOW), (0.02, PURPLE)]
    cx, cy = CX0 + 130, y + 76 + (h - 76) / 2
    _donut(s, cx, cy, 66, 24, parts)
    s.text(cx, cy + 4, "364", 24, 800, INK, anchor="middle")
    s.text(cx, cy + 24, "accounts", 13, 400, MUTED, anchor="middle")
    for i, ((f, col), (nm, _n)) in enumerate(zip(parts, PRODUCTS)):
        ly = y + 100 + i * 36
        s.circle(CX0 + 248, ly - 5, 6, fill=col)
        s.text(CX0 + 262, ly, nm, 15, 400, INK2, maxw=220)
        s.text(CX0 + dw - 24, ly, f"{f:.0%}", 15, 700, INK, anchor="end")
    tx = CX0 + dw + 20
    s.rect(tx, y, CW - dw - 20, h, fill=CARD, rx=16, stroke=LINE, name="top villages")
    s.text(tx + 24, y + 38, "Top villages", 19, 700, INK)
    _table(s, tx, y + 58, CW - dw - 20, [("VILLAGE · SUB-COUNTY", 320, "start"), ("PROSPECTS", 130, "end"),
                                         ("LEADS", 100, "end"), ("INVESTORS", 130, "end"),
                                         ("PLACED (UGX)", 170, "end")],
           [["Kirinya · Kira", "27", "9", "5", "21.6M"], ["Kyaliwajjala · Kira", "22", "6", "7", "18.0M"],
            ["Najjera I · Kira", "19", "4", "4", "9.2M"]], row_h=50)
    return s


def i40_reports():
    return _report_pipeline("I40 Investments: reports, client pipeline")


def i40b_report_filters():
    s = _report_pipeline("I40b Investments: reports, filters")
    s.links = []
    s.rect(0, 0, W, H, fill="#0B1220", op=0.45, name="dim")
    dw = 520
    dx = W - dw
    s.rect(dx, 0, dw, H, fill=CARD, name="filters drawer")
    s.text(dx + 32, 60, "Filters", 24, 700, INK)
    s.icon("x", W - 56, 40, 24, MUTED, 2)
    s.link(W - 64, 32, 40, 40, "i40")
    x, fw = dx + 32, dw - 64
    s.text(x, 120, "Stage", 16, 700, INK)
    for i, st in enumerate(["Prospect", "Lead", "Investor"]):
        yy = 136 + i * 40
        checkbox(s, x, yy, True, size=20)
        s.circle(x + 40, yy + 10, 6, fill=STAGE_COL[st])
        s.text(x + 54, yy + 16, st, 15.5, 400, INK2)
    s.text(x, 290, "Place", 16, 700, INK)
    s.text(x + 56, 290, "from the top down", 14, 400, MUTED)
    hw = (fw - 16) / 2
    for i, (lab, val) in enumerate(zip(LEVELS, ["Central", "Wakiso", "All counties", "All sub-counties",
                                                "All parishes", "All villages"])):
        field(s, x + (i % 2) * (hw + 16), 304 + (i // 2) * 78, hw, lab, val, h=46, dropdown=True,
              placeholder=val.startswith("All"), size=15)
    s.text(x, 568, "Advisor and product", 16, 700, INK)
    field(s, x, 582, hw, "Advisor", "All advisors", h=46, dropdown=True, size=15)
    field(s, x + hw + 16, 582, hw, "Product", "All products", h=46, dropdown=True, size=15)
    s.text(x, 696, "Period", 16, 700, INK)
    px, py = x, 712
    for lab, on in [("This month", False), ("Last month", False), ("This quarter", False),
                    ("Jul to Dec 2026", True), ("Pick days", False)]:
        w = tw(lab, 14.5, 600) + 32
        if px + w > dx + dw - 32:
            px, py = x, py + 48
        s.rect(px, py, w, 38, fill=BRAND if on else CARD, rx=19, stroke=None if on else LINE, shadow=False)
        s.text(px + w / 2, py + 25, lab, 14.5, 600, "#FFFFFF" if on else INK2, anchor="middle")
        px += w + 8
    s.line(dx, H - 96, W, H - 96, LINE)
    bw = button(s, W - 32, H - 74, "Apply", "primary", icon="check", h=50, size=16, anchor="end")
    s.link(W - 32 - bw, H - 74, bw, 50, "i40")
    cw = button(s, W - 44 - bw, H - 74, "Clear all", "outline", h=50, size=16, anchor="end")
    s.link(W - 44 - bw - cw, H - 74, cw, 50, "i40")
    return s


def i41_advisor_report():
    s = _frame("I41 Investments: reports, advisor performance", "Reports", ["Reports", "Advisor performance"])
    y = _head(s, "Reports", "Filter, read, export · every figure comes from the advisors' field work",
              [("Export", "outline", "download", "i42")])
    _utabs(s, y - 8, [("Client pipeline", "i40"), ("Advisor performance", None)], 1)
    y += 56
    x = CX0
    for lab, val in [("Place", "Central"), ("Period", "December 2026")]:
        x += _pill(s, x, y, lab, val, "i40b") + 10
    y += 64
    th = 6 * 74 + 46 + 24
    s.rect(CX0, y, CW, th, fill=CARD, rx=16, stroke=LINE, name="table card")
    rows = [[("person", a[0], a[3], a[1], a[2]), str(a[4]), str(a[5]), str(a[6]), str(a[7]), a[8],
             f"{a[9]} of {a[10]}", a[11]] for a in ADVISORS]
    _table(s, CX0, y + 12, CW, [("FINANCIAL ADVISOR", 300, "start"), ("PROSPECTS", 120, "end"), ("LEADS", 100, "end"),
                                ("INVESTORS", 120, "end"), ("ADDITIONAL ACCOUNTS", 200, "end"),
                                ("PLACED (UGX)", 160, "end"), ("APPOINTMENTS KEPT", 220, "end"),
                                ("LAST CHECK-IN", 240, "start")], rows, row_h=74, links=["i20"] * 6)
    y += th + 20
    h = H - 28 - y
    _card(s, CX0, y, CW, h, "Prospect to investor, by advisor", "Investors gained ÷ prospects added, December")
    cw = (CW - 48) / 3
    for i, a in enumerate(ADVISORS):
        bx = CX0 + 24 + (i % 3) * cw
        by_ = y + 84 + (i // 3) * 56
        frac = a[6] / a[4]
        s.text(bx, by_ + 18, a[0], 15, 600, INK2, maxw=180)
        s.rect(bx + 190, by_ + 6, cw - 280, 14, fill=LINE2, rx=7)
        s.rect(bx + 190, by_ + 6, max((cw - 280) * frac / 0.3, 4), 14, fill=a[2], rx=7)
        s.text(bx + cw - 30, by_ + 19, f"{frac:.0%}", 15.5, 700, INK, anchor="end")
    return s


def i42_export():
    s = _report_pipeline("I42 Investments: export a report")
    w, h = 660, 470
    dx, dy = _dialog(s, "Export the client pipeline report", "Every row, with your filters: Central › Wakiso · "
                                                              "Jul to Dec 2026", w, h, "i40")
    x, fw = dx + 32, w - 64
    s.text(x, dy + 126, "Format", 15, 600, INK2)
    cw = (fw - 24) / 3
    for i, (nm, sub) in enumerate([("Excel", "a sheet per chart"), ("CSV", "the rows only"),
                                   ("PDF", "ready to print")]):
        bx = x + i * (cw + 12)
        on = i == 0
        s.rect(bx, dy + 142, cw, 84, fill=tint(BRAND, 0.05) if on else CARD, rx=12, stroke=BRAND if on else LINE,
               sw=1.5 if on else 1, shadow=False)
        radio(s, bx + 26, dy + 184, on=on)
        s.text(bx + 48, dy + 178, nm, 16, 700, INK)
        s.text(bx + 48, dy + 200, sub, 13, 400, MUTED, maxw=cw - 60)
    checkbox(s, x, dy + 252, True, size=20)
    s.text(x + 32, dy + 268, "Include the charts", 15.5, 400, INK2)
    s.text(x, dy + 316, "The file is named with your local date and time.", 14, 400, MUTED)
    _dialog_footer(s, dx, dy, w, h, "i40", "Download", "i40", icon="download")
    return s


# ------------------------------------------------------------------ web: users, roles, locations, audit trail
_PLACE_OF = {"Eva Nalubega": "Central › Wakiso › Kyadondo › Kira", "Betty Akello": "Central › Kampala › Nakawa",
             "Victory Ainembabazi": "Central › Mukono › Goma", "Daniel Okiror": "Central › Wakiso › Busiro › Entebbe",
             "Juliet Atim": "Central › Wakiso › Kyadondo › Kira", "Brian Ouma": "Central › Wakiso › Kyadondo › Nansana"}
_SEEN = ["Today 7:41 am", "Today 7:55 am", "Today 8:10 am", "Yesterday", "Today 9:02 am", "6 days ago"]
USERS = ([("Robert Katuntu", "RK", "r.katuntu@example.com", "Admin", "All places", "0772 100 201", "Today 8:02 am",
           "Active"),
          ("Peter Lubega", "PL", "p.lubega@example.com", "Admin", "All places", "0772 100 214", "Mon 10:15 am",
           "Active")]
         + [(a[0], a[1], f"{a[0][0].lower()}.{a[0].split()[-1].lower()}@example.com", "Financial Advisor",
             _PLACE_OF[a[0]], f"07{70 + i} 4{i}2 {300 + i * 17}", _SEEN[i], "Active") for i, a in enumerate(ADVISORS)]
         + [("Ritah Namata", "RN", "r.namata@example.com", "Financial Advisor", "Central › Mukono", "0779 410 552",
             "Not yet", "Invited")])


def i27_users():
    s = _frame("I27 Investments: users", "Users", ["Users"])
    y = _head(s, "Users", "Everyone who signs in · a Financial Advisor is a user with that role · deactivate, never "
                          "delete", [("Add user", "primary", "userplus", "i27b")])
    _tabs(s, CX0, y, [("All  9", None), ("Admins  2", None), ("Financial Advisors  7", None)])
    _pills_right(s, y, [("Place", "All places", None), ("Status", "All", None)])
    ty = y + 64
    s.rect(CX0, ty, CW, H - 28 - ty, fill=CARD, rx=16, stroke=LINE, name="table card")
    rows = [[("person", nm, mail, ini, ADV[nm][2] if nm in ADV else STATUS_COL[role]), ("chip", role), place, ph,
             last, ("chip", st)] for nm, ini, mail, role, place, ph, last, st in USERS]
    _table(s, CX0, ty + 12, CW, [("USER", 330, "start"), ("ROLE", 230, "start"), ("PLACE", 340, "start"),
                                 ("PHONE", 190, "start"), ("LAST SIGN-IN", 200, "start"), ("STATUS", 150, "end")],
           rows, row_h=79)
    return s


def i27b_add_user():
    s = i27_users()
    s.title = "I27b Investments: add a user"
    w, h = 720, 640
    dx, dy = _dialog(s, "Add user", "They get an email to set their password", w, h, "i27")
    x, fw = dx + 32, w - 64
    hw = (fw - 16) / 2
    field(s, x, dy + 108, hw, "Full name", "Ritah Namata", h=48, required=True, size=15.5, icon="user")
    field(s, x + hw + 16, dy + 108, hw, "Phone", "0779 410 552", h=48, required=True, size=15.5, icon="phone")
    field(s, x, dy + 190, fw, "Email", "r.namata@example.com", h=48, required=True, size=15.5, icon="mail")
    field(s, x, dy + 272, hw, "Role", "Financial Advisor", h=48, required=True, dropdown=True, size=15.5,
          icon="shield")
    field(s, x + hw + 16, dy + 272, hw, "Status", "Active", h=48, dropdown=True, size=15.5)
    field(s, x, dy + 354, fw, "Place they work", "Central › Mukono", h=48, dropdown=True, size=15.5, icon="pin")
    _note(s, x, dy + 438, fw, "Financial Advisors sign in on the Android app and see their own clients. Admins use "
                              "the dashboard and see everything.", BRAND, h=60)
    _dialog_footer(s, dx, dy, w, h, "i27", "Send invitation", "i27", icon="send")
    return s


def i28_roles():
    s = _frame("I28 Investments: roles and permissions", "Roles & permissions", ["Roles & permissions"])
    y = _head(s, "Roles and permissions", "Two roles · the server checks every action, the screens only hide what "
                                          "a role cannot use")
    cw = (CW - 20) / 2
    for i, (nm, n, where, what, col, icon) in enumerate([
            ("Admin", "2 users", "Signs in on the dashboard",
             "Sees everything; adds and edits clients; users, places, reports, audit trail", PURPLE, "shield"),
            ("Financial Advisor", "7 users", "Signs in on the Android app, works offline",
             "Adds prospects, makes leads, records account numbers; sees their own clients", BRAND, "briefcase")]):
        x = CX0 + i * (cw + 20)
        s.rect(x, y, cw, 136, fill=CARD, rx=16, stroke=LINE, name=f"role {nm}")
        s.rect(x + 24, y + 24, 52, 52, fill=tint(col, 0.14), rx=14, shadow=False)
        s.icon(icon, x + 38, y + 38, 24, col, 2)
        s.text(x + 96, y + 48, nm, 21, 700, INK)
        s.text(x + 96 + tw(nm, 21, 700) + 14, y + 48, n, 15, 600, MUTED)
        s.text(x + 96, y + 76, where, 15, 400, INK2)
        s.text(x + 96, y + 104, what, 14.5, 400, MUTED, maxw=cw - 120)
    y += 156
    s.rect(CX0, y, CW, H - 28 - y, fill=CARD, rx=16, stroke=LINE, name="matrix")
    perms = [("Add clients (prospects) and appointments", 1, 1),
             ("Make leads: product, first deposit, Alpha's application number", 1, 1),
             ("Record account numbers and additional accounts", 1, 1),
             ("Edit clients", "Every client", "Their own"),
             ("See clients", "Every client", "Their own"),
             ("Overview, field map and reports", 1, 0),
             ("Export reports", 1, 0),
             ("Users and roles", 1, 0),
             ("Locations (region to village)", 1, 0),
             ("Audit trail", 1, 0),
             ("Works offline on the phone", 0, 1)]
    c1, c2 = CX0 + 1000, CX0 + 1320
    s.rect(CX0 + 1, y + 12, CW - 2, 50, fill=HEAD_BG)
    s.text(CX0 + 24, y + 43, "PERMISSION", 12.5, 600, MUTED, spacing=0.6)
    s.text(c1, y + 43, "ADMIN", 12.5, 600, MUTED, anchor="middle", spacing=0.6)
    s.text(c2, y + 43, "FINANCIAL ADVISOR", 12.5, 600, MUTED, anchor="middle", spacing=0.6)
    rh = (H - 28 - y - 80) / len(perms)
    for j, (p, a, f) in enumerate(perms):
        ry = y + 62 + j * rh
        if j:
            s.line(CX0 + 24, ry, CX1 - 24, ry, LINE)
        s.text(CX0 + 24, ry + rh / 2 + 6, p, 16, 400, INK)
        for cx, v in ((c1, a), (c2, f)):
            if v == 1:
                s.rect(cx - 15, ry + rh / 2 - 15, 30, 30, fill=tint(GREEN, 0.15), rx=8, shadow=False)
                s.icon("check", cx - 10, ry + rh / 2 - 10, 20, GREEN_D, 2.6)
            elif v == 0:
                s.circle(cx, ry + rh / 2, 4, fill=LINE2)
            else:
                s.text(cx, ry + rh / 2 + 6, v, 15, 600, INK2, anchor="middle")
    return s


def i26_locations():
    s = _frame("I26 Investments: locations", "Locations", ["Locations"])
    y = _head(s, "Locations", "Region › District › County › Sub-county › Parish › Village · optional on a client, "
                              "used for reports and the map", [("Add place", "primary", "plus", "i26b")])
    lw = 600
    _card(s, CX0, y, lw, H - 28 - y, "Places", "Clients in each place")
    tree = [(0, "Central", "1,402"), (1, "Wakiso", "688"), (2, "Kyadondo", "512"), (3, "Kira", "301"),
            (4, "Bweyogerere", "112"), (5, "Kirinya", "41"), (5, "Butto", "38"), (5, "Kasokoso", "33"),
            (4, "Kyaliwajjala", "96"), (3, "Nansana", "211"), (2, "Busiro", "176"), (1, "Kampala", "541"),
            (1, "Mukono", "173"), (0, "Eastern", "322"), (0, "Western", "184")]
    for j, (lv, nm, n) in enumerate(tree):
        ry = y + 80 + j * 48
        on = nm == "Kirinya"
        if on:
            s.rect(CX0 + 12, ry, lw - 24, 44, fill=tint(BRAND, 0.08), rx=10, shadow=False)
        s.icon("chevright" if lv < 5 else "pin", CX0 + 24 + lv * 24, ry + 12, 20, MUTED, 2)
        nw = s.text(CX0 + 52 + lv * 24, ry + 28, nm, 16, 700 if on else 400, INK)
        s.text(CX0 + 62 + lv * 24 + nw, ry + 28, LEVELS[lv], 13, 400, FAINT)
        s.text(CX0 + lw - 24, ry + 28, n, 15, 600, INK2, anchor="end")
    rx_ = CX0 + lw + 20
    rw = CW - lw - 20
    s.rect(rx_, y, rw, H - 28 - y, fill=CARD, rx=16, stroke=LINE, name="place")
    s.text(rx_ + 24, y + 44, "Kirinya", 26, 700, INK)
    s.text(rx_ + 24, y + 72, "Village · Bweyogerere parish › Kira › Kyadondo › Wakiso › Central", 15, 400, MUTED)
    gap = 16
    kw = (rw - 48 - gap * 3) / 4
    for i, (lab, v, col) in enumerate([("Prospects", "27", VIOLET), ("Leads", "9", TEAL), ("Investors", "5", GREEN),
                                       ("Money placed", "UGX 21.6M", GREEN_D)]):
        kx = rx_ + 24 + i * (kw + gap)
        s.rect(kx, y + 96, kw, 96, fill=tint(col, 0.08), rx=12, shadow=False)
        s.text(kx + 18, y + 138, v, 26, 800, col)
        s.text(kx + 18, y + 170, lab, 15, 600, INK2)
    m = CleanMap(s, rx_ + 24, y + 212, rw - 48, H - 28 - y - 236, lake=False,
                 areas=[("Kirinya", 0.50, 0.12), ("Butto", 0.14, 0.86), ("Kasokoso", 0.88, 0.80)])
    for q, st in [((0.30, 0.40), "Prospect"), ((0.42, 0.52), "Lead"), ((0.56, 0.36), "Investor"),
                  ((0.62, 0.62), "Prospect"), ((0.72, 0.46), "Prospect"), ((0.46, 0.72), "Lead"),
                  ((0.24, 0.62), "Investor")]:
        map_pin(s, *m.P(*q), STAGE_COL[st], size=1.25)
    lx = rx_ + 44
    ly = H - 28 - 44
    s.rect(lx - 12, ly - 26, 340, 40, fill=CARD, rx=10, stroke=LINE, shadow=False)
    for st in ("Prospect", "Lead", "Investor"):
        s.circle(lx + 6, ly - 6, 6, fill=STAGE_COL[st])
        lx += s.text(lx + 18, ly - 1, st, 14, 400, INK2) + 40
    return s


def i26b_add_place():
    s = i26_locations()
    s.title = "I26b Investments: add a place"
    w, h = 680, 540
    dx, dy = _dialog(s, "Add place", "Places are added from the top down", w, h, "i26")
    x, fw = dx + 32, w - 64
    hw = (fw - 16) / 2
    field(s, x, dy + 108, hw, "Level", "Village", h=48, required=True, dropdown=True, size=15.5, icon="layers")
    field(s, x + hw + 16, dy + 108, hw, "Status", "Active", h=48, dropdown=True, size=15.5)
    field(s, x, dy + 190, fw, "Under (the parish)", "Central › Wakiso › Kyadondo › Kira › Bweyogerere", h=48,
          required=True, dropdown=True, size=15.5, icon="pin")
    field(s, x, dy + 272, fw, "Name", "Kirinya B", h=48, required=True, size=15.5, icon="edit")
    _note(s, x, dy + 360, fw, "Region › District › County › Sub-county › Parish › Village. A place with clients "
                              "is deactivated, not deleted.")
    _dialog_footer(s, dx, dy, w, h, "i26", "Save place", "i26")
    return s


def i29_audit():
    s = _frame("I29 Investments: audit trail", "Audit trail", ["Audit trail"])
    y = _head(s, "Audit trail", "Every change: who, when, from which device, what it was before · kept, never "
                                "edited")
    x = CX0
    for lab, val in [("Who", "Everyone"), ("Action", "All"), ("Record", "All"), ("Date", "December 2026")]:
        x += _pill(s, x, y, lab, val) + 10
    ty = y + 64
    s.rect(CX0, ty, CW, H - 28 - ty, fill=CARD, rx=16, stroke=LINE, name="table card")

    def who(nm):
        a = ADV.get(nm)
        return ("person", nm, "Financial Advisor" if a else "Admin", a[1] if a else "".join(p[0] for p in nm.split()),
                a[2] if a else PURPLE)

    rows = [
        [("two", "18 Dec, 10:58 am", "Android app"), who("Eva Nalubega"), "Additional account", "Paul Kintu",
         "Alpha Income Fund, APP-77355, UGX 500,000"],
        [("two", "18 Dec, 10:21 am", "Dashboard"), who("Robert Katuntu"), "Added user", "Ritah Namata",
         "Financial Advisor · Central › Mukono · invited"],
        [("two", "18 Dec, 9:40 am", "Dashboard"), who("Robert Katuntu"), "Edited client", "Sarah Nambi",
         "Village: Butto → Kirinya"],
        [("two", "16 Dec, 3:12 pm", "Android app"), who("Victory Ainembabazi"), "Recorded account number",
         "Grace Atuhaire", "ADF-00977 · now an investor"],
        [("two", "12 Dec, 10:58 am", "Android app"), who("Eva Nalubega"), "Made a lead", "Sarah Nambi",
         "APP-77310 · UGX 100,000 paid"],
        [("two", "12 Dec, 10:42 am", "Android app"), who("Eva Nalubega"), "Checked in", "Sarah Nambi",
         "8 m from her saved point"],
        [("two", "10 Dec, 9:14 am", "Dashboard"), who("Peter Lubega"), "Added place", "Kirinya B",
         "Village under Bweyogerere"],
        [("two", "9 Dec, 5:40 pm", "Dashboard"), who("Robert Katuntu"), "Signed in", "A new device",
         "Two-step code sent"]]
    _table(s, CX0, ty + 12, CW, [("WHEN", 210, "start"), ("WHO", 280, "start"), ("ACTION", 260, "start"),
                                 ("RECORD", 230, "start"), ("CHANGE", 480, "start")], rows, row_h=86,
           links=["i24", "i27", "i22", None, "i22", "i22", "i26", None])
    return s


# ------------------------------------------------------------------ phone
def _stage_chip(s, x, y, stage, end=False, h=24, size=12):
    w = 34 + tw(stage, size, 600)
    chip(s, x - w if end else x, y, stage, STATUS_COL.get(stage, BRAND), h=h, size=size, dot=True)
    return w


def i02_home():
    s = phone("I2 Investments: home (financial advisor)")
    s.text(PAD, 64, "Good morning", 13.5, 400, MUTED)
    s.text(PAD, 90, "Eva Nalubega", 21, 800, INK)
    s.circle(MW - PAD - 66, 76, 21, fill=CARD, shadow=True)
    s.icon("bell", MW - PAD - 77, 65, 22, INK2, 2)
    s.circle(MW - PAD - 56, 63, 4.5, fill=RED)
    s.circle(MW - PAD - 20, 76, 21, fill=PURPLE)
    s.text(MW - PAD - 20, 81, "EN", 13.5, 700, "#FFFFFF", anchor="middle")
    s.link(MW - PAD - 42, 54, 44, 44, "i07")
    s.raw('<defs><linearGradient id="fsCard" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#03306A"/>'
          '<stop offset="1" stop-color="#0A5CC0"/></linearGradient></defs>')
    y = 112
    s.rect(PAD, y, MW - 2 * PAD, 184, fill="url(#fsCard)", rx=22, name="month card")
    s.text(PAD + 18, y + 30, "DECEMBER SO FAR", 11.5, 700, "#B9CCE6", spacing=0.8)
    s.text(PAD + 18, y + 76, "6", 42, 800, "#FFFFFF")
    s.text(PAD + 50, y + 76, "/ 10 investors", 16, 600, "#D3E2F4")
    s.text(PAD + 18, y + 100, "UGX 18.4M placed · #3 of 24", 13.5, 600, "#D3E2F4")
    cx, cy, r = MW - PAD - 56, y + 64, 34
    s.circle(cx, cy, r, fill="none", stroke="#3A66A3", sw=9)
    a1 = -math.pi / 2 + 0.6 * 2 * math.pi
    s.path(f"M{cx:.1f} {cy - r:.1f} A{r} {r} 0 1 1 {cx + r * math.cos(a1):.1f} {cy + r * math.sin(a1):.1f}",
           stroke=YELLOW, sw=9, name="target ring")
    s.text(cx, cy + 6, "60%", 15, 800, "#FFFFFF", anchor="middle")
    for i, (lab, v) in enumerate([("Prospects", "31"), ("Leads", "9"), ("Appointments", "21")]):
        bx = PAD + 18 + i * ((MW - 2 * PAD - 36) / 3)
        s.text(bx, y + 146, v, 20, 800, "#FFFFFF")
        s.text(bx, y + 167, lab, 12, 600, "#D3E2F4")
    s.link(PAD, y, MW - 2 * PAD, 184, "i07")
    y = 312
    qa = [("Add prospect", "userplus", "i09", BRAND), ("Calendar", "calendar", "i11", TEAL),
          ("Calculator", "calculator", "i08", YELLOW), ("Clients", "users", "i05", PURPLE)]
    qw = (MW - 2 * PAD - 30) / 4
    for i, (lab, ic, tgt, col) in enumerate(qa):
        qx = PAD + i * (qw + 10)
        s.rect(qx, y, qw, 82, fill=CARD, rx=16, stroke=LINE)
        s.rect(qx + qw / 2 - 20, y + 10, 40, 40, fill=tint(col, 0.14), rx=12, shadow=False)
        s.icon(ic, qx + qw / 2 - 11, y + 19, 22, col, 2)
        s.text(qx + qw / 2, y + 70, lab, 11.5, 600, INK2, anchor="middle")
        s.link(qx, y, qw, 82, tgt)
    y = 424
    s.text(PAD, y, "Today", 16, 700, INK)
    s.text(MW - PAD, y, "3 appointments", 13.5, 600, BRAND, anchor="end")
    s.link(MW - PAD - 120, y - 18, 120, 26, "i11")
    y += 12
    items = [("10:00", "am", "Sarah Nambi", "Bring her account number", "Lead", "i03"),
             ("2:30", "pm", "Paul Kintu", "Opening the Income Fund too", "Investor", "i15"),
             ("4:00", "pm", "John Ssemakula", "Open his account with him", "Prospect", "i14")]
    for i, (t, ap, nm, what, st, tgt) in enumerate(items):
        ry = y + i * 76
        col = STAGE_COL[st]
        s.rect(PAD, ry, MW - 2 * PAD, 68, fill=CARD, rx=16, stroke=LINE)
        s.rect(PAD + 10, ry + 10, 54, 48, fill=tint(col, 0.12), rx=12, shadow=False)
        s.text(PAD + 37, ry + 32, t, 14.5, 800, col, anchor="middle")
        s.text(PAD + 37, ry + 49, ap, 11.5, 600, col, anchor="middle")
        s.text(PAD + 76, ry + 30, nm, 15, 700, INK, maxw=140)
        s.text(PAD + 76, ry + 50, what, 12.5, 400, MUTED, maxw=MW - 2 * PAD - 90)
        _stage_chip(s, MW - PAD - 10, ry + 12, st, end=True)
        s.link(PAD, ry, MW - 2 * PAD, 68, tgt)
    bottom_nav(s, "Home", role="advisor")
    return s


def i05_clients():
    s = phone("I5 Investments: client pipeline")
    app_bar(s, "Client pipeline", sub="48 clients · yours", right="search")
    w = (MW - 2 * PAD - 18) / 4
    for i, (lab, n) in enumerate([("All", "48"), ("Prospects", "31"), ("Leads", "9"), ("Investors", "8")]):
        x = PAD + i * (w + 6)
        on = i == 0
        s.rect(x, 92, w, 48, fill=BRAND if on else CARD, rx=14, stroke=None if on else LINE, shadow=False)
        s.text(x + w / 2, 112, n, 15, 800, "#FFFFFF" if on else INK, anchor="middle")
        s.text(x + w / 2, 130, lab, 11.5, 600, "#FFFFFF" if on else MUTED, anchor="middle")
    y = 152
    rows = [("Sarah Nambi", "SN", "APP-77310 · Thu 10:00 am", "Lead", "i03"),
            ("John Ssemakula", "JS", "Today 4:00 pm · his shop", "Prospect", "i14"),
            ("Paul Kintu", "PK", "2 accounts · 1 waiting", "Investor", "i15"),
            ("Ivan Mutebi", "IM", "Met at a wedding", "Prospect", None),
            ("Diana Akello", "DA", "Fri 5:00 pm · her office", "Prospect", None),
            ("Halima Nakato", "HN", "APP-77298 · Mon 2:00 pm", "Lead", None)]
    for nm, ini, sub, st, tgt in rows:
        s.rect(PAD, y, MW - 2 * PAD, 70, fill=CARD, rx=16, stroke=LINE)
        avatar(s, PAD + 32, y + 35, 20, ini, STAGE_COL[st])
        s.text(PAD + 62, y + 31, nm, 15, 700, INK, maxw=150)
        s.text(PAD + 62, y + 51, sub, 12.5, 400, MUTED, maxw=170)
        _stage_chip(s, MW - PAD - 12, y + 23, st, end=True)
        s.link(PAD, y, MW - 2 * PAD, 70, tgt)
        y += 78
    s.rect(MW - PAD - 160, MH - 150, 160, 50, fill=BRAND, rx=25)
    s.icon("userplus", MW - PAD - 144, MH - 137, 22, "#FFFFFF", 2)
    s.text(MW - PAD - 114, MH - 119, "Add prospect", 14.5, 700, "#FFFFFF")
    s.link(MW - PAD - 160, MH - 150, 160, 50, "i09")
    bottom_nav(s, "Clients", role="advisor")
    return s


def _mini_map(s, y, village, sub_county, gps, col):
    m = CleanMap(s, PAD, y, MW - 2 * PAD, 104, lake=False, rx=16, areas=[(village, 0.22, 0.24),
                                                                       (sub_county, 0.80, 0.86)])
    _gps_pin(s, *m.P(0.66, 0.58), col=col, acc=20)
    s.rect(PAD + 10, y + 70, 172, 26, fill=CARD, rx=9, stroke=LINE, shadow=False)
    s.text(PAD + 20, y + 88, gps + " ↗", 12.5, 600, BRAND)


def _record(key, c):
    s = phone(f"{key} Investments: {c['name']}")
    app_bar(s, c["name"], back="i05", sub=f"{c['stage']} · {c['village']}", right="more", history=True)
    col = STAGE_COL[c["stage"]]
    avatar(s, PAD + 24, 116, 24, c["ini"], col)
    s.text(PAD + 58, 112, c["name"], 17, 700, INK, maxw=180)
    s.text(PAD + 58, 132, c["phone"], 13, 400, MUTED)
    s.rect(MW - PAD - 84, 96, 84, 40, fill=tint(GREEN, 0.12), rx=12, shadow=False)
    s.icon("call", MW - PAD - 72, 106, 20, GREEN_D, 2)
    s.text(MW - PAD - 46, 122, "Call", 13.5, 700, GREEN_D)
    y = 150
    s.rect(PAD, y, MW - 2 * PAD, 82, fill=CARD, rx=16, stroke=LINE, name="stages")
    sw = (MW - 2 * PAD - 16) / 3
    for i, (st, sub, done) in enumerate(c["steps"]):
        cx = PAD + 8 + i * sw + sw / 2
        sc = STAGE_COL[st]
        if i < 2:
            s.line(cx + 15, y + 26, cx + sw - 15, y + 26, sc if c["steps"][i + 1][2] else LINE2, sw=3)
        s.circle(cx, y + 26, 13, fill=sc if done else CARD, stroke=sc, sw=2.2)
        if done:
            s.icon("check", cx - 8, y + 18, 16, "#FFFFFF", 2.6)
        s.text(cx, y + 56, st, 13, 700, INK if done else MUTED, anchor="middle")
        s.text(cx, y + 73, sub, 11, 400, MUTED, anchor="middle", maxw=sw - 6)
    y = 244
    s.rect(PAD, y, MW - 2 * PAD, 56, fill=tint(AMBER, 0.1), rx=14, shadow=False)
    s.icon("calendar", PAD + 14, y + 17, 22, AMBER, 2)
    s.text(PAD + 46, y + 25, "Next: " + c["next"][0], 13.5, 700, INK, maxw=MW - 2 * PAD - 120)
    s.text(PAD + 46, y + 44, c["next"][1], 12.5, 400, INK2, maxw=MW - 2 * PAD - 120)
    s.text(MW - PAD - 14, y + 34, "Change", 13, 600, BRAND, anchor="end")
    s.link(PAD, y, MW - 2 * PAD, 56, "i12")
    _mini_map(s, 312, c["village"], c["sub_county"], c["gps"], col)
    y = 428
    s.rect(PAD, y, MW - 2 * PAD, len(c["details"]) * 36 + 8, fill=CARD, rx=16, stroke=LINE)
    for i, (k, v) in enumerate(c["details"]):
        ry = y + 4 + i * 36
        if i:
            s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
        s.text(PAD + 14, ry + 24, k, 13, 400, MUTED)
        s.text(MW - PAD - 14, ry + 24, v, 13.5, 600, INK, anchor="end", maxw=200)
    y += len(c["details"]) * 36 + 8 + 28
    s.text(PAD, y, "Accounts at Alpha", 15, 700, INK)
    y += 12
    if not c["accounts"]:
        s.rect(PAD, y, MW - 2 * PAD, 56, fill=CARD, rx=14, stroke=LINE)
        s.text(PAD + 16, y + 24, "No account yet", 14, 700, INK)
        s.text(PAD + 16, y + 43, "Make them a lead after the first deposit", 12.5, 400, MUTED)
    for prod, sub, st in c["accounts"]:
        s.rect(PAD, y, MW - 2 * PAD, 58, fill=CARD, rx=14, stroke=LINE)
        s.icon("wallet", PAD + 14, y + 18, 22, STATUS_COL[st], 2)
        s.text(PAD + 46, y + 25, prod, 14, 700, INK, maxw=160)
        s.text(PAD + 46, y + 45, sub, 12, 400, MUTED, maxw=200)
        _stage_chip(s, MW - PAD - 10, y + 17, st, end=True)
        y += 64
    footer(s, c["primary"][0], c["primary"][1], icon=c["primary"][2], secondary="Edit", sec_target=c["edit"])
    return s


def i03_record():
    return _record("I3", dict(name="Sarah Nambi", ini="SN", stage="Lead", phone="0772 551 204 · added 2 Dec",
                              village="Kirinya", sub_county="Kira", gps="0.3398, 32.6421",
                              steps=[("Prospect", "2 Dec", True), ("Lead", "APP-77310", True),
                                     ("Investor", "waiting", False)],
                              next=("Thu 20 Dec, 10:00 am", "Bring her Alpha account number"),
                              details=[("Goal", "School fees in 2030"), ("Place", "Kirinya · Bweyogerere")],
                              accounts=[("Alpha Income Fund", "APP-77310 · UGX 100,000", "Application")],
                              primary=("Record account number", "i10", "wallet"), edit="i17"))


def i14_prospect():
    return _record("I14", dict(name="John Ssemakula", ini="JS", stage="Prospect", phone="0701 234 567 · added 11 Dec",
                               village="Ntinda II", sub_county="Nakawa", gps="0.3542, 32.6143",
                               steps=[("Prospect", "11 Dec", True), ("Lead", "not yet", False),
                                      ("Investor", "not yet", False)],
                               next=("Today, 4:00 pm", "Open his account on Alpha with him"),
                               details=[("Interested in", "Alpha Income Fund"), ("Place", "Ntinda II · Ntinda")],
                               accounts=[], primary=("Make lead", "i04", "usercheck"), edit="i17"))


def i15_investor():
    return _record("I15", dict(name="Paul Kintu", ini="PK", stage="Investor", phone="0752 310 088 · added 28 Nov",
                               village="Kyaliwajjala", sub_county="Kira", gps="0.3721, 32.6358",
                               steps=[("Prospect", "28 Nov", True), ("Lead", "2 Dec", True),
                                      ("Investor", "9 Dec", True)],
                               next=("Today, 2:30 pm", "Opening the Income Fund too"),
                               details=[("Goal", "Savings in dollars")],
                               accounts=[("Alpha Dollar Fund", "ADF-00912 · USD 2,500", "Opened"),
                                         ("Alpha Income Fund", "Additional · APP-77355", "Application")],
                               primary=("Open another account", "i16", "plus"), edit="i17"))


def i09_add_prospect():
    s = phone("I9 Investments: add prospect")
    app_bar(s, "Add prospect", back="i05", sub="Saved on the phone, sent when online")
    y = 92
    y += m_field(s, y, "Full name", "John Ssemakula", icon="user") + 8
    y += m_field(s, y, "Phone", "0701 234 567", icon="phone") + 12
    s.rect(PAD, y, MW - 2 * PAD, 58, fill=tint(GREEN, 0.1), rx=14, shadow=False, name="gps")
    s.icon("crosshair", PAD + 14, y + 18, 22, GREEN_D, 2)
    s.text(PAD + 46, y + 25, "Location captured · ±6 m", 13.5, 700, GREEN_D)
    s.text(PAD + 46, y + 44, "0.3542, 32.6143", 12.5, 400, INK2)
    s.text(MW - PAD - 14, y + 34, "Again", 13, 600, BRAND, anchor="end")
    y += 84
    s.text(PAD, y, "Where", 14.5, 700, INK)
    s.text(PAD + 52, y, "optional, for reports and the map", 12.5, 400, MUTED)
    y += 10
    bw = (MW - 2 * PAD - 8) / 2
    for i, (lab, val) in enumerate(zip(LEVELS, ["Central", "Kampala", "Nakawa", "Nakawa", "Ntinda", "Ntinda II"])):
        bx = PAD + (i % 2) * (bw + 8)
        by_ = y + (i // 2) * 54
        s.rect(bx, by_, bw, 48, fill=CARD, rx=12, stroke=LINE)
        s.text(bx + 12, by_ + 19, lab, 11.5, 600, MUTED)
        s.text(bx + 12, by_ + 38, val, 14, 600, INK, maxw=bw - 40)
        s.icon("chevdown", bx + bw - 28, by_ + 15, 18, MUTED, 2)
    y += 3 * 54 + 22
    s.text(PAD, y, "Next meeting", 14.5, 700, INK)
    y += 10
    s.rect(PAD, y, MW - 2 * PAD, 52, fill=CARD, rx=12, stroke=LINE)
    s.icon("calendar", PAD + 14, y + 15, 22, BRAND, 2)
    s.text(PAD + 46, y + 32, "Today, 4:00 pm · his shop", 13.5, 600, INK, maxw=200)
    toggle(s, MW - PAD - 52, y + 16, True)
    s.text(PAD, y + 74, "Adds it to your calendar with a reminder", 12.5, 400, MUTED)
    footer(s, "Save prospect", "i14", icon="check", secondary="Cancel", sec_target="i05")
    return s


def _phone_products(s, y, on, has=(), skip=()):
    for nm, note in PRODUCTS:
        if nm in skip:
            continue
        sel = nm == on
        taken = nm in has
        s.rect(PAD, y, MW - 2 * PAD, 56, fill=CARD, rx=12, stroke=BRAND if sel else LINE, sw=1.5 if sel else 1)
        radio(s, PAD + 22, y + 28, on=sel)
        s.text(PAD + 42, y + 25, nm, 14, 700 if sel else 600, FAINT if taken else INK, maxw=MW - 2 * PAD - 54)
        s.text(PAD + 42, y + 43, "Already has it" if taken else note, 11.5, 400, MUTED, maxw=MW - 2 * PAD - 54)
        y += 62
    return y


def i04_make_lead():
    s = phone("I4 Investments: make lead")
    app_bar(s, "Make lead", back="i14", sub="John Ssemakula")
    y = 92
    s.rect(PAD, y, MW - 2 * PAD, 60, fill=tint(TEAL, 0.1), rx=14, shadow=False)
    s.icon("info", PAD + 14, y + 19, 22, TEAL, 2)
    s.para(PAD + 46, y + 25, "Open his account on Alpha's site with him, take the first deposit, then record it.",
           MW - 2 * PAD - 58, 12.5, 400, INK2, lh=18, max_lines=2)
    y += 88
    s.text(PAD, y, "Product", 14.5, 700, INK)
    y = _phone_products(s, y + 12, "Alpha Income Fund", skip=("Pension mandate",)) + 8
    y += m_field(s, y, "First deposit paid", "UGX 100,000 · mobile money", icon="wallet") + 10
    y += m_field(s, y, "Alpha application number", "APP-77352", icon="file")
    s.text(PAD, y + 20, "The number Alpha's site shows after the application", 12, 400, MUTED)
    footer(s, "Save as lead", "i05", icon="check", secondary="Cancel", sec_target="i14")
    return s


def i10_account_number():
    s = phone("I10 Investments: record account number")
    app_bar(s, "Account opened", back="i03", sub="Sarah Nambi becomes an investor")
    y = 92
    s.rect(PAD, y, MW - 2 * PAD, 76, fill=CARD, rx=16, stroke=LINE)
    s.icon("file", PAD + 14, y + 16, 22, AMBER, 2)
    s.text(PAD + 46, y + 28, "Alpha Income Fund", 14.5, 700, INK)
    s.text(PAD + 46, y + 48, "Application APP-77310 · 12 Dec", 12.5, 400, MUTED)
    s.text(PAD + 46, y + 66, "First deposit UGX 100,000", 12.5, 400, MUTED)
    y += 92
    y += m_field(s, y, "Account number", "AIF-20418", icon="wallet") + 10
    y += m_field(s, y, "Opened on", "18 Dec 2026", icon="calendar", dropdown=True) + 10
    y += m_field(s, y, "Monthly plan (optional)", "UGX 300,000", icon="coins", required=False) + 10
    y += m_field(s, y, "Note (optional)", "Statement by email", icon="edit", required=False) + 14
    s.rect(PAD, y, MW - 2 * PAD, 50, fill=tint(GREEN, 0.1), rx=12, shadow=False)
    s.icon("usercheck", PAD + 14, y + 14, 22, GREEN_D, 2)
    s.text(PAD + 46, y + 31, "Sarah becomes an investor", 14, 700, GREEN_D)
    footer(s, "Save", "i05", icon="check", secondary="Cancel", sec_target="i03")
    return s


def i16_another_account():
    s = phone("I16 Investments: open another account")
    app_bar(s, "Open another account", back="i15", sub="Paul Kintu · an additional account")
    y = 92
    s.rect(PAD, y, MW - 2 * PAD, 62, fill=tint(PURPLE, 0.1), rx=14, shadow=False)
    s.icon("layers", PAD + 14, y + 20, 22, PURPLE, 2)
    s.text(PAD + 46, y + 27, "Paul has the Alpha Dollar Fund", 13.5, 700, INK)
    s.text(PAD + 46, y + 46, "ADF-00912 · opened 9 Dec", 12.5, 400, INK2)
    y += 88
    s.text(PAD, y, "Product", 14.5, 700, INK)
    y = _phone_products(s, y + 12, "Alpha Income Fund", has=("Alpha Dollar Fund",), skip=("Pension mandate",)) + 8
    y += m_field(s, y, "First deposit paid", "UGX 500,000 · bank", icon="wallet") + 10
    y += m_field(s, y, "Alpha application number", "APP-77355", icon="file")
    s.text(PAD, y + 20, "Counted as an additional account in reports", 12, 400, MUTED)
    footer(s, "Save account", "i15", icon="check", secondary="Cancel", sec_target="i15")
    return s


def i17_edit_client():
    s = phone("I17 Investments: edit client")
    app_bar(s, "Edit client", back="i03", sub="Sarah Nambi · Lead")
    y = 92
    y += m_field(s, y, "Full name", "Sarah Nambi", icon="user") + 8
    y += m_field(s, y, "Phone", "0772 551 204", icon="phone") + 8
    y += m_field(s, y, "Goal (optional)", "School fees in 2030", icon="edit", required=False) + 14
    s.text(PAD, y, "Where", 14.5, 700, INK)
    y += 10
    bw = (MW - 2 * PAD - 8) / 2
    for i, (lab, val) in enumerate(zip(LEVELS, SARAH["place"])):
        bx = PAD + (i % 2) * (bw + 8)
        by_ = y + (i // 2) * 54
        s.rect(bx, by_, bw, 48, fill=CARD, rx=12, stroke=LINE)
        s.text(bx + 12, by_ + 19, lab, 11.5, 600, MUTED)
        s.text(bx + 12, by_ + 38, val, 14, 600, INK, maxw=bw - 40)
        s.icon("chevdown", bx + bw - 28, by_ + 15, 18, MUTED, 2)
    y += 3 * 54 + 10
    s.text(PAD, y + 12, "The stage moves by Make lead and Record account number.", 12, 400, MUTED)
    footer(s, "Save changes", "i03", icon="check", secondary="Cancel", sec_target="i03")
    return s


def i11_calendar():
    s = phone("I11 Investments: calendar")
    app_bar(s, "Calendar", sub="December 2026 · synced with your phone")
    days = [("Mon", "17"), ("Tue", "18"), ("Wed", "19"), ("Thu", "20"), ("Fri", "21"), ("Sat", "22"), ("Sun", "23")]
    dw = (MW - 2 * PAD) / 7
    for i, (d, n) in enumerate(days):
        cx = PAD + i * dw + dw / 2
        on = i == 1
        if on:
            s.rect(cx - 21, 88, 42, 62, fill=BRAND, rx=14)
        s.text(cx, 109, d, 12, 600, "#FFFFFF" if on else MUTED, anchor="middle")
        s.text(cx, 134, n, 17, 800, "#FFFFFF" if on else INK, anchor="middle")
        if i in (1, 3, 4, 6):
            s.circle(cx, 157 if not on else 143, 2.8, fill=YELLOW if on else BRAND)
    y = 186
    s.text(PAD, y, "Tuesday 18 December", 16, 700, INK)
    y += 14
    ag = [("10:00 am", "Sarah Nambi", "Bring her account number · Kirinya", "Lead", "i03"),
          ("2:30 pm", "Paul Kintu", "Opening the Income Fund too · his office", "Investor", "i15"),
          ("4:00 pm", "John Ssemakula", "Open his account with him · his shop", "Prospect", "i14")]
    for t, nm, what, st, tgt in ag:
        s.text(PAD, y + 24, t, 13, 700, INK2)
        s.rect(PAD + 78, y, MW - 2 * PAD - 78, 68, fill=CARD, rx=14, stroke=LINE)
        s.rect(PAD + 78, y + 10, 5, 48, fill=STAGE_COL[st], rx=2.5)
        s.text(PAD + 94, y + 29, nm, 15, 700, INK, maxw=MW - 2 * PAD - 110)
        s.text(PAD + 94, y + 49, what, 12, 400, MUTED, maxw=MW - 2 * PAD - 110)
        s.link(PAD + 78, y, MW - 2 * PAD - 78, 68, tgt)
        y += 80
    s.text(PAD, y + 18, "Thursday 20 December", 14, 700, MUTED)
    s.rect(PAD, y + 30, MW - 2 * PAD, 52, fill=CARD, rx=14, stroke=LINE)
    s.text(PAD + 16, y + 62, "3 appointments · Kira and Najjera", 13.5, 600, INK2)
    s.rect(MW - PAD - 190, MH - 150, 190, 50, fill=BRAND, rx=25)
    s.icon("plus", MW - PAD - 174, MH - 137, 22, "#FFFFFF", 2)
    s.text(MW - PAD - 144, MH - 119, "New appointment", 14.5, 700, "#FFFFFF")
    s.link(MW - PAD - 190, MH - 150, 190, 50, "i12")
    bottom_nav(s, "Calendar", role="advisor")
    return s


def i12_appointment():
    s = phone("I12 Investments: new appointment")
    app_bar(s, "New appointment", back="i11", sub="They said: come back on Thursday")
    y = 92
    y += m_field(s, y, "Client", "Sarah Nambi · lead", icon="user", dropdown=True) + 22
    s.text(PAD, y, "Day", 14.5, 700, INK)
    y += 12
    for i, (d, n) in enumerate([("Wed", "19"), ("Thu", "20"), ("Fri", "21"), ("Mon", "24")]):
        w = (MW - 2 * PAD - 24) / 4
        x = PAD + i * (w + 8)
        on = i == 1
        s.rect(x, y, w, 58, fill=BRAND if on else CARD, rx=12, stroke=None if on else LINE)
        s.text(x + w / 2, y + 23, d, 12, 600, "#FFFFFF" if on else MUTED, anchor="middle")
        s.text(x + w / 2, y + 46, n, 18, 800, "#FFFFFF" if on else INK, anchor="middle")
    y += 74
    y += m_field(s, y, "Time", "10:00 am", icon="clock", dropdown=True) + 10
    y += m_field(s, y, "Where", "Her shop · Kirinya", icon="pin") + 10
    y += m_field(s, y, "What for", "Bring her account number", icon="edit", required=False) + 16
    for lab, on in [("Add to my phone's calendar", True), ("Remind me an hour before", True)]:
        s.text(PAD, y + 22, lab, 14, 400, INK)
        toggle(s, MW - PAD - 44, y + 6, on)
        y += 42
    footer(s, "Save appointment", "i11", icon="check", secondary="Cancel", sec_target="i11")
    return s


def i07_me():
    s = phone("I7 Investments: me (financial advisor)")
    s.circle(MW / 2, 92, 34, fill=PURPLE)
    s.text(MW / 2, 100, "EN", 22, 700, "#FFFFFF", anchor="middle")
    s.text(MW / 2, 150, "Eva Nalubega", 19, 700, INK, anchor="middle")
    s.text(MW / 2, 172, f"{ROLE_FIELD} · Kira, Wakiso", 13.5, 400, MUTED, anchor="middle")
    cw = 34 + tw("Investments", 11.5, 600)
    chip(s, MW / 2 - cw / 2, 182, "Investments", YELLOW_D, h=22, size=11.5, dot=True, name="industry")
    y = 226
    s.text(PAD, y, "December so far", 16, 700, INK)
    y += 12
    w = (MW - 2 * PAD - 8) / 2
    for i, (lab, val, col) in enumerate([("Prospects", "31", VIOLET), ("Leads", "9", TEAL), ("Investors", "6", GREEN),
                                         ("Additional accounts", "2", PURPLE), ("Money placed", "UGX 18.4M", GREEN_D),
                                         ("Appointments kept", "21 of 23", AMBER)]):
        x = PAD + (i % 2) * (w + 8)
        yy = y + (i // 2) * 72
        s.rect(x, yy, w, 64, fill=CARD, rx=14, stroke=LINE)
        s.rect(x, yy + 14, 4, 36, fill=col, rx=2)
        s.text(x + 16, yy + 28, val, 18, 800, INK, maxw=w - 24)
        s.text(x + 16, yy + 49, lab, 12, 600, MUTED, maxw=w - 24)
    y += 3 * 72 + 20
    s.text(PAD, y, "Target: 10 investors", 14, 700, INK)
    s.text(MW - PAD, y, "6 of 10 · #3 of 24", 13, 600, BRAND, anchor="end")
    s.rect(PAD, y + 12, MW - 2 * PAD, 10, fill=LINE2, rx=5)
    s.rect(PAD, y + 12, (MW - 2 * PAD) * 0.6, 10, fill=BRAND, rx=5)
    y += 40
    s.rect(PAD, y, MW - 2 * PAD, 50, fill=CARD, rx=14, stroke=LINE)
    s.icon("calculator", PAD + 14, y + 14, 22, BRAND, 2)
    s.text(PAD + 48, y + 31, "Calculator", 14.5, 600, INK)
    s.icon("chevright", MW - PAD - 30, y + 16, 18, MUTED, 2)
    s.link(PAD, y, MW - 2 * PAD, 50, "i08")
    y += 58
    s.rect(PAD, y, MW - 2 * PAD, 50, fill=CARD, rx=14, stroke=LINE)
    s.icon("logout", PAD + 14, y + 14, 22, RED, 2)
    s.text(PAD + 48, y + 31, "Sign out", 14.5, 600, RED)
    s.link(PAD, y, MW - 2 * PAD, 50, "i00b")
    bottom_nav(s, "Me", role="advisor")
    return s


def i08_calculator():
    s = phone("I8 Investments: calculator")
    app_bar(s, "Calculator", back="i02", sub="Show a client how their money could grow")
    y = 94
    s.rect(PAD, y, MW - 2 * PAD, 46, fill=CARD, rx=12, stroke=BRAND)
    s.text(PAD + 14, y + 29, "Alpha Income Fund", 14.5, 700, INK)
    s.text(MW - PAD - 14, y + 29, "Change", 13, 600, BRAND, anchor="end")
    y += 58
    rows = [("Today", "UGX 2,000,000"), ("Every month", "UGX 300,000"), ("For", "5 years"),
            ("At", "12% a year (illustration)")]
    s.rect(PAD, y, MW - 2 * PAD, 4 * 42 + 8, fill=CARD, rx=14, stroke=LINE)
    for i, (lab, val) in enumerate(rows):
        ry = y + 4 + i * 42
        if i:
            s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
        s.text(PAD + 14, ry + 27, lab, 13.5, 400, MUTED)
        s.text(MW - PAD - 14, ry + 27, val, 14, 700, INK, anchor="end", maxw=220)
    y += 4 * 42 + 8 + 16
    s.raw('<defs><linearGradient id="fsCalc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#03306A"/>'
          '<stop offset="1" stop-color="#0A5CC0"/></linearGradient></defs>')
    s.rect(PAD, y, MW - 2 * PAD, 218, fill="url(#fsCalc)", rx=20, name="result")
    s.text(PAD + 18, y + 32, "IN 5 YEARS", 11.5, 700, "#B9CCE6", spacing=0.8)
    s.text(PAD + 18, y + 70, "UGX 28.4M", 32, 800, "#FFFFFF")
    s.text(PAD + 18, y + 94, "UGX 20.0M paid in · UGX 8.4M growth", 13, 600, YELLOW, maxw=MW - 2 * PAD - 36)
    bars = [6.1, 10.7, 15.9, 21.8, 28.4]
    bw = (MW - 2 * PAD - 36 - 4 * 14) / 5
    for i, v in enumerate(bars):
        h = 80 * v / bars[-1]
        bx = PAD + 18 + i * (bw + 14)
        s.rect(bx, y + 190 - h, bw, h, fill=YELLOW if i == 4 else "#FFFFFF", rx=6, op=1 if i == 4 else 0.3)
        s.text(bx + bw / 2, y + 208, f"Yr {i + 1}", 11, 600, "#D3E2F4", anchor="middle")
    y += 240
    s.text(PAD, y, "Illustration only: the rate is assumed; real returns vary.", 12, 400, MUTED, maxw=MW - 2 * PAD)
    footer(s, "Share with the client", "i03", icon="send", secondary="Save", sec_target="i03")
    return s


WEB_SCREENS = [d00_sign_in, n00_sign_in, i00a_sign_in, i00_sign_in, i01_overview, i20_field_map, i40_reports, i40b_report_filters, i41_advisor_report,
               i42_export, i21_pipeline, i21b_pipeline_place, i30_add_client, i19_john, i35_edit_john, i31_make_lead,
               i22_sarah, i34_edit_sarah, i32_account_number, i24_paul, i36_edit_paul, i33_another_account,
               i23_accounts, i27_users, i27b_add_user, i28_roles, i26_locations, i26b_add_place, i29_audit]
MOBILE_SCREENS = [m02c_lending_role, d00b_sign_in, d00c_code, n00b_sign_in, n00c_code, i00ab_sign_in, i00c_code, i00b_sign_in, i02_home, i05_clients, i09_add_prospect, i14_prospect, i04_make_lead, i03_record,
                  i10_account_number, i17_edit_client, i15_investor, i16_another_account, i11_calendar,
                  i12_appointment, i07_me, i08_calculator]
