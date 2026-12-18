"""Re-render the deck's screenshots from the prototype's SVGs (2x, headless Chrome) and the vector mark."""
import subprocess
from pathlib import Path

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
REPO = Path(r"D:/coding/new wave/fieldsense ai/sales-core-field-force")
IMG = Path(__file__).with_name("img")

SHOTS = {
    "dashboard.png": ("web/01-sales-overview.svg", 1920, 1080),
    "app-home.png": ("mobile/m3-home-sales-agent.svg", 360, 800),
    "app-record.png": ("mobile/m9-florence-client-record-visit-in-progress.svg", 360, 800),
    "app-form.png": ("mobile/m10-kyc-1-personal-details.svg", 360, 800),
    "dist-home.png": ("mobile/d2-distribution-home-sales-rep.svg", 360, 800),
    "dist-order.png": ("mobile/d4-distribution-new-order.svg", 360, 800),
    "ngo-home.png": ("mobile/n2-ngo-home-field-officer.svg", 360, 800),
    "ngo-survey.png": ("mobile/n4-ngo-follow-up-survey.svg", 360, 800),
}

# The mark, the same geometry as _src/kit.py triangle() (36-unit box).
MARK = ('<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 36 36">'
        '<rect x="0" y="0" width="36" height="36" rx="9" fill="#044994"/>'
        '<polyline points="7,28 13.5,21.5 20.5,24.5 28,16" fill="none" stroke="#FFFFFF" stroke-width="2.2" '
        'stroke-linejoin="round" stroke-linecap="round"/>'
        '<circle cx="7" cy="28" r="2.5" fill="#FFFFFF"/><circle cx="13.5" cy="21.5" r="2.5" fill="#FFFFFF"/>'
        '<circle cx="20.5" cy="24.5" r="2.5" fill="#FFFFFF"/>'
        '<path d="M5 18 Q16 15.5 25.5 8.5" fill="none" stroke="#F18514" stroke-width="3.2" stroke-linecap="round"/>'
        '<polygon points="31,4.5 22.5,6 29.5,12.5" fill="#F18514"/></svg>')


def shot(src: Path, out: Path, w: int, h: int, transparent=False):
    args = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
            f"--window-size={w},{h}", f"--screenshot={out}"]
    if transparent:
        args.append("--default-background-color=00000000")
    subprocess.run(args + ["file:///" + str(src).replace("\\", "/")], check=True, capture_output=True, timeout=90)
    print("png", out.name)


(IMG / "mark.svg").write_text(MARK, encoding="utf-8")
shot(IMG / "mark.html", IMG / "mark.png", 512, 512, transparent=True)
for name, (rel, w, h) in SHOTS.items():
    shot(REPO / rel, IMG / name, w, h)
