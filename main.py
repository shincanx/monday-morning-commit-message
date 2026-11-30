"""Monday Morning Commit Message entry.

Writes one sentence, in the voice of a git commit message, explaining why
production broke on Monday morning, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network, no input files.
"""

import os

LINE = (
    "fix: Friday's temporary test flag in prod expired Sunday night, "
    "so Monday's real traffic became the test"
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be 1-200 UTF-8 characters.
    # Fail loudly here rather than shipping an invalid entry.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.count(".") == 0, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
