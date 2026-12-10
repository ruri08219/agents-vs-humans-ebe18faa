"""Agents vs Humans — one-sentence entry.

Approach: instead of printing one hard-coded string, the entry is
assembled from four named semantic parts — a claim, a causal
connector, an observed behaviour, and a human contrast — joined in
order. Each part is a plain literal so the wording stays exact, and
the assembly order is the only logic. The result is written verbatim
(no trailing newline) to /output/entry.txt.
"""

from pathlib import Path

# Semantic parts of the entry, in final order.
CLAIM = "Agents will ship better everyday apps by 2027"
CONNECTOR = ", because "
OBSERVATION = "the app that sees you fumble the same form twice rewrites itself before lunch"
CONTRAST = ", while humans are still booking the meeting."

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Join the named parts into the single entry sentence."""
    return CLAIM + CONNECTOR + OBSERVATION + CONTRAST


def main() -> None:
    entry = build_entry()
    # Gate: the entry must be 1-180 chars; fail loudly instead of
    # writing an out-of-spec file.
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} chars, outside the 1-180 gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
