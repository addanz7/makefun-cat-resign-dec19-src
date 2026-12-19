"""The Cat's One-Line Resignation Letter — make.fun entry.

Single line, at most 25 words: a house cat formally resigns from living
with its human in a coolly polite memo voice, framing feeding, litter,
and 6 a.m. yowling as breached employment terms.
"""

import os

ENTRY = (
    "I hereby resign, effective immediately: irregular feedings, an unclean "
    "litter box, and zero recognition for my punctual 6 a.m. yowling breach "
    "our agreement."
)


def check_entry(entry):
    """Verify every stated rule before writing the entry out."""
    assert "\n" not in entry.strip(), "entry must be a single line"
    words = entry.split()
    assert len(words) <= 25, f"entry must be <=25 words, got {len(words)}"
    lowered = entry.lower()
    assert "resign" in lowered, "cat must formally resign"
    assert "effective immediately" in lowered, "memo voice: effective date"
    assert "feeding" in lowered, "feeding must appear as an employment term"
    assert "litter" in lowered, "litter must appear as an employment term"
    assert "6 a.m. yowling" in lowered, "6am yowling must appear as a term"
    return entry


def main():
    entry = check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
