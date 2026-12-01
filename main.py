"""Miso-Butter Black Garlic Noodles — make.fun entry.

Writes one upgraded instant-noodle recipe (one single pack) to
/output/entry.txt (or ./output/entry.txt when run locally without a
sandbox /output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Three candidate upgrades drafted for this brief (one pack, exact
# amounts, timed steps, two variations, three tips); the winner was
# picked over the rest:
# 1. Miso-butter black garlic bowl: white miso + butter + black garlic
#    oil, jammy egg, rotisserie chicken, mushrooms, spinach — savoury
#    depth with acid and heat layered in, and an upgrade beyond the
#    usual cheese slice and soy sauce.
# 2. Peanut-lime crunch bowl: peanut butter, lime, chilli, shredded
#    chicken, carrot ribbons, spring onion, crushed peanuts — bright
#    and nutty, but the peanut-butter noodle is a familiar move and
#    the lime can fight the seasoning packet.
# 3. Kimchi-gochujang tomato bowl: gochujang, tinned tomatoes, kimchi,
#    tofu, sweetcorn, sesame — bold and spicy, but the tomato makes
#    the broth sweet-sour in a way that buries the noodles, and the
#    heat piles on rather than layering.
# Winner: #1. The miso-butter-black-garlic trio gives savoury depth
# plus richness, the rice vinegar adds acid, the chilli oil adds heat
# without drowning the noodles, and every step is a timed, beginner-
# safe move with supermarket ingredients.
RECIPE = (
    "Miso-Butter Black Garlic Noodles.\n"
    "\n"
    "Broth: 1 tsp white miso, 1 tsp butter, 1 tsp black garlic oil, "
    "1 tsp rice vinegar, 1 tsp chilli oil, half the seasoning "
    "packet. Protein: 80 g shredded rotisserie chicken. Veg: 60 g "
    "mushrooms, a handful of spinach. Egg: 1. Toppings: 2 spring "
    "onions, 1 tsp sesame seeds.\n"
    "\n"
    "1. Boil 400 ml water; cook the egg 6.5 min, cool, peel, halve.\n"
    "2. Medium-high heat: fry mushrooms 2 min in oil until "
    "browned.\n"
    "3. Add 400 ml water, miso, butter, black garlic oil, vinegar, "
    "chilli oil and half the packet; stir, bring to a gentle "
    "boil.\n"
    "4. Add noodles; cook 2.5 min, stirring to loosen.\n"
    "5. Stir in spinach for 30 sec until just wilted, then chicken "
    "to warm through.\n"
    "6. Serve, top with egg, spring onions and sesame.\n"
    "\n"
    "Variations: swap chicken for 100 g firm tofu, fried golden; or "
    "swap miso for 1 tbsp peanut butter plus lime.\n"
    "Tips: half the packet only, so miso leads, not salt; keep "
    "noodles in the pot under 3 min; add vinegar and chilli oil "
    "off the boil to keep them bright."
)

MAX_CHARS = 1000

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed recipe, 1-1000 characters, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != RECIPE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
