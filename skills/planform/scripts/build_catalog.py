#!/usr/bin/env python3
"""Baut aus einer Katalog-JSON (Themen + Fragen) die interaktive HTML-Seite.

Aufruf:
    python build_catalog.py <katalog.json> <ausgabe.html> [--check]

--check  nur validieren, nichts schreiben.

Die Katalog-JSON ist die Quelle der Wahrheit. Bewahre sie neben der HTML-Datei
auf, damit spätere Katalogversionen Fragen anhängen können, ohne IDs zu ändern.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "template.html"
LETTERS = "abcdefghijklmnopqrstuvwxyz"
ID_RE = re.compile(r"^([A-Z][A-Z0-9]{0,5})-(\d{2,3})$")


def slugify(text: str) -> str:
    text = text.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        text = text.replace(a, b)
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text or "projekt"


def validate(cat: dict) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    for key in ("topics", "questions"):
        if key not in cat:
            errors.append(f"Pflichtfeld '{key}' fehlt.")
    if errors:
        return errors, warnings

    topic_ids = []
    for t in cat["topics"]:
        if not isinstance(t, dict) or not t.get("id") or not t.get("title"):
            errors.append(f"Thema ungültig (braucht id und title): {t!r}")
            continue
        if t["id"] in topic_ids:
            errors.append(f"Themen-ID doppelt: {t['id']}")
        topic_ids.append(t["id"])

    ids = set()
    used_topics = set()
    for i, q in enumerate(cat["questions"]):
        where = q.get("id", f"#{i}")
        qid = q.get("id", "")
        m = ID_RE.match(qid)
        if not m:
            errors.append(f"{where}: ID muss das Format THEMA-NN haben (z. B. ZG-01).")
            continue
        if qid in ids:
            errors.append(f"{qid}: ID doppelt vergeben.")
        ids.add(qid)
        topic = q.get("topic", m.group(1))
        if topic not in topic_ids:
            errors.append(f"{qid}: Thema '{topic}' ist nicht in 'topics' definiert.")
        used_topics.add(topic)
        if not (q.get("q") or "").strip():
            errors.append(f"{qid}: Fragetext 'q' fehlt.")
        if not (q.get("why") or "").strip():
            warnings.append(f"{qid}: 'why' (Warum relevant) fehlt.")
        prio = q.get("prio", "m")
        if prio not in ("b", "m", "l"):
            errors.append(f"{qid}: prio muss b, m oder l sein (ist {prio!r}).")
        typ = q.get("type", "s")
        opts = q.get("opts") or []
        if typ not in ("s", "m"):
            errors.append(f"{qid}: type muss s (Einfachauswahl) oder m (Mehrfachauswahl) sein (ist {typ!r}). "
                          "Reine Freitextfragen gibt es nicht – formuliere typische Antworten als Optionen; "
                          "„Eigene Antwort“ und „Bemerkung“ fügt die Seite automatisch hinzu.")
        if len(opts) < 2:
            errors.append(f"{qid}: braucht mindestens 2 Antwortoptionen.")
        for o in opts:
            if re.fullmatch(r"\s*(sonstige[s]?|andere[s]?|other|eigene antwort|freitext)\s*[:.…]*\s*", str(o), re.I):
                errors.append(f"{qid}: Option {o!r} ist überflüssig – „Eigene Antwort“ ist immer vorhanden.")
        if len(opts) > len(LETTERS):
            errors.append(f"{qid}: zu viele Optionen.")
        rec = q.get("rec") or ""
        for c in rec:
            if c not in LETTERS[: len(opts)]:
                errors.append(f"{qid}: Empfehlung '{c}' verweist auf keine Option.")
        if typ == "s" and len(rec) > 1:
            errors.append(f"{qid}: Einfachauswahl kann nur eine Option empfehlen.")
        if rec and not (q.get("recWhy") or "").strip():
            warnings.append(f"{qid}: Empfehlung ohne Begründung (recWhy).")
        if len(set(rec)) != len(rec):
            errors.append(f"{qid}: Empfehlung enthält doppelte Buchstaben.")

    for q in cat["questions"]:
        for d in q.get("deps") or []:
            if d not in ids:
                errors.append(f"{q.get('id')}: Abhängigkeit '{d}' existiert nicht.")
            if d == q.get("id"):
                errors.append(f"{d}: Frage hängt von sich selbst ab.")
    for t in topic_ids:
        if t not in used_topics:
            warnings.append(f"Thema {t} hat keine Fragen (wird ausgeblendet).")
    return errors, warnings


def make_title(cat: dict) -> str:
    """Titel der Seite. „Planform“ steht immer drin; der Projektname kommt aus `project`.
    Ein expliziter `title` wird respektiert, bekommt aber bei Bedarf das Präfix „Planform“."""
    explicit = (cat.get("title") or "").strip()
    if explicit:
        return explicit if "planform" in explicit.lower() else f"Planform – {explicit}"
    project = (cat.get("project") or "").strip()
    if (cat.get("lang") or "de").lower().startswith("de"):
        return f"Planform Fragenkatalog für {project or 'dein Projekt'}"
    return f"Planform questionnaire for {project or 'your project'}"


def fill_defaults(cat: dict) -> dict:
    cat = dict(cat)
    cat.setdefault("lang", "de")
    cat["title"] = make_title(cat)
    slug = slugify(cat.get("project") or "projekt")
    cat.setdefault("subtitle", "Discovery-Interview" if cat["lang"].startswith("de") else "Discovery interview")
    cat.setdefault("schema", f"planform/{slug}")
    cat.setdefault("catalogVersion", f"{date.today().isoformat()}.1")
    cat.setdefault("storageKey", f"planform.{slug}.v1")
    cat.setdefault("answersPath", "docs/discovery/antworten.json" if cat["lang"].startswith("de") else "docs/discovery/answers.json")
    return cat


def build(cat: dict) -> str:
    tpl = TEMPLATE.read_text(encoding="utf-8")
    data = json.dumps(cat, ensure_ascii=False, separators=(",", ":"))
    # verhindert, dass Inhalte das <script>-Tag schließen
    data = data.replace("</", "<\\/").replace("<!--", "<\\!--")
    page_title = cat["title"]
    for a, b in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;")):
        page_title = page_title.replace(a, b)
    html = tpl.replace("/*__CATALOG_JSON__*/null", data, 1)
    html = html.replace("__PAGE_TITLE__", page_title, 1)
    html = html.replace("__HTML_LANG__", cat["lang"][:2], 1)
    return html


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    check_only = "--check" in argv
    if len(args) < 1 or (not check_only and len(args) < 2):
        print(__doc__)
        return 2
    src = Path(args[0])
    try:
        cat = json.loads(src.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"FEHLER: {src} ist kein gültiges JSON: {e}")
        return 1
    errors, warnings = validate(cat)
    for w in warnings:
        print(f"Warnung: {w}")
    if errors:
        for e in errors:
            print(f"FEHLER: {e}")
        print(f"{len(errors)} Fehler – nichts geschrieben.")
        return 1
    cat = fill_defaults(cat)
    qs = cat["questions"]
    stats = {p: sum(1 for q in qs if q.get("prio", "m") == p) for p in "bml"}
    summary = (f"{len(qs)} Fragen in {len(cat['topics'])} Themen "
               f"(blockierend {stats['b']}, relevant {stats['m']}, später {stats['l']}) · "
               f"Version {cat['catalogVersion']}")
    if check_only:
        print("OK: " + summary)
        return 0
    out = Path(args[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(cat), encoding="utf-8")
    print(f"Geschrieben: {out} – {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
