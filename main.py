from pathlib import Path

ENTRY = "I saw you waving, but my timetable said express, my mirror said full, and my brakes filed a formal objection somewhere back at the depot."
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> str:
    if not isinstance(entry, str):
        raise ValueError("ENTRY must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")
    if not (1 <= len(entry) <= 280):
        raise ValueError("ENTRY must be between 1 and 280 characters")
    if not entry.strip():
        raise ValueError("ENTRY must not be blank")
    return entry


def main() -> None:
    validated = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{validated}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
