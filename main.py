"""Late Line, Big Laugh — writes the entry line to the output directory."""

import os

ENTRY = "I got stuck behind a hearse and felt it would be rude to overtake."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
