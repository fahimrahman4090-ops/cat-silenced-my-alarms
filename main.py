"""The Cat Silenced Both Alarms — text entry for make.fun bounty.

Bounty: u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3
Task shape: one perfect excuse for being two hours late, within
180 characters.  It opens with accountability ("Boss, I'm so sorry"),
gives a single vivid cause — the cat slept on the phone and silenced
both alarms, so even the backup never stood a chance — lands a
visual punchline (waking up hugging work shoes), and closes by
making amends: coffee is on the latecomer.

Running this module writes ENTRY, byte for byte, to /output/entry.txt.
No network, no randomness, no third-party dependencies.
"""

from pathlib import Path

ENTRY = (
    "Boss, I'm so sorry—my cat slept on my phone, silenced both "
    "alarms, and I woke hugging my work shoes; coffee's on me."
)
MAX_CHARS = 180
OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts outside the bounty gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry:
        raise ValueError("entry must stay on one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    if "both alarms" not in entry:
        raise ValueError("entry must keep the both-alarms beat")


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    # Read back and compare, so a truncated or re-encoded output file
    # can never pass silently as the submitted entry.
    if output.read_text(encoding="utf-8") != entry:
        raise OSError(f"read-back mismatch for {output}")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
