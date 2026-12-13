"""Write one deadpan excuse for being late to the output directory."""

import os
from pathlib import Path


LINE = (
    "Sorry I'm late \u2014 my fridge hummed the national anthem, "
    "and I felt legally required to stand still until it finished."
)


def output_dir() -> Path:
    """Resolve where the harness expects entry.txt."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-empty line")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
