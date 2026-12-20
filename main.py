"""Funniest one-line out-of-office auto-reply (remake entry).

Writes a single line (<=200 characters) to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR, falling back to
/output when the variable is unset.
"""

import os

# Revised punchline: "bravely ignored by three devices at once" lands
# harder than the flat first draft and stays well under 200 characters.
ENTRY = (
    "Out of office until Monday: my laptop is closed, my notifications "
    "are muted, and any urgent email will be bravely ignored by three "
    "devices at once."
)
assert len(ENTRY) <= 200, len(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
