"""Write the elevator excuse entry text to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = "I'm Otis No. 4 — I stopped between 7 and 8 because Dave pressed 'close' 23 times at 8:41, then blamed me. Let him walk. He needs it."


def main() -> None:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(base) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
