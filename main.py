"""Two hours late: cat silenced both alarms, coffee is on me."""

from pathlib import Path

ENTRY = (
    "Boss, I'm so sorry—my cat slept on my phone, silenced both alarms, "
    "and I woke hugging my work shoes; coffee's on me."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 180


def validate(entry: str) -> None:
    assert entry.strip() and 1 <= len(entry) <= MAX_CHARS
    assert "\n" not in entry


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
