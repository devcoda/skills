---
name: planform
description: Planform erstellt aus einer Projektbeschreibung einen umfassenden, interaktiven Fragenkatalog als eigenständige HTML-Seite (Discovery-Interview) – mit Themenbereichen, Prioritäten, Antwortoptionen, Claude-Empfehlungen, Abhängigkeiten, Fortschrittsanzeige, lokaler Speicherung sowie JSON-Export/-Import – und wertet die exportierten Antworten danach aus und ergänzt Folgefragen. Verwende diesen Skill immer, wenn jemand „Planform“ nennt oder einen Fragenkatalog, Anforderungs- oder Discovery-Fragebogen, eine Liste offener Fragen, ein Kick-off-/Anforderungsinterview oder „alle Fragen, die wir vor dem Start klären müssen“ zu einem Projekt, einer App-Idee oder einem Produkt haben möchte – auch wenn das Wort „Fragenkatalog“ nicht fällt (z. B. „frag mich alles, was du für die Umsetzung wissen musst“, „was müssen wir vorher entscheiden?“, „requirements questionnaire“). Ebenso, wenn eine antworten.json aus einem solchen Katalog zurückkommt.
license: MIT (siehe LICENSE)
---

# Planform – Fragenkatalog

Der Skill macht aus einer Projektidee einen Fragenkatalog, den die Person in Ruhe im Browser
durcharbeitet, statt Dutzende Fragen im Chat zu beantworten. Jede Frage bietet vorgefertigte
Antworten zum Anklicken (Einfach- oder Mehrfachauswahl), erklärt, warum sie zählt, und schlägt –
wo sinnvoll – eine begründete Empfehlung vor, die erst durch Anklicken zur Entscheidung wird.
Die Antworten kommen als JSON zurück und werden zur Grundlage für Planung und Umsetzung.

Was die Seite bei **jeder** Frage automatisch anbietet (du musst es nicht in die Optionen schreiben):
- **Eigene Antwort** – ein zusätzliches Auswahlfeld mit Textfeld, falls keine Option passt
  (bei Einfachauswahl ersetzt es die gewählte Option, bei Mehrfachauswahl ergänzt es sie),
- **Bemerkung** – ein Notizfeld zu jeder Antwort,
- **„Bewusst offenlassen – mit dokumentierter Annahme weiterarbeiten“** zum Überspringen.
Außerdem: Hell/Dunkel-Umschalter (Automatisch/Hell/Dunkel), Speicherung im localStorage,
JSON-Export und -Import, Markdown-Zusammenfassung, Filter und Fortschritt.

Die Seite selbst (Layout, Filter, Speicherung, Export) ist fertig in `assets/template.html`.
Deine Arbeit ist der **Inhalt**: eine Katalog-JSON mit Themen und Fragen. Das Skript
`scripts/build_catalog.py` prüft sie und setzt sie in die Vorlage ein. Schreibe die HTML-Seite
deshalb nie von Hand – so bleibt jeder Katalog funktional gleich und die Antworten kompatibel.

Es gibt zwei Abläufe:

- **A – Katalog erstellen** aus der Projektbeschreibung im Chat.
- **B – Antworten auswerten**, wenn eine exportierte `antworten.json` zurückkommt, und den
  Katalog bei Bedarf um Folgefragen ergänzen.

---

## A – Katalog erstellen

### 1. Projekt verstehen

Quelle ist die Beschreibung im Chat (inkl. angehängter Texte). Durchsuche kein Repository nach
Inhalten – der Katalog soll die Sicht der Person erfragen, nicht den Code nacherzählen.

Lies die Beschreibung zweimal: einmal für das, was **feststeht** (diese Punkte fragst du nicht
erneut ab, sondern führst sie im Feld `intro` als „Bereits festgelegt: …“ auf), und einmal für
das, was **offen, mehrdeutig oder nur angenommen** ist – daraus entstehen die Fragen. Achte
besonders auf ungeprüfte Annahmen (z. B. „Anbieter X hat eine API“): Frag danach und markiere im
`why`, dass es noch verifiziert werden muss, statt es als Tatsache zu behandeln.

Ist die Beschreibung dünn, erstelle trotzdem den Katalog – genau dafür ist er da. Rückfragen im
Chat nur, wenn völlig unklar ist, um welche Art Projekt es überhaupt geht.

### 2. Themen wählen

Lies `references/themen.md` und gehe sie als Suchraster durch. Wähle die Themen, bei denen es
für dieses Projekt echte Entscheidungen gibt, und benenne sie projektspezifisch („Bild-Upload,
Formate & Referenzbilder“ statt „Dateien & Medien“). Nummeriere die Titel in Lesereihenfolge
(„1. …“, „2. …“): vom Warum (Zielgruppe, Nutzen, Umfang) über das Was (Funktionen) zum Wie
(Sicherheit, Betrieb, Tests, Design).

Kürzel: 2–4 Großbuchstaben, eindeutig, sprechend (ZG, MVP, AU …). Sie werden Teil der Frage-IDs.

### 3. Fragen schreiben

„Alle möglichen Fragen“ heißt: so vollständig, dass nach dem Ausfüllen nichts Wesentliches für
die Umsetzung offen ist. Für ein typisches Software-Produkt sind das meist 60–120 Fragen, für
kleine Vorhaben 25–50. Vollständigkeit entsteht aber durch Abdeckung der Themen, nicht durch
Füllfragen – jede Frage muss eine Entscheidung erzwingen, die das Ergebnis verändert.

Zur Kalibrierung des Niveaus kannst du ein paar Einträge aus `references/beispiel-katalog.json`
lesen (ein realer Katalog mit 112 Fragen). Kopiere keine Fragen daraus, sondern übernimm die Art:
konkret, auf das Projekt bezogen, mit ehrlichen Empfehlungen.

Was eine gute Frage ausmacht:

- **Projektbezogen.** Nenne die Dinge beim Namen, die in der Beschreibung vorkommen („Wie werden
  Referenzbilder im Template abgebildet?“), statt generisch zu bleiben („Wie werden Dateien
  behandelt?“). Generische Fragen fühlen sich wie ein Formular an und liefern dünne Antworten.
- **`why` erklärt die Konsequenz**, nicht die Frage noch einmal: was hängt davon ab, was kostet
  eine falsche Entscheidung („Wirkt sich auf Datenmodell, Berechtigungen und Abrechnung aus.“).
- **Jede Frage hat vorgefertigte Antworten** (2–7 Optionen), und die Person soll in den meisten
  Fällen eine davon anklicken können – das macht das Ausfüllen schnell und die Antworten
  auswertbar. Bei Einfachauswahl (`s`) schließen sich die Optionen gegenseitig aus; bei
  Mehrfachauswahl (`m`) sind sie kombinierbar. Wähle `m`, sobald mehrere Optionen zugleich
  sinnvoll sein können. Beispiele für Produkte oder Dienste mit „z. B.“ kennzeichnen.
- **Keine Option „Sonstiges“, „Andere“ oder „Freitext“** – „Eigene Antwort“ hängt die Seite
  selbst an (das Build-Skript lehnt solche Optionen ab).
- **Auch offene Themen bekommen Optionen.** Reine Freitextfragen gibt es nicht. Wo man früher
  frei gefragt hätte, biete typische Antworten an und überlass den Rest der eigenen Antwort:
  Zahlen als Spannen („unter 10 Std./Woche“, „etwa 20“, „Vollzeit“), Abnahmekriterien als
  Liste typischer Kriterien zum Ankreuzen, Vorbilder als bekannte Produkte mit ihrem Stil,
  Stopp-Kriterien als typische Warnsignale.
- **Empfehlung (`rec` + `recWhy`)**, wenn es einen fachlich begründbaren Standard gibt – in einem
  Satz, der den Kompromiss nennt („Teams verdoppeln Berechtigungsfragen; eine spätere Migration
  ist machbar.“). Keine Empfehlung bei reinen Vorlieben oder Fakten, die nur die Person kennt
  (Budget, verfügbare Zeit, Geschmack). Empfehlungen dürfen keine Fakten erfinden (Preise,
  API-Fähigkeiten) – Unsicheres als „zu verifizieren“ kennzeichnen.
- **Priorität**: `b` = blockiert den Start/MVP (ohne Antwort kann die Umsetzung nicht sinnvoll
  beginnen, oder die Entscheidung ist später teuer umzukehren), `m` = relevant für den MVP,
  aber mit vernünftiger Annahme überbrückbar, `l` = später. Irreversibles (Datenmodell, Auth,
  Rechtsraum, Hosting) eher `b`.
- **`deps`**: Frage-IDs, deren Antwort diese Frage beeinflusst. Sie werden als Sprunglinks
  angezeigt und helfen, in sinnvoller Reihenfolge zu antworten.
- Ton: in der Sprache der Person; auf Deutsch in der Sie-Form, sachlich, ohne Marketing.

### 4. Katalog-JSON schreiben

Format (die `//`-Kommentare dienen nur der Erklärung und gehören nicht in die Datei; Felder
ohne „Pflicht“ sind optional, das Skript setzt sinnvolle Standardwerte):

```json
{
  "project": "Projektname",                        // Name des Projekts, für das der Katalog ist
  "subtitle": "Discovery-Interview",
  "intro": "Bereits festgelegt: … Annahmen: …",
  "lang": "de",                                    // Sprache der Person (de, en, fr, …)
  "catalogVersion": "2026-11-25.1",                // Datum.Laufnummer
  "answersPath": "docs/discovery/antworten.json",
  "topics": [ { "id": "ZG", "title": "1. Zielgruppe, Probleme & Nutzungsszenarien" } ],  // Pflicht
  "questions": [                                   // Pflicht
    { "id": "ZG-01", "prio": "b", "type": "m",
      "q": "Wer sind die primären Nutzer?",
      "why": "Bestimmt Funktionsumfang, Sprache der Oberfläche und Support-Aufwand.",
      "opts": ["Einzelne Kreative", "Freelancer und kleine Agenturen", "Marketing-Teams in Unternehmen"],
      "rec": "ab", "recWhy": "…",
      "deps": [] }
  ]
}
```

- **Titel:** Die Seite heißt automatisch „Planform Fragenkatalog für <project>“ (englisch:
  „Planform questionnaire for <project>“); ohne `project` steht dort „dein Projekt“. „Planform“
  steht immer im Titel – setze deshalb kein eigenes `title`. Nimm als `project` den Namen, den
  die Person ihrem Projekt gibt (z. B. „Tennisclub-App“); nennt sie keinen, leite einen kurzen
  Namen aus der Beschreibung ab.
- `type` ist `s` (Einfachauswahl) oder `m` (Mehrfachauswahl); `opts` ist Pflicht.
- IDs: `KÜRZEL-NN`, fortlaufend je Thema (ZG-01, ZG-02 …).
- `rec` adressiert Optionen über Buchstaben in Listenreihenfolge (a = erste Option). Bei `s`
  höchstens ein Buchstabe.
- **Sprache:** Die Oberfläche bringt Texte für `de` und `en` mit. Für jede andere Sprache
  übersetze die Oberflächentexte und gib sie als Objekt `"ui": {…}` mit – die Schlüssel stehen
  in `assets/template.html` im Objekt `UI_BASE.de` (Platzhalter wie `{p}`, `{n}` beibehalten).
  Einzelne Schlüssel lassen sich so auch für `de`/`en` überschreiben, z. B. `prioB` für
  Nicht-Software-Projekte („Blockiert Start“).

Speicherort: `docs/discovery/fragenkatalog.json` und `docs/discovery/fragenkatalog.html` im
aktuellen Arbeitsverzeichnis, sofern die Person nichts anderes nennt. Die JSON bleibt als Quelle
liegen – Ablauf B braucht sie, um Fragen mit stabilen IDs zu ergänzen.

### 5. Bauen und prüfen

```bash
python <skill-pfad>/scripts/build_catalog.py docs/discovery/fragenkatalog.json docs/discovery/fragenkatalog.html
```

Das Skript prüft IDs, Themen, Optionen, Empfehlungen und Abhängigkeiten und bricht bei Fehlern
ab, ohne etwas zu schreiben. Behebe gemeldete Fehler in der JSON und baue erneut. Warnungen
(z. B. Empfehlung ohne Begründung) ebenfalls beheben, wenn es nicht bewusst so gewollt ist.

Lies danach die Fragenliste noch einmal mit frischem Blick: Fehlt ein Thema, das bei diesem
Projekt typischerweise später wehtut (Löschen, Kosten bei Fehlern, Wegfall eines Dienstes,
Recht)? Gibt es Doppelungen oder Fragen, die die Beschreibung schon beantwortet? Nachbessern,
neu bauen.

### 6. Übergeben

Nenne den Pfad zur HTML-Datei als Link, die Zahl der Fragen (gesamt / blockierend) und erkläre
in zwei, drei Sätzen den Ablauf: im Browser öffnen, beantworten (wird lokal gespeichert),
„Antworten exportieren (JSON)“, Datei unter `answersPath` ablegen oder den Pfad im Chat nennen.
Empfiehl, mit den blockierenden Fragen zu beginnen (Filter „Priorität“).

---

## B – Antworten auswerten

Wenn eine exportierte Antwortdatei zurückkommt:

1. **Dateien finden:** Antwort-JSON (Pfad aus dem Chat oder `answersPath`) und die zugehörige
   Katalog-JSON. Fehlt die Katalog-JSON, frag danach – ohne sie lassen sich die Optionsbuchstaben
   nicht sicher deuten (die Antwortdatei enthält zwar `labels`, aber keine Fragen).
2. **Bericht erzeugen:**
   ```bash
   python <skill-pfad>/scripts/answers_report.py docs/discovery/fragenkatalog.json docs/discovery/antworten.json docs/discovery/auswertung.md
   ```
   Der Bericht listet Entscheidungen nach Thema (gewählte Optionen, eigene Antworten,
   Bemerkungen), offene blockierende Fragen, bewusst offengelassene Fragen und Abweichungen von
   deinen Empfehlungen. Eigene Antworten und Bemerkungen sind oft der wertvollste Teil – sie
   zeigen, wo deine Optionen nicht gepasst haben, und liefern Stoff für Folgefragen. Im Export
   heißen sie `own` und `remark` (ältere Exporte: `text`, wird als Bemerkung gelesen).
3. **Im Chat zusammenfassen:** die wichtigsten Entscheidungen in wenigen Sätzen, dann
   - für jede bewusst offengelassene Frage eine konkrete, begründete **Annahme**, mit der
     weitergearbeitet wird (und die sich später ändern lässt),
   - Widersprüche zwischen Antworten (z. B. „nur Einzelkonten“ und „Teams teilen Templates“),
   - noch offene blockierende Fragen.
   Die Annahmen gehören zusätzlich als Abschnitt „Annahmen“ in `auswertung.md`.
4. **Folgefragen ergänzen**, wenn Antworten neue Entscheidungen aufwerfen (Freitext nennt etwas
   Neues, eine Wahl öffnet einen Zweig, ein Widerspruch muss aufgelöst werden):
   - Neue Fragen an die bestehende Katalog-JSON **anhängen**, mit der nächsten freien Nummer je
     Thema (oder neuem Thema). Bestehende IDs, Fragetexte und die Reihenfolge ihrer Optionen
     nie ändern – sonst passen exportierte Antworten nicht mehr. Neue Optionen nur ans Ende
     einer Liste anhängen.
   - `catalogVersion` hochzählen (gleiches Datum → `.2`, neues Datum → `JJJJ-MM-TT.1`).
   - Neu bauen. Die Person kann ihre bisherige `antworten.json` importieren und sieht nur die
     neuen Fragen als offen (Filter „Status: Offen“). Nenne die neuen IDs im Chat.
