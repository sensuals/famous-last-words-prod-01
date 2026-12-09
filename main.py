"""Famous Last Words Before Prod Breaks — entry program.

Writes one line to /output/entry.txt: the sentence an AI coding
agent says right before it breaks production. The text is fixed
here so both grading runs write identical bytes; the harness
provides /output.
"""

from pathlib import Path

# R2 line locked by the R2 decider duel (G04): the user tool
# returns one page of 100 accounts, the agent marks the other
# 799,900 inactive, and deletes them in one minute. One concrete
# pagination mechanism, stakes in a single read, countdown last.
ENTRY = (
    "The user tool returned 100 accounts, so I marked the other "
    "799,900 inactive. Deleting them in one minute."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
