#!/usr/bin/env python3
"""Donut Duel entry: writes one complete 1 kg high-protein donut recipe
to /output/entry.txt. Deterministic: the same bytes on every run."""
import os

TEXT = """GOLDEN 1-KG HIGH-PROTEIN DONUTS: pillowy, crisp, never greasy.
INGREDIENTS: 1000g high-protein flour, 11g instant yeast, 120g sugar, 18g salt, 400ml warm milk (40C), 3 eggs (150g), 80g soft butter, 2 tsp vanilla, 1/2 tsp nutmeg.
1. Mix flour, yeast, sugar, salt. Add milk, eggs, vanilla; knead 10 minutes to a smooth windowpane. Rest 20 minutes.
2. Knead in butter 3 minutes until glossy. Cover; rise 60-75 minutes at 27C until doubled.
3. Roll 1.5cm thick, cut rings; rest 30-40 minutes until puffy and a poked dent springs back slowly.
4. Fry at 170C, 60-75 seconds per side, until deep golden. Drain on a rack 5 minutes.
TOPPINGS: Vanilla glaze: 200g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. Cinnamon sugar: toss warm donuts in butter, coat in 100g sugar + 2 tsp cinnamon.
TIPS: (1) Hold oil at 170C: cooler turns greasy, hotter burns. (2) Fry 3-4 at a time, never crowd the pot. (3) The 20-minute rest lets strong flour hydrate; skip the poke test and donuts stay dense."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
