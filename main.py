# -*- coding: utf-8 -*-
"""Write the product-photo prompt entry to /output/entry.txt.

Two paragraphs: a reusable slot formula, then one worked example.
"""
import os

# Paragraph one: the copy-paste formula with its choice slots.
FORMULA = "FORMULA: [PRODUCT: material+color+label], [LIGHTING: soft-window/softbox-45°/backlit], [BACKGROUND: stone/linen/seamless], [ANGLE: eye-level/45°/flat-lay], [LENS: 85mm-f/8-sharp/50mm-f/2.8-bokeh], [STYLE: e-commerce/editorial], true color, centered hero, soft shadow, product fills 70% of frame, clean negative space, no hands, clutter, added text, watermark, label legible."

# Paragraph two: that formula applied to a matcha bowl scene.
EXAMPLE = "EXAMPLE: Matte sage ceramic matcha bowl, warm green tea inside, speckled glaze, dark unglazed foot, bamboo whisk resting at right, diffused morning window light from the left, rumpled natural linen over pale oak, 45° angle, 85mm at f/5.6, rim texture and whisk tines crisp, calm editorial style; white foam board opposite the window lifts shadows, kills glaze glare, and keeps the bowl's round form."

# Blank line between paragraphs, one trailing newline.
ENTRY_TEXT = FORMULA + "\n\n" + EXAMPLE + "\n"


def write_entry():
    """Create /output if needed, then write entry.txt as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    entry_path = os.path.join("/output", "entry.txt")
    # newline="\n" keeps the paragraph break and trailing newline exact.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY_TEXT)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    write_entry()
