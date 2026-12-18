"""Build every FieldSense AI mockup as SVG (for Adobe XD), write prototype.html, optionally render PNG previews.

    python build.py            # SVGs only
    python build.py --png      # SVGs + PNG previews via headless Chrome
"""
from __future__ import annotations

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import mobile  # noqa: E402
import sectors  # noqa: E402
import invest  # noqa: E402
import theme  # noqa: E402
import web  # noqa: E402
import web2  # noqa: E402


def _order(fn):
    key = fn.__name__.split('_')[0]
    return (int(key[1:3]), key[3:])

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def slug(title: str) -> str:
    import re
    t = title.lower().replace("&", "and").replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


PROTO = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>FieldSense AI · Prototype</title>
<meta name="description" content="Clickable prototype of FieldSense AI, the field force platform from Nexa AI (sample data): the Android field app (prospects, leads, KYC with NIRA ID) and the web console for branch managers and head office.">
<meta name="theme-color" content="#044994">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="FieldSense AI prototype">
<meta property="og:title" content="FieldSense AI: clickable prototype">
<meta property="og:description" content="Prospects, leads generated, KYC completed: route plans with targets, a field app with GPS, and dashboards showing which prospects became clients. Illustrative data.">
<meta property="og:url" content="https://fieldsense-ai.vercel.app/prototype.html">
<meta property="og:image" content="https://fieldsense-ai.vercel.app/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://fieldsense-ai.vercel.app/og-image.png">
<style>
  :root { --bg:#08182E; --bar:#0B2547; --ink:#EAF2F5; --muted:#9FB0C4; --accent:#F18514; }
  html, body { margin:0; height:100%; background:var(--bg); color:var(--ink); font:14px "Segoe UI", system-ui, sans-serif; overflow:hidden; }
  body.fs #stage { inset:0; }
  body.fs #bar { transform:translateY(100%); transition:transform .25s; }
  body.fs.peek #bar { transform:none; }
  #stage { position:absolute; inset:0 0 44px 0; display:flex; align-items:center; justify-content:center; }
  #frame { position:relative; }
  #frame.mobile { border:10px solid #0A101C; border-radius:36px; box-shadow:0 0 0 2px #333; overflow:hidden; }
  #frame img { display:block; width:100%; height:100%; user-select:none; -webkit-user-drag:none; transition:opacity .15s; }
  #frame.loading img { opacity:.25; }
  #msg { position:absolute; inset:0; display:none; align-items:center; justify-content:center; text-align:center; color:#fff; background:rgba(20,20,43,.85); font-size:15px; padding:20px; }
  #frame.failed #msg { display:flex; }
  #ready { color:var(--muted); font-size:12.5px; }
  .hot { position:absolute; cursor:pointer; border-radius:6px; }
  .flash .hot, .show .hot { background:rgba(251,212,5,.20); outline:2px solid rgba(251,212,5,.85); }
  .flash .hot { transition:background .6s, outline-color .6s; }
  #bar { position:absolute; left:0; right:0; bottom:0; height:44px; background:var(--bar); display:flex; align-items:center; gap:10px; padding:0 14px; }
  #bar button, #bar select { background:#1F3354; color:var(--ink); border:1px solid #2E4A73; border-radius:6px; height:30px; padding:0 10px; font:inherit; cursor:pointer; }
  #bar select { max-width:340px; }
  #bar .sp { flex:1; }
  #bar button.on { background:var(--accent); color:#0F1726; border-color:var(--accent); font-weight:600; }
  #bar > * { white-space:nowrap; flex-shrink:0; }
  #bar .hint { overflow:hidden; text-overflow:ellipsis; flex-shrink:1; min-width:0; }
  @media (max-width:1500px) { #bar .hint { display:none; } }
  /* phones */
  #rotate { position:absolute; left:50%; bottom:52px; transform:translateX(-50%); background:#1F3354; color:var(--ink); font-size:12.5px; padding:6px 12px; border-radius:999px; display:none; white-space:nowrap; }
  body.small.portrait.webscreen #rotate { display:block; }
  @media (max-width:760px) {
    #bar { gap:6px; padding:0 8px; }
    #bar .pill, #bar #ready, #bar .sp, #bar .long { display:none; }
    #bar select { flex:1 1 auto; min-width:0; max-width:none; }
    #bar button { padding:0 9px; }
    #frame.mobile { border:0; border-radius:0; box-shadow:none; }
  }
  #bar .hint { color:var(--muted); font-size:12.5px; }
  #bar .pill { color:#0F1726; background:var(--accent); border-radius:10px; padding:1px 8px; font-weight:600; font-size:12px; }
</style></head><body>
<div id="stage"><div id="frame"><img id="img" alt=""><div id="msg">This screen could not load. Check the internet connection, then press → or pick it again.</div></div></div>
<div id="rotate">Turn your phone sideways for the web screens</div>
<div id="bar">
  <button id="prev" title="Previous (←)">&#8592;</button>
  <select id="sector" title="Sector: the same FieldSense AI core, set up for each kind of client"><option value="lending">Lending</option><option value="distribution">Distribution</option><option value="ngo">NGO</option><option value="investments">Investments</option></select>
  <select id="pick"></select>
  <button id="next" title="Next (→)">&#8594;</button>
  <button id="web">Web<span class="long"> console</span></button><button id="mob">Agent<span class="long"> app (Android)</span></button>
  <button id="fs" title="Full screen (F) · Esc to exit">&#x26F6;<span class="long"> Full screen</span></button>
  <span id="ready"></span><span class="sp"></span>
  <span class="hint">← → keys · H hotspots · F full screen · D dark mode · Esc exit</span>
  <span class="pill">Illustrative data</span>
</div>
<script>
const SCREENS = __DATA__;
const AUTO = { m01: ['m02', 1800] };  // splash moves on by itself
let order = [];
// The sector switch: the arrows, the screen list and the Web / App buttons stay inside one sector.
const START = { lending: ['w00', 'm01'], distribution: ['d00', 'd00b'], ngo: ['n00', 'n00b'], investments: ['i00', 'i00b'] };
let sector = null;
function setSector(sec) {
  if (sec === sector) return;
  sector = sec; document.getElementById('sector').value = sec;
  // Shared platform screens (locations, users, reports, targets, plans, field map) belong to every sector.
  const mine = SCREENS.filter(s => s.sector === sec || s.sector === 'core');
  order = mine.map(s => s.key);
  pick.innerHTML = '';
  mine.forEach(s => { const o = document.createElement('option');
    o.value = s.key; o.textContent = s.title; pick.appendChild(o); });
}
const byKey = Object.fromEntries(SCREENS.map(s => [s.key, s]));
// Download every screen up front so the walkthrough keeps working if the connection drops.
let theme = 'light';
try { theme = localStorage.getItem('fieldsense-theme') || 'light'; } catch (e) {}
const srcOf = s => theme === 'dark' ? s.src.replace(/^(web|mobile)\//, '$1-dark/') : s.src;
const CACHE = {}; let loaded = 0;
function preload() {
  loaded = 0;
  SCREENS.forEach(s => {
    const im = new Image();
    im.onload = () => { loaded++; document.getElementById('ready').textContent =
      loaded === SCREENS.length ? '✓ Offline-ready' : `Loading ${loaded}/${SCREENS.length}…`; };
    im.src = srcOf(s); CACHE[theme + s.key] = im;
  });
}
preload();
const img = document.getElementById('img'), frame = document.getElementById('frame'), pick = document.getElementById('pick');
let cur = null, showAll = location.search.includes('show');
function fit() {
  if (!cur) return;
  const s = byKey[cur], st = document.getElementById('stage');
  const small = innerWidth <= 760;
  document.body.classList.toggle('small', small);
  document.body.classList.toggle('portrait', innerHeight > innerWidth);
  document.body.classList.toggle('webscreen', !s.mobile);
  const pad = small ? 0 : (s.mobile ? 60 : 16), bw = (s.mobile && !small) ? 20 : 0;
  const k = Math.min((st.clientWidth - pad) / s.w, (st.clientHeight - pad) / s.h, small ? 3 : (s.mobile ? 1.1 : 1));
  frame.style.width = (s.w * k + bw) + 'px'; frame.style.height = (s.h * k + bw) + 'px';
}
const hist = [];   // screens visited, so app back arrows return to where you came from
function back(fallback) { const prev = hist.pop(); go(prev && byKey[prev] ? prev : fallback, true, false); }
// "Up" ends a flow (a wizard's Done): back to the record it started from, dropping the steps from the history, so
// Back from the record does not walk through the wizard again. A family is the key's first three characters.
function up(key) { const fam = key.slice(0, 3); let i = hist.length - 1;
  while (i >= 0 && hist[i].slice(0, 3) !== fam) i--; if (i >= 0) hist.length = i; go(key, true, false); }
function go(key, push = true, record = true) {
  if (!byKey[key]) key = order[0] || 'w00';
  const sec = byKey[key].sector;
  setSector(sec === 'core' ? (sector || 'lending') : sec);
  if (record && cur && cur !== key) { hist.push(cur); if (hist.length > 60) hist.shift(); }
  cur = key; const s = byKey[key];
  frame.className = s.mobile ? 'mobile' : ''; if (showAll) frame.classList.add('show');
  const cached = CACHE[theme + key];
  if (cached && cached.complete && cached.naturalWidth) { img.src = cached.src; }
  else {
    frame.classList.add('loading');
    img.onload = () => frame.classList.remove('loading', 'failed');
    img.onerror = () => { frame.classList.remove('loading'); frame.classList.add('failed'); };
    img.src = srcOf(s);
  }
  frame.querySelectorAll('.hot').forEach(h => h.remove());
  s.links.forEach(([x, y, w, h, t]) => {
    const isBack = t.startsWith('!back:'), isTab = t.startsWith('!tab:'), isUp = t.startsWith('!up:');
    const dest = isTab ? t.slice(5) : (isUp ? t.slice(4) : t);
    if (t !== '!theme' && !isBack && !byKey[dest]) return;
    const a = document.createElement('div'); a.className = 'hot';
    a.title = t === '!theme' ? 'Light / dark mode' : (isBack ? 'Back' : byKey[dest].title);
    Object.assign(a.style, { left: x / s.w * 100 + '%', top: y / s.h * 100 + '%', width: w / s.w * 100 + '%', height: h / s.h * 100 + '%' });
    a.onclick = e => { e.stopPropagation(); if (t === '!theme') toggleTheme(); else if (isBack) back(t.slice(6));
      else if (isTab) go(dest, true, false); else if (isUp) up(dest); else go(t); };
    frame.appendChild(a);
  });
  pick.value = key; fit();
  document.getElementById('web').classList.toggle('on', !s.mobile);
  document.getElementById('mob').classList.toggle('on', s.mobile);
  clearTimeout(window._auto); if (AUTO[key]) window._auto = setTimeout(() => go(AUTO[key][0]), AUTO[key][1]);
  if (push) history.replaceState(null, '', '#' + key);
}
frame.addEventListener('click', () => { frame.classList.add('flash'); setTimeout(() => frame.classList.remove('flash'), 700); });
function step(d) { const i = order.indexOf(cur); go(order[(i + d + order.length) % order.length]); }
document.getElementById('prev').onclick = () => step(-1);
document.getElementById('next').onclick = () => step(1);
document.getElementById('web').onclick = () => go(START[sector][0]);
document.getElementById('mob').onclick = () => go(START[sector][1]);
document.getElementById('sector').onchange = e => go(START[e.target.value][innerWidth <= 760 ? 1 : 0]);
pick.onchange = () => go(pick.value);
addEventListener('keydown', e => {
  if (e.key === 'ArrowRight') step(1); else if (e.key === 'ArrowLeft') step(-1);
  else if (e.key.toLowerCase() === 'h') { showAll = !showAll; frame.classList.toggle('show', showAll); }
});
// the moon buttons in the console's top bar and on the app's Me screen switch light / dark
function toggleTheme() {
  theme = theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('fieldsense-theme', theme); } catch (e) {}
  preload(); go(cur, false);
}
addEventListener('keydown', e => { if (e.key.toLowerCase() === 'd' && e.target.tagName !== 'SELECT') toggleTheme(); });
const fsBtn = document.getElementById('fs');
function toggleFs() { document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen(); }
fsBtn.onclick = toggleFs;
document.addEventListener('fullscreenchange', () => {
  const on = !!document.fullscreenElement;
  document.body.classList.toggle('fs', on);
  fsBtn.innerHTML = on ? '&#x2715; Exit full screen' : '&#x26F6; Full screen';
  setTimeout(fit, 50);
});
// in full screen the bar hides; move the mouse to the bottom edge to bring it back
addEventListener('mousemove', e => document.body.classList.toggle('peek', e.clientY > innerHeight - 70));
addEventListener('keydown', e => { if (e.key.toLowerCase() === 'f' && e.target.tagName !== 'SELECT') toggleFs(); });
addEventListener('resize', fit);
go(location.hash.slice(1) || (innerWidth <= 760 ? 'm01' : 'w00'), false);
</script></body></html>
"""


def write_prototype(built):
    import json
    sector_of = {"d": "distribution", "n": "ngo", "i": "investments"}
    data = [{"key": key, "title": title, "src": f"{folder}/{name}.svg", "w": w, "h": h, "mobile": folder == "mobile",
             "sector": "core" if key in sectors.CORE_KEYS else sector_of.get(key[0], "lending"), "links": links}
            for folder, name, w, h, path, key, title, links in built]
    # Each industry has its own sign-in with its chip selected (w00, d00, n00, i00 and the app's m02, d00b, n00b,
    # i00b); every industry signs out to its own. Alpha's own sign-ins (i00a, i00ab: no chips) are only in alpha.html,
    # where they take the keys i00 and i00b (18 Dec 2026).
    alpha_keys = {"i00a": "i00", "i00ab": "i00b"}
    proto = [d for d in data if d["key"] not in alpha_keys]
    with open(os.path.join(OUT, "prototype.html"), "w", encoding="utf-8") as f:
        f.write(PROTO.replace("__DATA__", json.dumps(proto)))
    print("prototype.html", sum(len(d["links"]) for d in proto), "hotspots")
    check_industries(proto)
    ren = lambda k: alpha_keys.get(k, k)
    alpha = [dict(d, key=ren(d["key"]), links=[[*l[:4], ren(l[4])] for l in d["links"]])
             for d in data if d["sector"] == "investments" and d["key"] not in alpha_keys.values()]
    write_alpha(alpha)


SIGN_INS = {"w00", "d00", "n00", "i00", "m02", "d00b", "n00b", "i00b", "m01"}


def check_industries(data):
    """No link may leave its industry except between the sign-ins (the chips): the developer found Distribution's
    Users opening Lending's (18 Dec 2026). Prints every crossing; a build with one is not ready to push."""
    import re
    sec = {d["key"]: d["sector"] for d in data}
    bad = sorted({(d["key"], t) for d in data for l in d["links"]
                  for t in [re.sub(r"^!(back|tab|up):", "", l[-1])] if t in sec and sec[t] != d["sector"]
                  and not (d["key"] in SIGN_INS and t in SIGN_INS)})
    print("Industry check:", "no link leaves its industry." if not bad else f"{len(bad)} crossings: {bad}")
    check_back(data)


def check_back(data):
    """On the app, two screens must not open each other as new screens: Save and Cancel go back ("!back:"), or Back
    lands on the form again (18 Dec 2026: Open another account > Save > Back showed the form). Tab roots and the
    sign-ins may."""
    roots = {k for items in mobile.NAV_ITEMS.values() for _, _, k in items} | SIGN_INS
    push = {(d["key"], l[-1]) for d in data if d["mobile"] for l in d["links"] if not l[-1].startswith("!")}
    bad = sorted({tuple(sorted(p)) for p in push if p[0] != p[1] and (p[1], p[0]) in push and not ({*p} & roots)})
    print("Back check:", "every form returns with Back." if not bad else f"{len(bad)} pairs open each other: {bad}")


def write_alpha(data):
    """alpha.html: the Alpha edition (18 Dec 2026). Only the Investments screens, opened on their overview, with no
    sector selector: Eisah asked for a demo that speaks to Alpha's business, "not NGO, Distribution, Loan". The same
    viewer as prototype.html; kept out of search engines."""
    import json
    page = PROTO.replace("__DATA__", json.dumps(data))
    reps = [
        ("<title>FieldSense AI · Prototype</title>", "<title>FieldSense AI for Alpha · Prototype</title>\n"
         '<meta name="robots" content="noindex, nofollow">'),
        ('<select id="sector" title="Sector: the same FieldSense AI core, set up for each kind of client">',
         '<select id="sector" style="display:none">'),
        ("go(location.hash.slice(1) || (innerWidth <= 760 ? 'm01' : 'w00'), false);",
         "go(location.hash.slice(1) || (innerWidth <= 760 ? 'i00b' : 'i00'), false);"),
        ("if (!byKey[key]) key = order[0] || 'w00';", "if (!byKey[key]) key = order[0] || 'i00';"),
        ("setSector(sec === 'core' ? (sector || 'lending') : sec);", "setSector(sec === 'core' ? (sector || 'investments') : sec);"),
        ("Agent<span class=\"long\"> app (Android)</span>", "Advisor<span class=\"long\"> app (Android)</span>"),
    ]
    for a, b in reps:
        assert a in page, a
        page = page.replace(a, b)
    with open(os.path.join(OUT, "alpha.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print("alpha.html", len(data), "screens")


def main():
    png = "--png" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    built = []
    # Lending (the worked example) first, then each sector's screens (sectors.py: d.. Distribution, n.. NGO).
    for folder, fns in (("web", sorted(web.SCREENS + web2.SCREENS, key=_order) + sectors.WEB_SCREENS
                        + invest.WEB_SCREENS),
                        ("mobile", mobile.SCREENS + sectors.MOBILE_SCREENS + invest.MOBILE_SCREENS)):
        os.makedirs(os.path.join(OUT, folder), exist_ok=True)
        for fn in fns:
            if only and not any(o in fn.__name__ for o in only):
                continue
            s = fn()
            name = slug(s.title)
            path = os.path.join(OUT, folder, name + ".svg")
            s.save(path)
            os.makedirs(os.path.join(OUT, folder + "-dark"), exist_ok=True)
            with open(os.path.join(OUT, folder + "-dark", name + ".svg"), "w", encoding="utf-8") as f:
                f.write(theme.dark_svg(s.svg()))
            built.append((folder, name, s.w, s.h, path, fn.__name__.split('_')[0], s.title, s.links))
            print(f"{folder}/{name}.svg  {os.path.getsize(path) // 1024} KB")
    if not only:
        write_prototype(built)
        # Every full build measures every text: past the screen's edge, out of its box, or into another text.
        import check_text
        problems = check_text.check(check_text.all_screens())
        print("\n".join(problems) if problems else "Text check: no problems.")
    if png:
        prev = os.path.join(OUT, "_previews")
        os.makedirs(prev, exist_ok=True)
        for folder, name, w, h, path, *_ in built:
            out = os.path.join(prev, f"{folder}-{name}.png")
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            f"--window-size={w},{h}", f"--screenshot={out}", "file:///" + path.replace("\\", "/")],
                           capture_output=True, timeout=60)
            print("png", out)


if __name__ == "__main__":
    main()
