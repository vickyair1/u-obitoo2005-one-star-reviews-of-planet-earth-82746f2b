"""One-Star Reviews of Planet Earth -- make.fun entry.

Writes the one-line 1-star review of Planet Earth to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 159 characters; this entry is a
single line of 83 characters.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = "One star. Earth invented rain, puddles, and thin socks — in that order, on purpose."


def validate(entry: str) -> None:
    """Fail loudly if the entry would miss the competition gate."""
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 159:
        raise ValueError(f"entry must be 1 to 159 characters, got {len(entry)}")
    entry.encode("utf-8")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the entry byte-exactly: no trailing newline, no extra text."""
    validate(ENTRY)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(ENTRY.encode("utf-8"))


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
