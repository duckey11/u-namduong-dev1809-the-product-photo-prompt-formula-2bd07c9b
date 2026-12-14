import os

ENTRY = """Paste-ready product photo prompt (replace only [PRODUCT]):
'Studio photo of [PRODUCT], centered, three-quarter view, 85mm lens, f/8, soft diffused daylight from left, clean warm-white seamless background, subtle soft shadow, true-to-life label colors, crisp details, minimalist e-commerce style, 4:5 aspect ratio. Negative prompt: no hands, no text, no watermark, no distortion, no extra props.'
Example: 'Studio photo of a matte sage lip balm tube, label facing camera, centered, three-quarter view, 85mm lens, f/8, soft diffused daylight from left, warm-white seamless background, subtle soft shadow, true-to-life label colors, crisp details, minimalist e-commerce style, 4:5 aspect ratio. Negative prompt: no hands, no text, no watermark, no distortion, no extra props.'
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod("/output/entry.txt", 0o644)
