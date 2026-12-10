#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single original inspired-by Dior Sauvage recipe to
/output/entry.txt. Python 3 standard library only.
"""

import os

ENTRY = """Sauvage-Style DIY Eau de Toilette - 30 ml at 15%

Concentrate (100 drops): Calabrian bergamot 34, lavender 18, Sichuan pepper 10, star anise 6, ambroxan 14, vanilla absolute 10, cedarwood 8.

1. Base first: ambroxan, vanilla and cedarwood into a clean 30 ml amber glass bottle.
2. Heart next: lavender, Sichuan pepper, star anise.
3. Top last: bergamot. Swirl gently.
4. Dilute: add perfumer's alcohol (or 190-proof ethanol) to 30 ml total - about 4.5 ml concentrate in 25.5 ml alcohol, 15% fragrance.
5. Macerate sealed 3-4 weeks, cool and dark; shake gently once a week. Chill 24 hours; filter if cloudy.
6. Test one spray on a blotter; wait 10 minutes for the dry-down before adjusting.

Safety: patch-test one diluted drop on your inner arm and wait 24 hours; never apply undiluted oils to skin. Bergamot is phototoxic, so keep sprayed skin out of sun. Alcohol is flammable: no flame, work ventilated. Label it, store dark and cool, keep away from children.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
