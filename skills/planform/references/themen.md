# Themenbibliothek für Fragenkataloge

Checkliste möglicher Themenbereiche. Sie ist ein **Suchraster, keine Vorlage**: Gehe sie durch,
übernimm, was für das Projekt zählt, benenne Themen projektspezifisch um (z. B. „Bild-Upload,
Formate & Referenzbilder“ statt „Eingabedaten“), und ergänze Themen, die hier fehlen, sich aber
aus der Beschreibung ergeben. Ein Thema ohne echten Entscheidungsbedarf lässt du weg.

## Inhalt
1. Kern (fast immer)
2. Software-Produkt / Web-App
3. Zusätzlich je nach Projektart
4. Nicht-Software-Projekte
5. Typische Querschnittsfragen, die oft vergessen werden

---

## 1. Kern (fast immer)

| Kürzel | Thema | Worum es geht |
|---|---|---|
| ZG | Zielgruppe, Probleme & Nutzungsszenarien | Wer nutzt es, welches Problem, Kernszenario Tag 1, für sich selbst oder für andere |
| NV | Nutzenversprechen & Erfolgskriterien | Unterschied zu Alternativen/Status quo, messbarer Erfolg, Stopp-Kriterium |
| MVP | Umfang, Ausbaustufen & Ausschlüsse | Erster Ende-zu-Ende-Ablauf, was explizit NICHT, verfügbare Zeit/Budget |
| KO | Kosten, Budget & Monetarisierung | Wer zahlt Betrieb, Limits gegen Kostenexplosion, spätere Bezahlmodelle |
| QA | Qualität, Tests & Abnahme | Abnahmekriterien (Freitext!), Teststrategie, Qualitätsziele |
| DE | Visuelles Design & Tonalität | Wirkung, Vorbilder, Hell/Dunkel, Dichte, Navigation |

## 2. Software-Produkt / Web-App

| Kürzel | Thema | Typische Entscheidungen |
|---|---|---|
| KT | Konten, Rollen & Berechtigungen | Einzelkonten vs. Teams, wer darf sich registrieren, Admin-Oberfläche, Teilen |
| AU | Registrierung, Login & Konto-Lebenszyklus | Anmeldemethoden, MFA, E-Mail-Verifizierung, Recovery, Sitzungsdauer, Kontolöschung |
| DM | Kern-Datenobjekte & Datenmodell | Welche Objekte, Felder, Beziehungen, Versionierung, Archivieren/Löschen |
| OR | Organisation, Suche & Navigation | Kategorien/Tags/Ordner, Volltext/semantische Suche, Favoriten |
| IE | Import, Export & Datenportabilität | Formate, Bulk, DSGVO-Export, Migration aus Altsystemen |
| IN | Integrationen & externe Dienste | Welche APIs, Auth gegenüber Drittanbietern, Verfügbarkeit ungeprüft?, Webhooks |
| AB | Abläufe, Hintergrundjobs & Benachrichtigungen | Synchron/asynchron, Fortschritt, Abbruch, E-Mail/Push, Zeitpläne |
| ER | Fehler, Wiederholungen & Grenzfälle | Retries ohne Doppelkosten, Idempotenz, Rate Limits, Fehlermeldungen, Timeouts |
| UP | Dateien & Medien | Formate, Größenlimits, Verarbeitung (EXIF, Resize), Speicherort, Zugriffsschutz |
| HI | Verlauf, Protokoll & Reproduzierbarkeit | Was wird gespeichert, Aktionen auf Einträgen, Filter |
| SP | Speicherung & Aufbewahrung | Wo, wie lange, Quotas, echtes Löschen inkl. Backups |
| DS | Datenschutz, Recht & Inhalte | Rechtsraum, Einwilligung, AV-Verträge, Rechte an Uploads, Moderation, Cookies/Tracking, Impressum |
| SI | Sicherheit | Secrets-Speicherung, Mandantentrennung, was nie geloggt wird, Audit-Log, Bedrohungen |
| UX | Oberfläche, Mobil, Sprache & Barrierefreiheit | Hauptbereiche, Onboarding, mobile Nutzung, i18n, WCAG-Ziel, leere Zustände |
| TE | Technik-Stack & Architektur | Framework, Datenbank, Hosting-Modell, Monolith vs. Services – nur fragen, wenn nicht schon vorgegeben |
| OP | Betrieb, Hosting & Monitoring | Hosting, Datenbankbetrieb, Backups (RPO/RTO), Monitoring, E-Mail-Versand, CI/CD |
| AN | Analytics & Feedback | Welche Kennzahlen, Feedbackkanal, Datenschutz-freundliche Statistik |
| SU | Support & Kommunikation | Support-Kanal, Dokumentation/Hilfe, Statusseite, Changelog |
| LA | Launch & Go-to-Market | Beta/Einladung, Warteliste, Marketingkanäle, Preisseite |

## 3. Zusätzlich je nach Projektart

- **KI-/LLM-Funktionen**: Anbieter und Modellwahl, BYOK vs. eigener Key, Kostenkontrolle, Halluzinationen/Qualitätssicherung, Prompt-Verwaltung, Datenweitergabe an Modellanbieter, Streaming, Evaluierung.
- **Mobile App**: nativ vs. Cross-Platform vs. PWA, Offline-Fähigkeit, Push, App-Store-Richtlinien, Mindest-OS-Version, Kamera/Standort-Berechtigungen.
- **Marktplatz / Plattform mit zwei Seiten**: Henne-Ei-Problem, Gebührenmodell, Auszahlung, Vertrauen/Bewertungen, Streitfälle, Verifizierung.
- **E-Commerce**: Zahlungsanbieter, Steuern/USt, Versand, Retouren, Lager, Rechnungen, Widerrufsrecht.
- **B2B / SaaS für Unternehmen**: SSO/SAML, Rollen, Rechnungen, SLAs, Datenresidenz, Audit, Sicherheitsfragebögen der Kunden.
- **Internes Tool**: Bestandssysteme, Rechte aus Verzeichnisdienst, Betriebsrat/Mitbestimmung, Migration von Excel/Altsystemen, Ansprechpartner.
- **API / Bibliothek / CLI**: Zielsprachen, Versionierung/Breaking Changes, Auth, Rate Limits, Dokumentation, Lizenz, Distribution.
- **Spiel**: Plattform, Genre/Mechaniken, Monetarisierung, Multiplayer/Netcode, Assets, Jugendschutz.
- **Hardware / IoT**: Stückzahl, Zertifizierung (CE), Firmware-Updates, Konnektivität, Stromversorgung.
- **Content-/Website-Relaunch**: Inhalte-Migration, CMS, SEO/Weiterleitungen, Redaktionsprozess, Mehrsprachigkeit.

## 4. Nicht-Software-Projekte

Gilt die Beschreibung keinem Software-Produkt (Event, Kampagne, Umzug, Forschungsprojekt, Buch …),
nutze den Kern aus Abschnitt 1 und ergänze sinngemäß: Stakeholder & Rollen, Zeitplan & Meilensteine,
Budget & Freigaben, Ressourcen & Dienstleister, Risiken & Plan B, Kommunikation, Recht/Genehmigungen,
Erfolgsmessung & Nachbereitung. Die Prioritäten heißen dann sinngemäß „Blockiert Start“ / „Relevant“ /
„Später“ – passe sie über `ui` (`prioB`, `prioM`, `prioL`) an.

## 5. Querschnittsfragen, die oft vergessen werden

- Was passiert, wenn etwas **gelöscht** wird (Konto, Objekt, abhängige Daten, Backups)?
- Was kostet ein **Fehler** (Doppelaufträge, falsche Abrechnung) und wie wird er verhindert?
- Was, wenn ein **externer Dienst** wegfällt, sein Modell/seine API ändert oder Preise erhöht?
- Wer ist **Betreiber** im rechtlichen Sinn, und wer leistet Support?
- Welche **Annahmen** stecken in der Beschreibung, die noch niemand geprüft hat (z. B. „Anbieter X hat eine API“)?
- Woran erkennt man, dass das Projekt **gestoppt** oder neu ausgerichtet werden sollte?
- Was ist **reversibel** (später leicht änderbar) und was nicht (Datenmodell, Rechtsraum, Auth)? Irreversibles höher priorisieren.
