import os

ENTRY = """Fill-in prompt:
Product photo of [PRODUCT: ___], lighting: softbox left 45°, white bounce right, soft shadow under; background: seamless white; camera angle: slightly above eye-level, 15° top-down; lens: 85mm, f/8, sharp label/detail; style: square, centered with safe margins, product fills 70% frame, true-to-life color, no props, hands, text, watermark.

Filled example:
Product photo of amber glass honey jar with cream label, lighting: softbox left 45°, white bounce right, soft shadow under; background: seamless white; camera angle: slightly above eye-level, 15° top-down; lens: 85mm, f/8, sharp label/detail; style: square, centered with safe margins, product fills 70% frame, true-to-life color, no props, hands, text, watermark.
"""


def main():
    if not os.path.isdir("/output"):
        os.makedirs("/output", mode=0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
