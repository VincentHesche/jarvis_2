# jarvis_2# J.A.R.V.I.S.

Ein deutschsprachiger KI-Konsolenassistent im Stil von J.A.R.V.I.S. (Iron Man),
betrieben mit der Mistral API (`mistral-large-latest`).

## Features

- Konversations-Chat direkt im Terminal, Anrede per „Sir“, britischer Charme
- Gesprächsgedächtnis über Sitzungen hinweg (`history.json`)
- Datum/Uhrzeit-Kontext in jeder Anfrage
- Befehle im Chat:
  - `neu` — Gesprächsverlauf zurücksetzen
  - `exit` / `beenden` — Assistent beenden

## Einrichtung
## Starten
Beispiel-Dialog:Du > Guten Morgen, Jarvis.
J.A.R.V.I.S. > Guten Morgen, Sir. Das System läuft einwandfrei.
Wie kann ich Ihnen behilflich sein?
## Konfiguration

Das Modell lässt sich oben in `jarvis.py` über die Konstante `MODEL` ändern,
z. B. auf `mistral-small-latest` für schnellere, günstigere Antworten.
