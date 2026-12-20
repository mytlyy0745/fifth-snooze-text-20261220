"""Write the one-line alarm-clock entry to the expected output path."""

from pathlib import Path

ENTRY_TEXT = (
    "Fifth snooze, 8:47. I'll tell your 9 a.m. meeting the blanket won, "
    "the cold floor abstained, and your toothbrush is still bone-dry."
)


def main() -> None:
    output_text = ENTRY_TEXT + "\n"
    assert 1 <= len(output_text) <= 139, len(output_text)
    assert "\n" not in ENTRY_TEXT

    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / "entry.txt"
        output_path.write_text(output_text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(output_text, encoding="utf-8")


if __name__ == "__main__":
    main()
