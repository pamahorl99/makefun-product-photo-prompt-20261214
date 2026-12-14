import os

ENTRY = """FORMULA — swap only brackets, defaults work: Photorealistic studio e-commerce photo of [product: material + color], centered, fills 80% of square frame, [angle: three-quarter, slightly above], 85mm lens, f/8, tack-sharp. Seamless [background: warm white]; large 5500K softbox 45° upper-left, white bounce right, faint rim light behind; soft contact shadow, true color, crisp label, clean negative space, [style: premium minimal catalog]. No hands, props, clutter, glare, warped text, extra objects.
EXAMPLE: Photorealistic studio e-commerce photo of a matte sage-green ceramic mug, centered, three-quarter angle slightly above, 85mm, f/8, seamless warm-white backdrop, softbox upper-left, bounce right, rim light behind, soft shadow, premium minimal catalog style, no props."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
