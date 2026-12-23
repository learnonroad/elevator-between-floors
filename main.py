"""Write the elevator excuse entry text to entry.txt."""

import os
from pathlib import Path

SPEAKER = "I'm Otis No. 4"
INCIDENT = "I stopped between 7 and 8 because Dave pressed 'close' 23 times at 8:41, then blamed me."
CLOSING = "Let him walk. He needs it."


def entry_text() -> str:
    return f"{SPEAKER} — {INCIDENT} {CLOSING}"


def main() -> None:
    text = entry_text()
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(base) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
