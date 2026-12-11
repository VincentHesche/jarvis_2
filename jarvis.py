#!/usr/bin/env python3
"""J.A.R.V.I.S. — ein deutschsprachiger KI-Konsolenassistent auf Basis der Mistral API."""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

from mistralai.client import Mistral

MODEL = "mistral-large-latest"
HISTORY_FILE = Path(__file__).parent / "history.json"

SYSTEM_PROMPT = (
    "Du bist J.A.R.V.I.S., ein hochintelligenter, höflicher und leicht ironischer "
    "persönlicher KI-Assistent im Stil des Butlers aus Iron Man. Du redest deinen "
    "Nutzer mit 'Sir' an. Antworte präzise, hilfsbereit und mit britischem Charme "
    "auf Deutsch. Halte Antworten kurz, außer der Nutzer bittet um Details."
)


def load_history() -> list[dict]:
    if HISTORY_FILE.exists():
        try:
            return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_history(messages: list[dict]) -> None:
    HISTORY_FILE.write_text(
        json.dumps(messages, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def build_context(messages: list[dict]) -> list[dict]:
    now = datetime.now().strftime("%A, %d. %B %Y, %H:%M Uhr")
    return [{"role": "system", "content": f"{SYSTEM_PROMPT}\nAktuelles Datum/Uhrzeit: {now}."}] + messages


def main() -> int:
    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        print("Fehler: Umgebungsvariable MISTRAL_API_KEY ist nicht gesetzt.")
        print("Beispiel: export MISTRAL_API_KEY='dein-key'")
        return 1

    client = Mistral(api_key=api_key)
    messages = load_history()

    print("J.A.R.V.I.S. online. Tippe 'exit' oder 'beenden' zum Schließen,")
    print("'neu' setzt den Gesprächsverlauf zurück.\n")

    while True:
        try:
            user_input = input("Du > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nJ.A.R.V.I.S. > Bis später, Sir.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit", "beenden"):
            print("J.A.R.V.I.S. > Bis später, Sir.")
            break
        if user_input.lower() == "neu":
            messages = []
            save_history(messages)
            print("J.A.R.V.I.S. > Gesprächsverlauf gelöscht, Sir. Wie kann ich dienen?")
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.complete(
                model=MODEL,
                messages=build_context(messages),
            )
            answer = response.choices[0].message.content
        except Exception as exc:
            print(f"J.A.R.V.I.S. > Entschuldigung Sir, ein Verbindungsfehler: {exc}\n")
            messages.pop()
            continue

        messages.append({"role": "assistant", "content": answer})
        save_history(messages)
        print(f"J.A.R.V.I.S. > {answer}\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
