# Skills

[English](README.md) · **Deutsch**

Eine Sammlung eigener Skills für Agenten. Jeder Skill liegt in einem eigenen
Ordner unter `skills/`, die ausführliche Beschreibung mit Bildern unter `docs/<name>/`.

## Übersicht

| | Skill | Beschreibung |
|:-:|---|---|
| <img src="docs/planform/icon.svg" width="40" alt=""> | [**planform**](docs/planform/README.de.md) | Erstellt aus einer Projektidee einen interaktiven Fragenkatalog als HTML-Seite und wertet die Antworten danach in Entscheidungen, Annahmen und Folgefragen aus. |

## Installation

### Mit dem skills-CLI npx

Direkt aus diesem GitHub-Repo, für Claude Code und viele andere Agenten:

```bash
# Listet alle Skills auf
npx skills add https://github.com/devcoda/skills --list

# Auswahl aller Skills
npx skills add https://github.com/devcoda/skills

# einen bestimmten Skill installieren
npx skills add https://github.com/devcoda/skills --skill planform
```

### Manuelle Installation (am Beispiel Claude Code)
Fertige Pakete liegen unter `dist/`. Eine `.skill`-Datei ist ein ZIP-Archiv mit dem Ordner des Skills. Zum Installieren in z.B. Claude Code entpackst du sie in deinen Skills-Ordner:

```bash
unzip dist/<name>.skill -d ~/.claude/skills/
```

Oder in einen gemeinsam genutzten Ordner für mehrere Agenten, der in Claude Code oder einen beliebigen anderen Agenten eingebunden ist:

```bash
unzip dist/<name>.skill -d ~/.agents/skills/
ln -s ~/.agents/skills/<name> ~/.claude/skills/<name>
```

## Aufbau des Repos

```
skills/
├── README.md                Diese Übersicht (Englisch, deutsch: README.de.md)
├── skills/                  Ein Ordner pro Skill – nur, was der Skill zur Laufzeit braucht
│   └── <name>/
│       ├── SKILL.md         Anleitung für Claude
│       └── assets/ scripts/ references/
├── docs/<name>/             README für Menschen, Logo und Screenshots
├── evals/<name>/            Testfälle
├── dist/                    Fertige Pakete (<name>.skill)
├── tools/                   Werkzeuge für alle Skills
│   └── <name>/              Werkzeuge für einen Skill (z. B. README-Screenshots)
└── workspace/               Arbeitsdateien und Testläufe, je Skill ein Ordner (nur lokal, in .gitignore)
```

## Einen Skill paketieren

```bash
python3 tools/package_skill.py <name>
```

Oder alle auf einmal:

```bash
python3 tools/package_skill.py --all
```

Das Skript prüft den Frontmatter der SKILL.md (Name passt zum Ordner, Beschreibung vorhanden) und
schreibt `dist/<name>.skill`. Liegen im Skill-Ordner Dateien, die dort nicht hingehören
(README, Bilder, Testfälle), warnt es.

**Warum README, Bilder und Tests nicht im Skill-Ordner liegen:** `npx skills add` kopiert den ganzen
Ordner `skills/<name>/` in den Skills-Ordner des Nutzers und kennt keine Ignore-Datei. Alles, was
dort liegt, landet also bei jedem, der den Skill installiert – Claude braucht aber nur
`SKILL.md` und die Dateien, auf die sie verweist. Deshalb gehören README und Bilder nach
`docs/<name>/` und Testfälle nach `evals/<name>/`.

## Screenshots aktualisieren

Die README-Screenshots eines Skills erzeugt ein Skript, zum Beispiel für planform:

```bash
python3 tools/planform/create_screenshots.py
```

Es baut einen Beispielkatalog („dein Projekt“, kein echtes Projekt), trägt Beispielantworten ein
und fotografiert die Seite hell und dunkel mit Chrome im Headless-Modus nach `docs/planform/`.
Chrome wird automatisch gesucht, sonst mit `--chrome` oder der Umgebungsvariable `CHROME` angeben.

## Einen neuen Skill hinzufügen

1. Ordner `skills/<name>/` mit einer `SKILL.md` und einer Kopie der `LICENSE` anlegen. Der `name` im Frontmatter muss dem Ordnernamen entsprechen.
2. Die README für Menschen und Bilder nach `docs/<name>/`, Testfälle nach `evals/<name>/`.
3. Mit `python3 tools/package_skill.py <name>` paketieren.
4. Eine Zeile in der Übersicht oben ergänzen.

## Lizenz

[MIT](LICENSE) – jeder Skill-Ordner enthält zusätzlich eine Kopie der Lizenz, damit sie bei der
Installation mitkommt.
