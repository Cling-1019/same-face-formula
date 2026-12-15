"""same-face-formula: writes the entry line to entry.txt and echoes it."""

import os

LINE = (
    'SAME-FACE FORMULA' + "\n"
    'Template: [CHARACTER] + [STYLE] + [LIGHT] + [SCENE] + [NEGATIVE].' + "\n"
    "CHARACTER LOCK: 'Mara Voss, 34, oval face, grey-green eyes, straight "
    'dark brows, mole under left eye, copper bob, blunt fringe, same face '
    "every image, no face change.'" + "\n"
    "STYLE LOCK: 'muted teal-and-amber palette, soft film grain, 85mm lens, "
    "shallow depth of field.'" + "\n"
    "LIGHT LOCK: 'single warm window light from camera-left, gentle "
    "shadows, no flash, no neon.'" + "\n"
    'SCENE slots only: {place}, {action}, {outfit colour}.' + "\n"
    'Scene 1: Mara Voss ... in a rainy bookshop, reaching for a top shelf, '
    'mustard coat.' + "\n"
    'Scene 2: Mara Voss ... on a night train, reading by the window, '
    'mustard coat folded beside her, same mole.' + "\n"
    'Scene 3: Mara Voss ... in a sunlit kitchen, laughing mid-sentence, '
    'mustard apron.' + "\n"
    "NEGATIVE: 'different person, changed hairstyle, extra fingers, harsh "
    "flash, oversaturated.'" + "\n"
    'Checklist: mole? fringe same? eyes grey-green? light camera-left? '
    'palette teal-amber? Any no: regenerate, locks unchanged, edit scene '
    'only.'
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
