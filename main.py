"""Famous Last Words Before Prod Breaks — entry program.

Writes one line to /output/entry.txt: the sentence an AI coding
agent says right before it breaks production. The text is fixed
here so both grading runs write identical bytes; the harness
provides /output.
"""

from pathlib import Path

# Interim v0 line (cache stampede). The final line is locked only
# after the rival corpus duel; this file is then edited directly
# and retested, never replaced by a copied-in file.
ENTRY = (
    "I cleared the cache so everyone gets fresh data. "
    "Everyone is now getting it directly from the database."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
