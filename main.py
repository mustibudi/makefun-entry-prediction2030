"""Entry program: writes the one-line 2030 prediction to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "In 2030, your fridge will judge your 2 a.m. snack, order a salad out of "
    "spite, and your doorbell will make visitors solve a captcha proving they "
    "are not delivery robots."
)


MAX_CHARS = 180  # bounty cap: one prediction line, at most 180 characters


def main() -> None:
    """Write the single-line entry, refusing anything over the cap."""
    assert len(ENTRY) <= MAX_CHARS and "\n" not in ENTRY
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the prediction is exactly one line.
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
