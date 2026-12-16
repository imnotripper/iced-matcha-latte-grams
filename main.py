import os

ENTRY = (
    "Sift 4 g ceremonial matcha into a bowl. Add 40 g water at 75C and whisk "
    "in a fast M shape for 20 seconds until glossy and lightly frothy, "
    "with no lumps. Fill a glass with 120 g ice, pour in 180 g cold whole "
    "milk and stir in 10 g "
    "honey syrup. Pour the matcha slowly over the back of a spoon so it "
    "layers green on white, then stir before drinking. Tip: keep the "
    "matcha-to-water ratio at 1:10; hotter water or a thinner paste makes "
    "it bitter and dull."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
