#!/usr/bin/env python3
"""Generate a DIY perfume recipe text file."""

import os


def generate_recipe() -> str:
    """Return a small-batch gourmand perfume recipe with coffee and vanilla."""
    recipe = """Bitter First — Gourmand Perfume Recipe

Yield: ~30 g at ~19% aromatic load (5.6 g aromatics, 24 g alcohol).

Ingredients (grams):
- Coffee absolute: 2.4 g (bitter lead)
- Vanilla absolute: 0.8 g (creamy support)
- Jasmine absolute: 0.5 g (restrained floral)
- Orange blossom absolute: 0.4 g (light floral)
- Pear ester: 0.3 g (subtle fruit)
- Pink pepper EO: 0.4 g (bright spark)
- Patchouli EO: 0.5 g (earthy base)
- Cedarwood EO: 0.3 g (dry wood)

Method:
1. Add coffee absolute to 50 mL amber bottle.
2. Add vanilla; stir 30 sec.
3. Add jasmine, orange blossom; swirl.
4. Add pear ester; swirl.
5. Add pink pepper EO; swirl.
6. Add patchouli, cedarwood EO; stir 60 sec.
7. Add 24 g alcohol (95% ethanol); cap, shake 2 min.

Maceration: 21 days in cool, dark place. Shake gently every 3 days.
Curing: 7 additional days undisturbed; do not open.

Safety: Patch test: 1 drop on inner elbow, wait 24h. If no reaction, safe to use.
Avoid eyes, broken skin. Stop if irritated. External use only.
"""
    return recipe


def main():
    output_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(generate_recipe())


if __name__ == "__main__":
    main()
