import os

ENTRY = (
    "FORMULA (swap only bracketed words): Studio e-commerce photo of "
    "[PRODUCT, material, color], centered, filling 70% of a 4:5 frame, "
    "on [seamless background color] with [one surface/prop], "
    "[angle: three-quarter/eye-level/45-degree top-down], 85mm lens, f/8, "
    "label tack-sharp, large softbox key at 45 degrees left, white fill "
    "card right, rim light behind, soft contact shadow, true colors, "
    "[style: clean minimal/luxury/playful] premium look; no hands, extra "
    "text, watermark, warped shape.\n"
    "EXAMPLE: matte sage ceramic mug on warm beige seamless backdrop, "
    "light oak surface, three-quarter eye-level, same lighting; steam "
    "curl, crisp glaze, soft shadow, generous copy space above."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
