"""One-Star Reviews of Planet Earth — entry program.

Writes the one-line 1-star review of Planet Earth to
/output/entry.txt. The review is built in three beats, the way a
furious guest writes one: the star rating, the complaint's
evidence, and the scheduling decision that makes it unforgivable.
"""

import os
from pathlib import Path

# Beat 1 — the rating, stated flatly, as review sites display it.
RATING = "One star. "

# Beat 2 — the evidence: three Earth systems that only fail
# together, in the order the reviewer met them.
EVIDENCE = "Earth scheduled rain, puddles, and thin socks for the same morning, "

# Beat 3 — the twist: the same morning was also a Monday, which
# turns bad weather into a management decision.
TWIST = "then made it a Monday."

REVIEW = RATING + EVIDENCE + TWIST


def check_gate(text: str) -> None:
    """Fail loudly if the review would miss the sealed gate.

    The gate accepts UTF-8 text of 1 to 159 characters on one line.
    Plain ASCII keeps bytes equal to characters, which also helps
    the smaller-text tie-break.
    """
    if not 1 <= len(text) <= 159:
        raise ValueError(f"review length {len(text)} outside 1..159")
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("review must be one non-empty line")
    if not text.isascii():
        raise ValueError("review must be plain ASCII text")


def main() -> None:
    check_gate(REVIEW)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(REVIEW.encode("utf-8"))
    print(REVIEW, end="")


if __name__ == "__main__":
    main()
