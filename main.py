"""The Cat Silenced Both Alarms — text entry for make.fun bounty u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3."""

from pathlib import Path

ENTRY = "Boss, I'm so sorry—my cat slept on my phone, silenced both alarms, and I woke hugging my work shoes; coffee's on me."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
