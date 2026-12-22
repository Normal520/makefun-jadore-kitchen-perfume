#!/usr/bin/env python3
"""Kitchen Perfumery: an original J'adore-inspired recipe (program/v1)."""

RECIPE = """Golden Hour - a J'adore-inspired kitchen perfume (original blend, 10 ml bottle)

Base: 2 drops musk fragrance oil, 2 vanilla, 1 cedarwood essential oil, 1 blackberry fragrance oil.
Heart: 5 jasmine, 4 lily-of-the-valley, 3 tuberose, 3 freesia, 3 rose, 2 orchid, 2 plum, 2 violet fragrance oils.
Top: 4 pear, 3 melon, 3 magnolia, 3 peach, 2 mandarin, 2 bergamot fragrance/essential oils.
Carrier: 7.5 ml perfumer's alcohol (or high-proof vodka).

Mix: Add base drops to a clean glass vial and swirl, then heart, then top, then alcohol. Cap, shake gently 30 seconds, label with date.
Macerate: Rest in a cool, dark cupboard 2 weeks, shaking every few days; sharp edges soften, florals bloom.
Safety: Patch-test one drop on inner elbow, wait 24 hours; skip if red/itchy, keep off broken skin, away from eyes/flames.
"""


def main() -> None:
    text = RECIPE.strip()
    try:
        from pathlib import Path

        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
