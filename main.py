"""Small Refactor, 214 Files, One Line.

Writes the funniest one-line commit message an AI agent could post after
its 'small refactor' quietly touched 214 files, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: repeated runs are byte-identical.
"""

import os

LINE = "refactor: small change, 214 files, zero adult supervision"

# Gate: entry must be UTF-8 text of 1 to 140 characters, single line,
# not only white space. Fail loudly here rather than shipping a bad entry.
assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
assert LINE.strip(), "entry must not be blank"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
