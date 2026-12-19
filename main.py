"""Write the pillow midnight text entry to the output file."""

from pathlib import Path

ENTRY = (
    "hey. it's me, your pillow. you ditched me for your arm at 1 a.m., "
    "so tomorrow that stiff neck is your whole personality."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("Entry text must not be empty.")
    if len(text) > 140:
        raise ValueError(f"Entry text is too long: {len(text)} characters.")
    if not text.endswith("."):
        raise ValueError("Entry text must finish with a period.")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
