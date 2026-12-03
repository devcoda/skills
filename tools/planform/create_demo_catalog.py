#!/usr/bin/env python3
"""Beispielkatalog „dein Projekt“ für die README-Screenshots von Planform.

Erzeugt einen allgemeinen Katalog mit 40 Fragen in 8 Themen (kein echtes Projekt).
Wird von create_screenshots.py verwendet; direkt aufgerufen schreibt es die JSON auf stdout.
"""
import json

T=[("ZZ","Ziel & Zielgruppe"),("UM","Umfang & Funktionen"),("ZE","Zeitplan & Meilensteine"),("BU","Budget & Ressourcen"),("TE","Team & Zuständigkeiten"),("QU","Qualität & Erfolgskriterien"),("RI","Risiken & Abhängigkeiten"),("BE","Betrieb & Weiterentwicklung")]
Q={
"ZZ":[
 ("b","m","Wer soll das Ergebnis nutzen?","Bestimmt Umfang, Sprache, Support-Aufwand und Gestaltung.",["Nur ich selbst","Ein kleines internes Team","Kunden oder externe Partner","Die breite Öffentlichkeit"],"bc","Ein kleiner, bekannter Nutzerkreis liefert schnelles Feedback, bevor das Ergebnis breit geöffnet wird."),
 ("b","m","Woran merkst du, dass das Projekt erfolgreich war?","Ohne messbares Ziel lässt sich später nicht entscheiden, ob es sich gelohnt hat.",["Zeitersparnis im Alltag","Mehr Umsatz oder Anfragen","Positive Rückmeldungen der Nutzer","Ein konkretes Problem ist gelöst"],"ad","Zeitersparnis und ein gelöstes Problem lassen sich früh und ohne großen Aufwand überprüfen."),
 ("m","s","Wie groß ist das Budget für die erste Version?","Das Budget begrenzt Umfang, Werkzeuge und externe Unterstützung.",["Kein Budget, nur eigene Zeit","Bis 1.000 €","1.000–10.000 €","Mehr als 10.000 €"],"",""),
 ("b","s","Bis wann soll eine erste nutzbare Version stehen?","Der Termin entscheidet, wie viel in die erste Version passt.",["In 2–4 Wochen","In 1–3 Monaten","In 3–6 Monaten","Kein fester Termin"],"b","Ein bis drei Monate reichen für eine schlanke erste Version mit echtem Nutzen."),
 ("m","m","Welches Problem soll vor allem gelöst werden?","Ein klar benanntes Problem verhindert, dass das Projekt zur Ideensammlung wird.",["Abläufe sind zu aufwendig","Informationen sind verstreut","Es fehlt der Überblick","Etwas Neues soll entstehen"],"a","Aufwendige Abläufe sind meist der greifbarste Hebel und lassen sich gut vorher und nachher vergleichen."),
],
}
generic={
"UM":["Welche Funktionen gehören zwingend in die erste Version?","Was ist ausdrücklich nicht Teil des Projekts?","Gibt es bestehende Lösungen, an denen du dich orientierst?","Auf welchen Geräten oder Kanälen soll es funktionieren?","Welche Sprachen werden benötigt?"],
"ZE":["Gibt es feste Termine, die eingehalten werden müssen?","Wie viel Zeit kannst du pro Woche investieren?","Soll in Etappen veröffentlicht werden?","Wann soll Feedback eingeholt werden?","Wie wird mit Verzögerungen umgegangen?"],
"BU":["Wer gibt Ausgaben frei?","Gibt es laufende Kosten, die tragbar sein müssen?","Sollen externe Dienstleister helfen?","Welche Werkzeuge stehen bereits zur Verfügung?","Gibt es Fördermittel oder Sponsoren?"],
"TE":["Wer trifft die finalen Entscheidungen?","Wer arbeitet aktiv mit?","Wie wird im Team kommuniziert?","Wer ist für Rückfragen erreichbar?","Wie werden Aufgaben verteilt?"],
"QU":["Welche Qualität ist für den Start ausreichend?","Wie wird getestet?","Welche Anforderungen an Barrierefreiheit gibt es?","Welche Daten werden verarbeitet?","Wer prüft das Ergebnis vor dem Start?"],
"RI":["Was ist das größte Risiko für das Projekt?","Von wem oder was hängt das Projekt ab?","Was passiert, wenn eine wichtige Person ausfällt?","Gibt es rechtliche Fragen zu klären?","Wie wird mit Änderungswünschen umgegangen?"],
"BE":["Wer kümmert sich nach dem Start um den Betrieb?","Wie werden Fehler gemeldet?","Wie oft soll es Updates geben?","Wie wird der Erfolg nach dem Start gemessen?","Was passiert am Ende der Projektlaufzeit?"],
}
opts=["Ja, klar festgelegt","Teilweise, noch zu präzisieren","Nein, noch offen","Ist für dieses Projekt nicht relevant"]


def make_catalog() -> dict:
    qs=[]
    for tid,_ in T:
      if tid in Q:
        for i,(p,t,q,w,o,r,rw) in enumerate(Q[tid],1):
          d={"id":f"{tid}-{i:02d}","prio":p,"type":t,"q":q,"why":w,"opts":o}
          if r: d["rec"]=r
          if rw: d["recWhy"]=rw
          qs.append(d)
      else:
        for i,q in enumerate(generic[tid],1):
          qs.append({"id":f"{tid}-{i:02d}","prio":"bml"[min(i-1,2)] if i<4 else "l","type":"s","q":q,"why":"Hilft, das Vorhaben realistisch zu planen.","opts":opts})
    cat={"subtitle":"Discovery-Interview","lang":"de","catalogVersion":"2026-11-30.1","topics":[{"id":a,"title":f"{i}. {b}"} for i,(a,b) in enumerate(T,1)],"questions":qs}
    return cat


if __name__ == "__main__":
    print(json.dumps(make_catalog(), ensure_ascii=False, indent=1))
