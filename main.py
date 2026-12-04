"""A laptop excuses its shutdown as charity; the cloud offers only a read receipt."""

from pathlib import Path


ENTRY_TEXT = "I donated my last 1% to the cloud. It sent back a read receipt."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
