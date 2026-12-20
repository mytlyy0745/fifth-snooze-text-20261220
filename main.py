"""Write the one-line alarm-clock entry to the expected output path."""

from pathlib import Path

ENTRY_TEXT = (
    "Fifth snooze. I'll attend your 9 a.m. meeting and explain you "
    "negotiated with a blanket and lost to a cold floor you haven't touched."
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
