#!/usr/bin/env python3
"""Erzeugt die README-Screenshots von Planform (hell und dunkel).

Aufruf:
    python3 create_screenshots.py            # Höhe 1452 px
    python3 create_screenshots.py --height 1600
    python3 create_screenshots.py --chrome /pfad/zu/chrome
    python3 create_screenshots.py --planform-dir /pfad/zum/planform-skill

Ablauf: Beispielkatalog „dein Projekt“ erzeugen, mit skills/planform/scripts/build_catalog.py
zur Seite bauen, Beispielantworten und Theme in den localStorage setzen, Hinweisboxen ausblenden,
das erste Thema aufklappen und mit Chrome im Headless-Modus fotografieren.
Der Planform-Skill wird im Repo oder unter ~/.agents/skills/planform gesucht.
Ergebnis: docs/planform/screenshot-light.png und docs/planform/screenshot-dark.png,
im Repo-Hauptordner bzw. bei eigenständiger Nutzung neben diesem Skript.

Chrome wird gesucht in: --chrome, Umgebungsvariable CHROME, Playwright-Cache
(chrome-headless-shell oder Chromium), installiertem Google Chrome / Chromium.
"""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
REPO_SKILL = REPO_ROOT / "skills" / "planform"
ROOT = REPO_ROOT if (REPO_SKILL / "scripts" / "build_catalog.py").is_file() else HERE

from create_demo_catalog import make_catalog

OUT = ROOT / "docs" / "planform"
WIDTH = 1080

# Beispielantworten: v = Optionsbuchstaben, oc/o = eigene Antwort, t = Bemerkung, d = bewusst offen
STATE = {
    "ZZ-01": {"v": ["b", "c"], "oc": False, "o": "", "t": "Erst intern testen, dann für Kunden öffnen", "d": False},
    "ZZ-02": {"v": ["a"], "oc": True, "o": "Weniger Rückfragen per Mail", "t": "", "d": False},
    "ZZ-03": {"v": [], "oc": False, "o": "", "t": "Annahme: unter 1.000 €, wird noch mit der Geschäftsführung geklärt", "d": True},
    "ZZ-04": {"v": ["b"], "oc": False, "o": "", "t": "", "d": False},
    "ZZ-05": {"v": ["a"], "oc": False, "o": "", "t": "", "d": False},
}


def find_chrome(explicit: str | None) -> str:
    candidates = [explicit, os.environ.get("CHROME")]
    caches = [Path.home() / "Library/Caches/ms-playwright", Path.home() / ".cache/ms-playwright"]
    for c in caches:
        candidates += sorted(glob.glob(str(c / "chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell")), reverse=True)
        candidates += sorted(glob.glob(str(c / "chromium-*/chrome-*/Chromium.app/Contents/MacOS/Chromium")), reverse=True)
        candidates += sorted(glob.glob(str(c / "chromium-*/chrome-linux/chrome")), reverse=True)
    candidates += [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
    ]
    for c in candidates:
        if c and Path(c).is_file():
            return c
    sys.exit("FEHLER: Kein Chrome gefunden. Mit --chrome oder der Umgebungsvariable CHROME angeben.")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--height", type=int, default=1452, help="Höhe der Screenshots in px (Standard 1452)")
    ap.add_argument("--chrome", help="Pfad zu Chrome oder chrome-headless-shell")
    ap.add_argument("--planform-dir", type=Path, help="Pfad zum Planform-Skill")
    args = ap.parse_args()

    skill_dir = args.planform_dir or (REPO_SKILL if ROOT == REPO_ROOT else Path.home() / ".agents" / "skills" / "planform")
    scripts = skill_dir.expanduser() / "scripts"
    if not (scripts / "build_catalog.py").is_file():
        ap.error(f"Planform-Builder nicht gefunden: {scripts / 'build_catalog.py'}. Mit --planform-dir den Skill-Pfad angeben.")
    sys.path.insert(0, str(scripts))
    import build_catalog

    chrome = find_chrome(args.chrome)
    cat = make_catalog()
    errors, _warnings = build_catalog.validate(cat)
    if errors:
        for e in errors:
            print(f"FEHLER: {e}")
        return 1
    cat = build_catalog.fill_defaults(cat)
    html = build_catalog.build(cat)
    key = cat["storageKey"]
    OUT.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for theme in ("light", "dark"):
            answers = json.dumps({"schemaVersion": 2, "answers": STATE})
            inject = (f"<script>localStorage.setItem({json.dumps(key)},{json.dumps(answers)});"
                      f"localStorage.setItem({json.dumps(key + '.theme')},{json.dumps(theme)});</script>")
            post = ("<style>main>.notice{display:none!important}</style>"
                    "<script>document.getElementById('sec-ZZ').open=true;</script>")
            page = html.replace("<head>", "<head>" + inject, 1).replace("</body>", post + "</body>", 1)
            src = tmp / f"shot-{theme}.html"
            src.write_text(page, encoding="utf-8")
            out = OUT / f"screenshot-{theme}.png"
            subprocess.run([chrome, "--headless", "--disable-gpu", "--hide-scrollbars",
                            f"--window-size={WIDTH},{args.height}", "--force-device-scale-factor=1",
                            f"--screenshot={out}", f"--user-data-dir={tmp / ('profile-' + theme)}",
                            src.as_uri()], check=True, capture_output=True)
            print(f"Geschrieben: {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
