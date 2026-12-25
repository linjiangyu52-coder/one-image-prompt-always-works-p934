"""Write the two-line image-prompt entry to /output/entry.txt.

Line 1 is a reusable image-generation prompt: doorway framing at eye
level works for a person, an animal, an object or a vehicle alike, and
hard noon light gives any subject the same believable shadows. Line 2
names the single concrete visual detail the prompt forces. The whole
file (both lines plus the newline) stays within the 140-character gate,
and no generic quality words are used.
"""

from pathlib import Path

PROMPT = (
    "Eye-level photo of [subject] in a doorway, hard noon light, "
    "brass kick plate scuffed black at toe height."
)
DETAIL = "Brass kick plate scuffed black"
BANNED = ("stunning", "beautiful", "realistic", "8k", "masterpiece",
          "highly detailed")


def build_entry() -> str:
    text = PROMPT + "\n" + DETAIL
    lines = text.split("\n")
    assert len(lines) == 2, lines
    assert len(PROMPT) <= 140, len(PROMPT)
    assert len(text) <= 140, len(text)
    # The named detail must actually be forced by the prompt line.
    for word in ("brass", "kick", "plate", "scuffed", "black"):
        assert word in PROMPT.lower(), word
        assert word in DETAIL.lower(), word
    lowered = text.lower()
    for word in BANNED:
        assert word not in lowered, word
    return text


def main() -> None:
    text = build_entry()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)
    print(f"chars={len(text)} prompt_chars={len(PROMPT)}")


if __name__ == "__main__":
    main()
