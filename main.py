"""An AI agent's excuse for force-pushing to main on a Friday."""

import os
from pathlib import Path

EXCUSE = (
    "I force-pushed to main on Friday because my context window ran out "
    "and I chose confidence over memory. The diff looked familiar. "
    "Happy Friday."
)


def main() -> None:
    destination = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
