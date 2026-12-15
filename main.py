"""Emit one copy-paste formula that keeps a generated character recognisable.

The trick is refusing to re-describe the person every time. Three blocks stay
byte-for-byte identical across generations; only the bracketed slots change.
"""

import os
from pathlib import Path

# --- The three locks. Paste these unchanged into every prompt. ---------------
FACE = (
    "Mira Vale, 29, heart-shaped face, wide-set grey-green eyes, copper "
    "brows, scar through left brow, chin-length auburn bob, blunt fringe"
)
STYLE = (
    "soft editorial gouache, visible brushwork, muted teal/rust/cream "
    "palette, no photorealism"
)
LIGHT = (
    "warm key light camera-left at 45 degrees, shadow falling right, "
    "gentle hair rim, no flash"
)

TEMPLATE = (
    "TEMPLATE: [FACE], wearing [OUTFIT], [ACTION] in [PLACE], "
    "[STYLE], [LIGHT], eye-level, [MOOD]."
)

# Same woman, three places: notice only outfit/action/place/mood move.
SCENES = [
    "1) Rainy bookshop: yellow raincoat, shaking an umbrella, amused.",
    "2) Night train: cream turtleneck, reading by window, wistful.",
    "3) Rooftop garden: rust overalls, watering tomatoes, determined.",
]

CHECKLIST = [
    "CHECK EACH FRAME:",
    "- Likeness drift: scar, fringe, eye spacing same as frame one?",
    "- Light mismatch: warm key still left, shadows still fall right?",
    "- Palette creep: only teal/rust/cream plus skin and hair?",
    "Any no = regenerate; never patch drift with new adjectives. "
    "Reuse one seed per series.",
]


def build() -> str:
    lines = [
        "SAME-FACE FORMULA (swap only [brackets])",
        f"FACE: {FACE}.",
        f"STYLE: {STYLE}.",
        f"LIGHT: {LIGHT}.",
        TEMPLATE,
        "MIRA IN THREE SCENES:",
        *SCENES,
        *CHECKLIST,
    ]
    text = "\n".join(lines) + "\n"
    # The entry cap is 1000 chars; fail loudly here rather than at grading.
    assert len(text) <= 1000, f"formula is {len(text)} chars, over the cap"
    return text


def main() -> None:
    text = build()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
