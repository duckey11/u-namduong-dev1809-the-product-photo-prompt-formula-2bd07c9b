#!/usr/bin/env python3
"""Write the product-photo prompt formula entry."""

import os
from pathlib import Path

OUTPUT = Path("/output/entry.txt")

# The formula keeps every choice slot visible for quick copying.
FORMULA = "FORMULA: [PRODUCT: material+color+label], [LIGHTING: soft-window/softbox-45°/backlit], [BACKGROUND: stone/linen/seamless], [ANGLE: eye-level/45°/flat-lay], [LENS: 85mm-f/8-sharp/50mm-f/2.8-bokeh], [STYLE: e-commerce/editorial], true color, centered hero, soft shadow, product fills 70% of frame, clean negative space, no hands, clutter, added text, watermark, label legible."

# One filled example shows the slots working together in a scene.
EXAMPLE = "EXAMPLE: Matte sage ceramic matcha bowl, warm green tea inside, speckled glaze, dark unglazed foot, bamboo whisk resting at right, diffused morning window light from the left, rumpled natural linen over pale oak, 45° angle, 85mm at f/5.6, rim texture and whisk tines crisp, calm editorial style; white foam board opposite the window lifts shadows, kills glaze glare, and keeps the bowl's round form."


def main() -> None:
    # Entry layout: two paragraphs, one blank line between them, one final newline.
    text = f"{FORMULA}\n\n{EXAMPLE}\n"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    # Set only the result file mode; the output directory is left alone.
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
