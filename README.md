# QuizQuelle – Live-Quiz ohne eigenen Server

Eine einzige `index.html`. Host und Spieler verbinden sich über einen öffentlichen MQTT-Broker (WebSocket).
Deshalb funktioniert der Beitritt aus **jedem Netzwerk** (WLAN, Mobilfunk, anderes Land). Ein eigener Server
oder ein Backend ist nicht nötig.

## Einmalig einrichten (GitHub Pages)

1. Auf GitHub ein neues öffentliches Repository anlegen, `QuizQuelle`.
2. `index.html` hochladen (README, Beispiel und Skript sind optional).
3. Settings → Pages → Source: „Deploy from a branch“, Branch `main`, Ordner `/ (root)` → Save.
4. Nach ~1 Minute läuft die Seite unter `https://jonathan-schweers.github.io/QuizQuelle/`.

Danach musst du **nie wieder neu deployen**. Das Quiz steckt im Link oder wird beim Hosten geladen.

## Ein Quiz spielen

**Host (Beamer/Laptop):** Seite öffnen → Quiz-JSON laden (Datei, Einfügen oder Host-Link) → „Lobby öffnen“.
Angezeigt werden Raum-Code und QR-Code.

**Spieler (Handy):** QR-Code scannen oder Seite öffnen und den Code eingeben. Frage und Antworten erscheinen
auch auf dem Handy, deshalb können Spieler auch remote ohne Blick auf den Beamer mitspielen.

## Quiz mit einer KI erstellen

**Direkt auf der Seite:** „✦ Quiz mit KI erstellen“ nutzt Google Gemini mit einem kostenlosen API-Schlüssel von
[aistudio.google.com/apikey](https://aistudio.google.com/apikey). Der Schlüssel bleibt im Browser (`localStorage`).

**Oder von Hand:** Lass dir das Quiz von einer beliebigen KI im Quiz-Format unten schreiben und füge die Antwort auf der Startseite ein.
Text vor oder nach dem JSON und Markdown-Codeblöcke stören nicht.

**Bilder:** Statt einer Bild-URL kann eine Frage `image_search` mit einem englischen Wikipedia-Artikeltitel enthalten.
Die Seite holt dann automatisch ein echtes Bild von Wikipedia. KIs erfinden Bild-URLs sonst häufig.

## Weitere Funktionen

- **Sprache:** Umschalter DE | EN oben rechts. Auf Englisch heißt die Seite „QuizQuarry“.
- **Quiz-Editor:** „✎ Quiz-Editor“ öffnet ein großes Fenster mit Fragenliste, Bearbeitung und Live-Vorschau
  (Beamer/Handy). Geladene JSON-Quizze und Gemini-Quizze öffnen automatisch im Editor. Entwürfe werden im Browser gespeichert.
- **Avatare:** Spieler gestalten beim Beitreten einen Avatar (DiceBear-Stil „Adventurer“ von Lisa Wischofsky,
  CC BY 4.0) mit 40 Farbfeldern für Hintergrund, Haare und Haut, maskulin/feminin und ↻ zum Neu-Würfeln.

## Quiz-Format

```json
{
  "title": "Mein Quiz",
  "questions": [
    { "q": "Frage?", "answers": ["A", "B", "C", "D"], "correct": 2, "time": 20 },
    { "q": "Mehrere richtig?", "answers": ["A", "B", "C"], "correct": [0, 2] },
    { "q": "Wahr oder falsch?", "answers": ["Richtig", "Falsch"], "correct": 0, "image_search": "Eiffel Tower" }
  ]
}
```

- `answers`: 2–4 Antworten. `correct`: Index ab **0** (oder eine Liste davon)
- `time`: Sekunden (Standard 20, 5–240)
- `img`: Bild-URL, oder `image_search`: Wikipedia-Titel, das Bild wird automatisch gesucht
- Punkte: bis 1000 pro Frage, schnellere richtige Antworten bekommen mehr

## Drei Wege, ein Quiz zu laden

| Weg | Wie |
|---|---|
| Host-Link | `…/QuizQuelle/#quiz=…`: Das komprimierte Quiz steckt im Link. In der App erzeugen („Host-Link…“) oder mit `python3 make_link.py quiz.json https://jonathan-schweers.github.io/QuizQuelle/` |
| Datei im Repo | `quizze/mathe.json` ins Repo legen → `…/QuizQuelle/?quiz=quizze/mathe.json` |
| Ad hoc | JSON in das Textfeld einfügen oder Datei wählen |

Der Hash-Teil (`#quiz=…`) wird nie an einen Server geschickt. Spieler sehen die richtigen Antworten erst bei der Auflösung.

## Gut zu wissen

- **Broker:** Der Host probiert HiveMQ, dann EMQX, dann test.mosquitto.org. Die erste Ziffer des Codes sagt den Spielern, welcher Broker benutzt wird.
- **Öffentlich:** Die Nachrichten laufen unverschlüsselt über einen öffentlichen Broker. Wer den Code kennt, kann theoretisch mitlesen. Für Quizze ist das in Ordnung, für vertrauliche Inhalte nicht.
- **Host-Tab offen lassen:** Der Host-Browser ist der „Server“. Wird er geschlossen, ist das Spiel vorbei.
- **Reconnect:** Lädt ein Spieler neu oder verliert kurz das Netz, kommt er mit demselben Punktestand zurück (gleicher Tab).
- **Firmen-/Schul-WLAN**, das WebSockets auf Port 8884/8084/8081 blockiert: Spieler gehen dann einfach über Mobilfunk.
- Bis ca. 50–100 Spieler unproblematisch.
