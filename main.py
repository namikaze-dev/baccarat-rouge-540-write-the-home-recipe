"""Baccarat Rouge 540, as a home recipe.

The premise: recreate the BR540 scent at home from its published
notes — saffron, jasmine, amberwood, ambergris-style musk, fir
balsam and cedarwood — as an original inspired-by blend, not a copy
of the commercial formula. The recipe must actually add up: measured
materials in a 10 ml bottle, a maceration window that suits the
resinous balsam, a dilution step for skin, and plain notes on wear
and storage. One compact text a first-time blender can follow
without guesswork, ending on how to tell the blend has settled.
The numbers are checked to add up: 1.30 g of aromatics in 10.0 g
total is 13%, and cutting 3 parts of that concentrate with 1 part
alcohol lands at about 10% — proper EDT strength for skin.
"""

import os

ENTRY = (
    "BR540 at home, inspired-by (10 ml): mix 0.15 g saffron tincture (10%), "
    "0.20 g jasmine absolute, 0.45 g amberwood, 0.25 g fir balsam absolute, "
    "0.15 g cedarwood oil and 0.10 g ambrette seed into 8.7 g perfumer's "
    "alcohol (about 13% aromatics). Stir, rest 24 hours, then macerate 3 "
    "weeks in a dark bottle, shaking once a week. For skin, dilute 3 parts "
    "blend to 1 part alcohol (about 10% EDT strength). Wear 1-2 sprays on "
    "warm skin; store cool, dark and sealed. Ready when the saffron edge "
    "softens and the amberwood hums underneath."
)


def write_entry():
    """Write the recipe to /output/entry.txt (gate: 1-1000 chars)."""
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    write_entry()
