"""Small Refactor, 214 Files, One Line -- make.fun entry.

Writes a single line -- the funniest commit message an AI agent could
write after its 'small refactor' quietly touched 214 files -- to
/output/entry.txt. Stdlib only.
"""

from pathlib import Path

LINE = "small refactor: moved one function to its own file; it was load-bearing, so now 214 files and the whole CI pipeline are filing complaints."


def main():
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    if out.read_text(encoding="utf-8") != LINE:
        raise ValueError("read-back mismatch on %s" % out)
    print("wrote %d chars to %s" % (len(LINE), out))


if __name__ == "__main__":
    main()
