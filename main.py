"""Write the grandma job explanation to entry.txt.

The joke is a role reversal: parents now pay a consultant
$200 a night to teach their baby to sleep, which is exactly
the job grandma did for free between laundry loads. She is
not just the audience; she is the underpaid original.
"""

import os

ENTRY = (
    "Grandma, parents pay me $200 a night to teach their "
    "baby to sleep — the job you did free, between laundry "
    "loads."
)

# Sealed gate: UTF-8 text of 1 to 200 characters.
MAX_CHARACTERS = 200
# Brief gate: a single sentence of at most 25 words.
MAX_WORDS = 25


def check_entry(text):
    """Fail loudly if the line breaks a gate or an anchor."""
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARACTERS, "outside 1-200 gate"
    assert len(text.split()) <= MAX_WORDS, "over 25 words"
    # Joke-board micro band: 90-160 bytes; pinned exact so a
    # later edit cannot drift the mechanism or the rhythm.
    assert 90 <= len(text.encode("utf-8")) <= 160, "micro band"
    assert len(text.encode("utf-8")) == 114, "pinned at 114 bytes"
    assert len(text.split()) == 22, "pinned at 22 words"
    # One sentence: exactly one full stop, at the very end.
    assert text.count(".") == 1 and text.endswith("."), (
        "must be a single sentence")
    for anchor in (
        "Grandma, parents pay me $200 a night",
        "teach their baby to sleep",
        "the job you did free",
        "between laundry loads",
    ):
        assert anchor in text, f"missing anchor: {anchor}"
    assert text.endswith("between laundry loads."), (
        "must close on the laundry, grandma's unpaid shift")
    # C5: no industry jargon grandma would need explained.
    for jargon in ("consultant", "sleep-training", "synergy",
                   "deliverable", "utilize"):
        assert jargon not in text.lower(), f"jargon: {jargon}"


def output_path():
    """Honour MAKEFUN_OUTPUT_DIR, else write under /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    check_entry(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
