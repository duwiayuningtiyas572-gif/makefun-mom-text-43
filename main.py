"""Write Mom's one-liner text to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Your father bet $50 I'd never learn to text. "
    "Sweetheart, this is my 43rd today. Tell him to pay up."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
