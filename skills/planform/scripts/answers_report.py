#!/usr/bin/env python3
"""Wertet eine exportierte antworten.json gegen die Katalog-JSON aus.

Aufruf:
    python answers_report.py <katalog.json> <antworten.json> [ausgabe.md]

Schreibt eine Markdown-Übersicht nach Themen: Entscheidungen (mit Optionstext),
eigene Antworten, Bemerkungen, bewusst offengelassene Fragen, noch offene Fragen (blockierende
zuerst) und Abweichungen von Claudes Empfehlung. Ohne Ausgabedatei → stdout.
"""
import json
import sys
from pathlib import Path

LETTERS = "abcdefghijklmnopqrstuvwxyz"
PRIO = {"b": "blockierend", "m": "relevant", "l": "später"}


def label(q, v):
    i = LETTERS.find(v)
    opts = q.get("opts") or []
    return opts[i] if 0 <= i < len(opts) else f"?{v}"


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cat = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    ans_doc = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    answers = ans_doc.get("answers", {})
    by_id = {q["id"]: q for q in cat["questions"]}
    title = cat.get("title") or f"Planform Fragenkatalog für {cat.get('project') or 'dein Projekt'}"
    out = [f"# Auswertung: {title}", ""]

    notes = []
    if ans_doc.get("schema") and cat.get("schema") and ans_doc["schema"] != cat["schema"]:
        notes.append(f"Schema der Antworten ({ans_doc['schema']}) passt nicht zum Katalog ({cat['schema']}).")
    if ans_doc.get("catalogVersion") != cat.get("catalogVersion"):
        notes.append(f"Antworten stammen aus Katalogversion {ans_doc.get('catalogVersion')}, "
                     f"aktueller Katalog ist {cat.get('catalogVersion')}.")
    unknown = [i for i in answers if i not in by_id]
    if unknown:
        notes.append("Antworten zu unbekannten IDs (ignoriert): " + ", ".join(unknown))

    n = len(cat["questions"])
    # Version 1 der Seite exportierte Freitext als "text", Version 2 trennt "own" (eigene Antwort) und "remark"
    def is_answered(a):
        if "own" in a or "remark" in a:
            return bool(a.get("values") or (a.get("own") or "").strip())
        return bool(a.get("values") or (a.get("text") or "").strip())
    answered = [i for i, a in answers.items() if i in by_id and is_answered(a)]
    deferred = [i for i, a in answers.items() if i in by_id and i not in answered and a.get("deferred")]
    open_ids = [q["id"] for q in cat["questions"] if q["id"] not in answered and q["id"] not in deferred]
    out += [f"Exportiert: {ans_doc.get('exportedAt', '?')} · Katalogversion {ans_doc.get('catalogVersion', '?')}",
            "", f"**{len(answered)}/{n} beantwortet · {len(deferred)} bewusst offengelassen · {len(open_ids)} offen**", ""]
    if notes:
        out += ["> " + x for x in notes] + [""]

    open_block = [i for i in open_ids if by_id[i].get("prio", "m") == "b"]
    if open_block:
        out += ["## Noch offen und MVP-blockierend", ""]
        out += [f"- **{i}** {by_id[i]['q']}" for i in open_block] + [""]

    deviations = []
    out += ["## Entscheidungen nach Thema", ""]
    for t in cat["topics"]:
        qs = [q for q in cat["questions"] if q.get("topic", q["id"].split("-")[0]) == t["id"]]
        rows = []
        for q in qs:
            a = answers.get(q["id"])
            has_remark = bool(a and (a.get("remark") or "").strip())
            if not a or (q["id"] not in answered + deferred and not has_remark):
                continue
            line = f"- **{q['id']}** {q['q']}"
            vals = a.get("values") or []
            if vals:
                line += "\n  - Auswahl: " + "; ".join(label(q, v) for v in vals)
            if (a.get("own") or "").strip():
                line += "\n  - Eigene Antwort: " + a["own"].strip().replace("\n", "\n    ")
            remark = a.get("remark", a.get("text")) or ""
            if remark.strip():
                line += "\n  - Bemerkung: " + remark.strip().replace("\n", "\n    ")
            if q["id"] in deferred:
                line += "\n  - *Bewusst offengelassen → Annahme dokumentieren*"
            rec = q.get("rec") or ""
            if vals and rec and sorted(vals) != sorted(rec):
                deviations.append(f"- **{q['id']}**: gewählt {', '.join(v.upper() for v in vals)}, "
                                  f"empfohlen {', '.join(c.upper() for c in rec)}")
            rows.append(line)
        if rows:
            out += [f"### {t['title']}", ""] + rows + [""]

    if deviations:
        out += ["## Abweichungen von Claudes Empfehlung", ""] + deviations + [""]
    if deferred:
        out += ["## Bewusst offengelassen (Annahmen nötig)", ""]
        out += [f"- **{i}** {by_id[i]['q']}" for i in deferred] + [""]
    rest = [i for i in open_ids if i not in open_block]
    if rest:
        out += ["## Weitere offene Fragen", ""]
        out += [f"- **{i}** ({PRIO.get(by_id[i].get('prio', 'm'))}) {by_id[i]['q']}" for i in rest] + [""]

    text = "\n".join(out)
    if len(argv) > 2:
        Path(argv[2]).write_text(text, encoding="utf-8")
        print(f"Geschrieben: {argv[2]}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
