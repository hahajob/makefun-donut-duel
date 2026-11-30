"""Write the 1kg high-protein donut recipe to /output/entry.txt.

The recipe text is kept in TEXT (ingredients, kneading, proofing,
frying and two toppings, plus three tips) and written out as UTF-8
so the bounty harness can read it from /output/entry.txt.
"""

import os

TEXT = "1kg High-Protein Donuts\nFlour 1kg, yeast 15g, sugar 120g, eggs 3, milk 400ml, butter 80g, salt 10g.\nMix flour, yeast, sugar and salt. Add eggs and warm milk (35°C); knead 10 min until smooth. Work in soft butter; knead 5 min more. Cover and proof 60 min at 28°C until doubled. Roll to 1cm thick, cut rings, proof 30 min. Fry at 175°C, 60–90 sec a side, until golden. Drain on paper. They come out pillowy and golden, soft inside with a crisp edge.\nGlaze: 200g icing sugar + 60ml milk + 1 tsp vanilla; dip warm donuts. Cinnamon sugar: 100g sugar + 2 tsp cinnamon; toss while warm.\nTips: 1) Keep oil at 175°C—cooler oil makes greasy donuts. 2) Don't over-proof or they collapse. 3) Fry small batches so the oil stays hot and donuts stay soft.\n"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
