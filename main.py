"""Write the one-line memecoin pitch entry to /output/entry.txt."""

import os

ENTRY = (
    "$TYPING...: three dots, no message \u2014 the market cap is pure "
    "anticipation, and we promise to never actually send."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError("entry must be 1-160 non-blank characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
