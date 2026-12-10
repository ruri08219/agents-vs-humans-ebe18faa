"""Write one sentence answering who ships better everyday apps by end of 2027."""

from pathlib import Path

SENTENCE = "Agents will ship better everyday apps by 2027, because the app that sees you fumble the same form twice rewrites itself before lunch, while humans are still booking the meeting."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
