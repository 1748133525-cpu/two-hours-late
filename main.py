"""Write a single-line excuse text for oversleeping by two hours."""

from pathlib import Path

MESSAGE = (
    "Sorry I'm two hours late: my alarm updated overnight "
    "and respectfully rescheduled me into another time zone."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(message: str) -> None:
    words = message.split()
    assert message.strip() == message, "Message must not have surrounding whitespace"
    assert "\n" not in message and "\r" not in message, "Message must be one line"
    assert 1 <= len(words) <= 24, f"Message must be 1-24 words, got {len(words)}"
    assert "two hours late" in message.lower(), "Message must own the two-hour delay"
    assert message.isascii(), "Message must be plain English text"


def main() -> None:
    validate(MESSAGE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(MESSAGE + "\n", encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    assert written == MESSAGE, "Written entry does not match the message"
    validate(written)
    print(MESSAGE)


if __name__ == "__main__":
    main()
