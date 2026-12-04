"""Local FAQ assistant with conservative exact-phrase matching."""
import json
import re
from pathlib import Path

FALLBACK = "I cannot confirm that. Please contact the business directly."

def normalize(text):
    return " ".join(re.findall(r"\w+", text.casefold()))

def answer(question, entries):
    key = normalize(question)
    matches = {entry["answer"] for entry in entries
               if key and key in {normalize(p) for p in entry["questions"]}}
    return next(iter(matches)) if len(matches) == 1 else FALLBACK

def main():
    entries = json.loads((Path(__file__).parent / "examples" / "business.json").read_text(encoding="utf-8"))
    print("OpenBiz AI FAQ demo (fictional business). Type quit to exit.")
    while True:
        try:
            question = input("You: ")
        except (EOFError, KeyboardInterrupt):
            break
        if question.strip().casefold() == "quit":
            break
        print(answer(question, entries))

if __name__ == "__main__":
    main()
