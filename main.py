"""One Pan, One Perfect Omelette - entry for the make.fun bounty
u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.

Writes one complete omelette recipe to /output/entry.txt.
Python standard library only, fully deterministic: no network, no clock,
no randomness, no environment input.

The recipe (996 characters, ASCII, inside the 1-1000 character gate):
  - 3 large eggs, room temp; 15g butter; 40g Gruyere; 60g mushrooms;
    2 spring onions; 1 tbsp cream; salt, pepper, chives
  - timed steps with heat: whisk 20 sec; butter foaming + nutty 1 min,
    mushrooms 2 min; eggs medium-low, stir 20 sec; set but glossy
    about 90 sec; fold in thirds; rest 30 sec
  - two variations genuinely different from each other and from the
    base: Spanish (chorizo + smoked paprika + manchego) vs Green
    (spinach + feta + lemon zest)
  - three tips, each with a reason, all about fluffy, golden, never
    rubbery: room-temp eggs + cream = steam; off the heat while still
    wet; low heat once the eggs go in

Why this hero (k2): brown butter + earthy mushrooms + melting Gruyere
is the most craveable of the 8 candidates duelled (see CANDIDATES.md);
the French technique (stirred curds, glossy finish, rest) carries k5.

Verified: output is 996 characters, inside the 1-1000 gate, and two
runs produce byte-identical files.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

RECIPE = (
    "BROWN-BUTTER MUSHROOM & GRUYERE OMELETTE - nutty, golden, custardy inside.\n"
    "3 large eggs, room temp. 15g butter. 40g Gruyere, grated. 60g mushrooms, sliced. 2 spring onions, sliced. 1 tbsp cream. Salt, pepper, snipped chives.\n"
    "1. Whisk eggs, cream and a pinch of salt 20 sec, just till blended.\n"
    "2. Melt butter in a 20cm pan on medium heat 1 min till foaming and nutty; fry mushrooms 2 min, set aside.\n"
    "3. Same pan, medium-low; pour in eggs, stir 20 sec, pulling soft curds to the middle.\n"
    "4. When just set but still glossy, about 90 sec, scatter cheese, mushrooms and onions; fold in thirds.\n"
    "5. Slide onto a warm plate, rest 30 sec, scatter chives.\n"
    "VARIATIONS: (1) Spanish: 40g chorizo + 1/2 tsp smoked paprika + manchego. (2) Green: 30g spinach + 30g feta + lemon zest.\n"
    "TIPS: 1. Room-temp eggs and cream make steam, so it puffs. 2. Take it off while it still looks wet - it finishes on the plate; a dry pan makes rubber. 3. Keep the heat low once the eggs go in - high heat browns and toughens them."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
