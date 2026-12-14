import os

ENTRY = """FORMULA: [PRODUCT: material+color+label], [LIGHTING: soft-window/softbox-45°/backlit], [BACKGROUND: stone/linen/seamless], [ANGLE: eye-level/45°/flat-lay], [LENS: 85mm-f/8-sharp/50mm-f/2.8-bokeh], [STYLE: e-commerce/editorial], true color, centered hero, soft shadow, product fills 70% of frame, clean negative space, no hands, clutter, added text, watermark, label legible.

EXAMPLE: Matte sage ceramic matcha bowl, warm green tea inside, speckled glaze, dark unglazed foot, bamboo whisk resting at right, diffused morning window light from the left, rumpled natural linen over pale oak, 45° angle, 85mm at f/5.6, rim texture and whisk tines crisp, calm editorial style; white foam board opposite the window lifts shadows, kills glaze glare, and keeps the bowl's round form.
"""


def main():
    if not os.path.isdir("/output"):
        os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
