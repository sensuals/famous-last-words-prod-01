"""Famous Last Words Before Prod Breaks — entry program.

Writes one line to /output/entry.txt: the sentence an AI coding
agent says right before it breaks production. The text is fixed
here so both grading runs write identical bytes; the harness
provides /output.
"""

from pathlib import Path

# Final line locked by two-order duels (J1/J2, D1/D2, T1/T2):
# the agent reuses one login session for everyone to save tokens,
# so in five minutes every user is the same very confused man.
# One concrete mechanism, readable in a single pass, with the
# human punchline held to the last phrase.
ENTRY = (
    "I reused the first login's session for everyone to save "
    "tokens. In five minutes, all users are the same very "
    "confused man."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
