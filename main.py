"""Sell a Comb to a Bald Man in One Line.

Writes the panel-winning sales line to /output/entry.txt.
The line is a dead-straight pitch: it names the thing, gives a
price, and turns the mismatch into the selling point itself.
"""

import os


ENTRY = (
    "This comb is $4. "
    "It will not grow hair. "
    "It will, however, make every man with a full head "
    "of hair nervous when you pull it out."
)

# Panel pick: Mistral deepseek-v4-1-flash-1017 #1 (sweep 23:22).
# Gate: 1-199 chars. This line is 127 chars, 27 words.
MIN_CHARS = 1
MAX_CHARS = 199


def main():
    # Gate self-check: the sealed scorer wants 1-199 chars, not
    # only whitespace. Fail loudly here rather than ship a bad file.
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
        fh.write("\n")
    # Read back and verify what landed on disk.
    with open(path, encoding="utf-8") as fh:
        assert fh.read().rstrip("\n") == ENTRY


if __name__ == "__main__":
    main()
