"""Pillow texts you at midnight entry."""

from pathlib import Path

ENTRY = (
    "hey. it's me, your pillow. you ditched me for your arm at 1 a.m., "
    "so tomorrow that stiff neck is your whole personality."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 140 or "\n" in entry or not entry.endswith("."):
        raise ValueError("Pillow text must be one line, at most 140 characters, ending with a period")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
