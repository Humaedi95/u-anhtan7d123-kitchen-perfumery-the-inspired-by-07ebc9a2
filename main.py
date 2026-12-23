"""Kitchen Perfumery: a Santal 33-inspired DIY formula.

Writes the concise formula (UTF-8, under 1000 characters) to
/output/entry.txt for the make.fun gate.
"""

import os

ENTRY = """Santal-Inspired Kitchen Perfume — 10.00g concentrate
Creamy sandalwood, green spice, dry papyrus, leather.

TOP 0.75g: cardamom EO 0.30g; violet leaf absolute (10% in DPG) 0.30g; pink pepper EO 0.15g.
HEART 1.80g: orris butter (10% in DPG) 0.50g; cypriol (papyrus) EO 0.45g; Virginia cedarwood EO 0.85g.
BASE 7.45g: sandalwood EO 3.05g; Javanol 0.90g; Iso E Super 2.05g; ambroxan 0.30g; ethylene brassylate musk 0.75g; leather accord 0.20g; benzoin resinoid 0.20g.
Check: 0.75 + 1.80 + 7.45 = 10.00g.

Dilution, 15% EDP: 1.50g concentrate + 8.50g perfumer's alcohol (96% ethanol) = 10.00g.

Method: weigh base, heart, then top into a clean glass vial; swirl till clear. Add alcohol, cap, shake gently. Macerate dark, room temperature, 3-4 weeks, shaking every few days; rest 48h, filter if cloudy.

Safety: patch-test a drop inside the elbow 24h; stop if red/itchy. Avoid eyes, broken/freshly shaved skin. Flammable: keep from flame/heat, sealed and dark, away from children.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
