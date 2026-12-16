"""The printer's defence: one honest line, written to the entry file."""

from pathlib import Path

# The whole confession, kept in two halves the way a jammed page
# keeps half its words on one side of the rollers.
FIRST_HALF = (
    "You keep everything in the cloud and only visit me in a panic. "
)
SECOND_HALF = (
    "I jammed so we could spend five honest minutes together "
    "before your deadline."
)


def defence() -> str:
    """Return the printer's single line of defence."""
    return FIRST_HALF + SECOND_HALF


def main() -> None:
    """Write the defence to /output/entry.txt, with no trailing newline."""
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text(defence(), encoding="utf-8")


if __name__ == "__main__":
    main()
