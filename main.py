"""Release Notes From Real Life entry.

Writes one brutally honest changelog line (1-160 chars) to
/output/entry.txt: a release note for the everyday habit of
hammering the alarm's snooze button.
"""

import os

ENTRY = (
    "v3.2.0: Snooze button capped at 9 minutes per press. "
    "User pressed it 7 times and still woke up late. "
    "Bug #4412 closed: working as intended."
)


def main():
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-160")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
