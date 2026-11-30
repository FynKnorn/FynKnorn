"""Builds the project cards for the profile README (assets/karte-*.webp).

Each card is a small HTML page (title photo, number badge, series, title, key finding),
rendered by headless Chrome on the Windows side and saved as WebP with transparent corners.
Photos and fonts come from the portfolio website (~/code/projekte/portfolio-website/site).

    python karten.py          # Python of an environment with Pillow, e.g. conda env portfolio-website
"""

import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

HIER = Path(__file__).resolve().parent
SITE = Path.home() / "code/projekte/portfolio-website/site"
CHROME = "/mnt/c/Program Files/Google/Chrome/Application/chrome.exe"
# Chrome runs on Windows, so the pages have to sit in a Windows folder while rendering
WINDOWS_TMP = Path("/mnt/c/Users/PC/Desktop/Projekte")
BREITE, HOEHE = 800, 500

# slug, photo (None = gradient), badge, series, title, key finding
HELL = {"krankenhaus"}  # light images get a darker overlay so the white text stays readable
KARTEN = [
    ("stadtentwicklung", "wandel-der-ortsteile-1600.webp", "Nr. 1", "LEIPZIG IN DATEN",
     "Wandel der Ortsteile", "Die Aufwertung wandert durch den Leipziger Osten"),
    ("entsiegelung", "entsiegelung-1600.webp", "Nr. 2", "LEIPZIG IN DATEN",
     "Entsiegelungspotenziale", "2.591 Flächen ließen sich entsiegeln"),
    ("oepnv", "naechtliche-erreichbarkeit-1600.webp", "Nr. 3", "LEIPZIG IN DATEN",
     "Nächtliche Erreichbarkeit", "Nachts dauert der Heimweg 38 statt 28 Minuten"),
    ("sensor", None, "Nr. 4", "LEIPZIG IN DATEN",
     "Luftlage in Leipzig", "Erscheint Anfang 2027"),
    ("krankenhaus", "krankenhausfaelle-1600.webp", "Nr. 1", "GESUNDHEIT IN DATEN",
     "Krankenhausfälle je Kreis", "An Landesgrenzen springen die Fallzahlen"),
]

CSS = f"""
@font-face {{ font-family: Inter; font-weight: 400; src: url(inter-400.woff2); }}
@font-face {{ font-family: Inter; font-weight: 600; src: url(inter-600.woff2); }}
@font-face {{ font-family: SG; font-weight: 700; src: url(space-grotesk-700.woff2); }}
html, body {{ margin: 0; background: transparent; }}
.karte {{ width: {BREITE}px; height: {HOEHE}px; border-radius: 32px; overflow: hidden;
  position: relative; font-family: Inter; }}
.foto {{ position: absolute; inset: 0; background-size: cover; background-position: center; }}
.verlauf {{ background: radial-gradient(circle at 25% 30%, #2a78d6 0, transparent 55%),
  radial-gradient(circle at 80% 75%, #3d5fd0 0, transparent 55%),
  radial-gradient(circle at 85% 15%, #2a8bbd 0, transparent 40%), #17447e; }}
.karte::after {{ content: ""; position: absolute; inset: 0; z-index: 2;
  background: linear-gradient(180deg, rgba(6,16,34,0) 35%, rgba(6,16,34,.88) 100%); }}
.nr {{ position: absolute; z-index: 3; left: 32px; top: 28px; font: 600 24px Inter; color: #fff;
  padding: 7px 20px; border-radius: 99px; background: rgba(6,16,34,.4);
  border: 2px solid rgba(255,255,255,.55); backdrop-filter: blur(6px); }}
.hell::after {{ background: linear-gradient(180deg, rgba(6,16,34,.25) 0%, rgba(6,16,34,.55) 45%,
  rgba(6,16,34,.94) 100%); }}
.text {{ position: absolute; z-index: 3; left: 36px; right: 36px; bottom: 32px; color: #fff; }}
.reihe {{ font: 600 19px Inter; letter-spacing: .12em; opacity: .78; }}
.titel {{ font: 700 50px/1.08 SG; margin: 6px 0 8px; }}
.kern {{ font: 400 26px Inter; opacity: .9; }}
svg {{ position: absolute; z-index: 1; right: 40px; top: 40px; width: 300px; opacity: .35; }}
"""

STERNBILD = ('<svg viewBox="0 0 32 32"><g stroke="#fff" stroke-width=".9"><line x1="8" y1="22" x2="13" y2="12"/>'
             '<line x1="13" y1="12" x2="19" y2="17"/><line x1="19" y1="17" x2="24" y2="9"/>'
             '<line x1="19" y1="17" x2="23" y2="24"/></g><g fill="#fff"><circle cx="8" cy="22" r="1.5"/>'
             '<circle cx="13" cy="12" r="1.8"/><circle cx="19" cy="17" r="2.6"/><circle cx="24" cy="9" r="1.5"/>'
             '<circle cx="23" cy="24" r="1.3"/></g></svg>')


def seite(foto, nr, reihe, titel, kern, hell=False):
    hintergrund = (f'<div class="foto" style="background-image:url({foto})"></div>' if foto
                   else f'<div class="foto verlauf"></div>{STERNBILD}')
    return (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="karte{' hell' if hell else ''}">{hintergrund}'
            f'<div class="nr">{nr}</div><div class="text"><div class="reihe">{reihe}</div>'
            f'<div class="titel">{titel}</div><div class="kern">{kern}</div></div></div>')


def main():
    ziel = HIER / "assets"
    with tempfile.TemporaryDirectory(dir=WINDOWS_TMP, prefix=".karten-") as tmp:
        tmp = Path(tmp)
        for f in ["inter-400.woff2", "inter-600.woff2", "space-grotesk-700.woff2"]:
            shutil.copy(SITE / "schrift" / f, tmp)
        for slug, foto, *text in KARTEN:
            if foto:
                shutil.copy(SITE / "bilder" / foto, tmp)
            (tmp / f"{slug}.html").write_text(seite(foto, *text, hell=slug in HELL), encoding="utf-8")
            png = tmp / f"{slug}.png"
            subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
                            f"--window-size={BREITE},{HOEHE}", "--default-background-color=00000000",
                            "--virtual-time-budget=3000",
                            r"--user-data-dir=C:\Users\PC\AppData\Local\Temp\karten-chrome",
                            f"--screenshot={wsl_zu_windows(png)}", wsl_zu_windows(tmp / f"{slug}.html")],
                           capture_output=True, check=False)
            Image.open(png).save(ziel / f"karte-{slug}.webp", quality=84, method=6)
            print(ziel / f"karte-{slug}.webp")


def wsl_zu_windows(pfad: Path) -> str:
    return subprocess.run(["wslpath", "-w", str(pfad)], capture_output=True, text=True,
                          check=True).stdout.strip()


if __name__ == "__main__":
    main()
