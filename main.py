"""Midnight pantry rescue: writes one recipe card to /output/entry.txt."""

import os

CARD = """MIDNIGHT GARLIC-CHILLI NOODLES (serves 1, 10 minutes)
Ingredients: 90g spaghetti or instant noodles; 2 tbsp neutral oil;
3 garlic cloves, sliced; 1 tsp chilli flakes; 1 tbsp soy sauce;
1 tsp sugar; 1 tsp rice vinegar or lemon; 2 tbsp noodle water;
optional: 1 egg, frozen peas, sesame seeds.
Ratio: oil : soy : sugar : acid = 2 : 1 : 0.5 : 0.5.
Method:
1. Boil noodles in salted water until just shy of done; save a mug of
   starchy water, adding peas for the last minute if using.
2. Warm oil on low; cook garlic and chilli 60-90 seconds to pale gold.
3. Off heat, stir in soy, sugar and vinegar; it will sizzle.
4. Drain noodles into pan with 2 tbsp noodle water; toss over medium
   heat 45 seconds until glossy and every strand is coated.
5. Top with a fried or jammy egg and sesame if you have them.
Pro tip: starchy water makes the sauce - add a spoon at a time; too
much turns glossy noodles into soup."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(CARD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
