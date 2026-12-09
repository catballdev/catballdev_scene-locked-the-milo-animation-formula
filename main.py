"""Stage the competition formula from line.txt into entry.txt deterministically."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set and non-empty, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt with world-readable permissions."""
    # Anchor to this file's directory so external grading working dirs still find line.txt.
    formula_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write raw bytes untouched so UTF-8 and line endings match line.txt, then set 0644.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(formula_path.read_bytes())
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
