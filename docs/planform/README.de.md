<p align="center">
  <img src="./logo.svg" alt="Planform – Fragenkatalog für dein Projekt" width="440">
</p>

<p align="center">
  <b>Ein Skill, der aus deiner Projektidee einen interaktiven Fragenkatalog macht –<br>
  und deine Antworten danach in Entscheidungen, Annahmen und Folgefragen übersetzt.</b>
</p>

<p align="center">
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent-Skill-4338ca">
  <img alt="Sprachen" src="https://img.shields.io/badge/Sprache-DE%20%7C%20EN%20%7C%20weitere-4338ca">
  <img alt="Offline" src="https://img.shields.io/badge/HTML-offline%2C%20ohne%20Server-157347">
  <img alt="Export" src="https://img.shields.io/badge/Export-JSON%20%7C%20Markdown-5a6272">
</p>

<p align="center">
  <a href="./README.md">English</a> · <b>Deutsch</b>
</p>

---

## Inhalt

- [Inhalt](#inhalt)
- [Worum es geht](#worum-es-geht)
- [So läuft es ab](#so-läuft-es-ab)
- [Wie die Fragen entstehen](#wie-die-fragen-entstehen)
- [Antworten auswerten und Folgefragen](#antworten-auswerten-und-folgefragen)
- [Installation](#installation)
- [Prompt Beispiele](#prompt-beispiele)
- [Gut zu wissen](#gut-zu-wissen)
- [Lizenz](#lizenz)

## Worum es geht

Bevor ein Projekt gebaut wird, müssen Dutzende Dinge entschieden werden: Zielgruppe, Umfang,
Konten, Datenschutz, Kosten, Betrieb … Diese Fragen im Chat einzeln durchzugehen ist mühsam.

**Planform** erstellt dafür eine eigenständige HTML-Seite, die du in Ruhe im Browser ausfüllst.
Jede Frage ist auf dein Projekt zugeschnitten, bietet Antworten zum Anklicken, erklärt, warum
sie wichtig ist, und hat oft eine begründete Empfehlung von Claude. Die fertigen Antworten gibst
du als JSON-Datei zurück – Claude wertet sie aus und arbeitet damit weiter.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./screenshot-dark.png">
    <img src="./screenshot-light.png" alt="Ein Planform-Fragenkatalog im Browser" width="760">
  </picture>
</p>

## So läuft es ab

1) Beschreibe dein Projekt im Chat und bitte deinen Agenten um die Erstellung eines Fragenkatalogs mit dem planform Skill.
2) Planform wählt passende Themen, schreibt die Fragen und baut die Seite `docs/discovery/fragenkatalog.html`.
3) Öffne die Seite im Browser und beantworte die Fragen.
4) **Exportiere** deine Antworten und lege die Datei als `docs/discovery/antworten.json` ab (oder du nennst den Pfad im Chat).
5) Optional: Bitte deinen Agenten, die Antworten auszuwerten, Widersprüche zu erkennen und ggf. Folgefragen zu stellen.
6) Abschließend kannst du deinen Agenten mit der Umsetzung beauftragen oder du lässt ihn vorab einen Plan erstellen.

Schritt 3) bis 5) kannst du beliebig oft wiederholen: Der ergänzte Katalog übernimmt deine
bisherigen Antworten per Import, neu sind nur die Folgefragen.

## Wie die Fragen entstehen

Planform hat **keinen festen Fragenkatalog**. Das LLM erzeugt die Fragen bei jedem Aufruf neu
aus deiner Beschreibung – nach festen Regeln:

1. **Beschreibung auswerten** – Was schon feststeht, wird nicht noch einmal gefragt, sondern
   oben auf der Seite als „Bereits festgelegt“ aufgeführt. Offene, mehrdeutige oder nur
   angenommene Punkte werden zu Fragen. Ungeprüfte Annahmen („Anbieter X hat eine API“) werden
   als *zu verifizieren* markiert.
2. **Themen wählen** – Der Agent geht eine Checkliste möglicher Themenbereiche durch und nimmt nur
   die, bei denen es für dein Projekt echte Entscheidungen gibt:
   - *Kern:* Zielgruppe, Nutzen und Erfolg, Umfang/MVP, Kosten, Qualität und Abnahme, Design
   - *Software:* Konten und Rollen, Login, Datenmodell, Suche, Import/Export, Integrationen,
     Abläufe, Fehlerfälle, Dateien, Speicherung, Datenschutz, Sicherheit, Oberfläche, Technik,
     Betrieb, Analytics, Support, Launch
   - *Je nach Projektart:* KI-Funktionen, Mobile App, Marktplatz, E-Commerce, B2B/SaaS,
     interne Tools, API/Bibliothek, Spiel, Hardware, Website-Relaunch
   - *Ohne Software* (Event, Kampagne, Forschung …): Stakeholder, Zeitplan, Budget, Ressourcen,
     Risiken, Genehmigungen
3. **Fragen schreiben** – jede mit vorgefertigten Antworten, einer Begründung, einer Priorität
   und – wo es einen fachlich begründbaren Standard gibt – einer Empfehlung.
4. **Lücken prüfen** – zum Schluss sucht der Agent mit dem Skill gezielt nach oft vergessenen Punkten: Was
   passiert beim Löschen? Was kostet ein Fehler? Was, wenn ein externer Dienst wegfällt?

**Wie viele Fragen?**

| Projekt | Typischer Umfang |
|---|---|
| Kleines Vorhaben (Tool, Landingpage, Event) | **25–50 Fragen** |
| Typisches Software-Produkt (Web-App, Mobile App, SaaS) | **60–120 Fragen** |

Vollständigkeit entsteht durch Abdeckung der Themen, nicht durch Füllfragen – jede Frage soll
eine Entscheidung erzwingen, die das Ergebnis verändert.

**Was das bedeutet**

- **Jeder Katalog ist ein Unikat.** Zwei Aufrufe mit derselben Beschreibung ergeben ähnliche,
  aber nicht identische Fragen.
- **Je besser die Beschreibung, desto gezielter die Fragen.** Bei einer knappen Beschreibung
  fragt Planform mehr Grundlagen ab, bei einer ausführlichen geht es schneller ins Detail.
- **Fest ist nur das Format:** Die Seite, das Antwortformat und die Prüfungen sind immer gleich.

**Prioritäten**

| Priorität | Bedeutung |
|---|---|
| 🔴 **MVP-blockierend** | Ohne Antwort kann die Umsetzung nicht sinnvoll beginnen – oder die Entscheidung ist später teuer umzukehren (Datenmodell, Login, Hosting, Rechtsraum). |
| 🟠 **MVP-relevant** | Wichtig, lässt sich aber mit einer vernünftigen Annahme überbrücken. |
| ⚪ **Später** | Kann nach dem ersten Release geklärt werden. |

## Antworten auswerten und Folgefragen

Gib Claude die exportierte Datei, zum Beispiel mit
*„Ich habe den Fragenkatalog ausgefüllt, bitte werte die Antworten aus.“* Planform erstellt dann
`docs/discovery/auswertung.md` mit:

- **Entscheidungen nach Thema** – gewählte Optionen, eigene Antworten, Bemerkungen
- **Widersprüchen** zwischen Antworten (z. B. „Online-Bezahlung ausgeschlossen“ *und*
  „Bezahlung online mit Provision“)
- **Annahmen** für jede bewusst offengelassene Frage – konkret und begründet
- **Offenen blockierenden Fragen** und **Abweichungen** von Claudes Empfehlungen

Ergeben sich neue Entscheidungen, hängt Planform **Folgefragen** an den bestehenden Katalog an.
Bestehende Fragen bleiben unverändert, damit dein bisheriger Export weiter importiert werden kann.

## Installation

**A) Mit dem Skills-CLI npx**

Direkt aus dem GitHub-Repo, für Claude Code und viele andere Agenten:
```bash
npx skills add https://github.com/devcoda/skills --skill planform
```

**oder B) Aus der Paketdatei**

`dist/planform.skill` ist ein ZIP-Archiv mit dem Ordner `planform/`.
Die Befehle unten führst du im Hauptordner des Repos aus.

**Claude Code – für alle deine Projekte**
```bash
unzip dist/planform.skill -d ~/.claude/skills/
```

**Claude Code – nur für ein Projekt** (im Projektordner ausführen)
```bash
unzip /pfad/zum/repo/dist/planform.skill -d .claude/skills/
```

**Gemeinsamer Ordner für mehrere Agenten** – installieren und verlinken:
```bash
unzip dist/planform.skill -d ~/.agents/skills/
ln -s ~/.agents/skills/planform ~/.claude/skills/planform
```

**Claude-App / claude.ai** – die `.skill`-Datei in den Einstellungen unter *Skills* hochladen.

Neue Sitzungen erkennen den Skill automatisch. Direkt aufrufen kannst du ihn mit `/planform`.

## Prompt Beispiele

Planform springt an, sobald du einen Fragenkatalog oder eine Klärung vor dem Projektstart
möchtest – das Wort „Fragenkatalog“ muss nicht fallen:

**Fragenkatalog erstellen lassen**
> Ich möchte für unseren Tennisverein eine Web-App bauen lassen: Platzbuchung, Kurse und
> SEPA-Beiträge. Erstelle mir einen Fragenkatalog mit allem, was wir vorher klären müssen.

> Frag mich alles, was du für die Umsetzung meiner Tracker-App wissen musst.

> I'm planning a mobile app with an AI coach. Put together a questionnaire with every question
> I need to answer before building.

**Die Antworten auswerten, ggf. Folgefragen stellen**
> Hier ist meine antworten.json – werte sie aus und ergänze Folgefragen.

**Plan erstellen und bauen**

> Erstelle einen Plan auf Basis der antworten.json und setze den Plan anschließend um.

Die Sprache des Katalogs folgt deiner Sprache. Deutsch und Englisch sind eingebaut, andere
Sprachen übersetzt das LLM wenn notwendig.

## Gut zu wissen

- **Keine Geheimnisse eintragen.** Passwörter, API-Keys oder Zugangsdaten gehören nicht in den
  Katalog – die Seite warnt, wenn etwas danach aussieht.
- **Antworten liegen im Browser.** Sie bleiben auf diesem Gerät und in diesem Browser. Für einen
  Gerätewechsel oder als Sicherung: exportieren und wieder importieren.
- **Empfehlungen sind Vorschläge.** Erst dein Klick macht daraus eine Entscheidung.
- **Unsicheres wird markiert.** Preise, Fähigkeiten externer Dienste oder Rechtsfragen behandelt
  Planform als *zu verifizieren*, nicht als Tatsache.

## Lizenz

[MIT](../../LICENSE)
