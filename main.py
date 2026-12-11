# Baccarat Rouge 540 — home recipe (inspired-by blend, built from the
# public notes: saffron/jasmine top, amberwood/ambergris heart,
# fir balsam, cedar, sugar cane, ambroxan, oakmoss base).
# Writes the DIY recipe to /output/entry.txt (gate: 1-1000 UTF-8 chars).
import os

RECIPE = (
    "Baccarat Rouge 540 at home — inspired-by blend (makes 10 ml EDP).\n"
    "Concentrate: saffron absolute 2 drops, jasmine absolute 6 drops, "
    "amberwood 8 drops, ambroxan 10% dilution 10 drops, ambergris tincture "
    "3% 4 drops, fir balsam absolute 3 drops, cedarwood 4 drops, "
    "sugar-cane absolute 2 drops, oakmoss absolute 1 drop (keep tiny, IFRA-safe).\n"
    "Blend in order: saffron and jasmine first, then amberwood, ambroxan "
    "and ambergris; stir, add fir balsam, cedar, sugar cane and oakmoss last.\n"
    "Dilute: the 40 drops make about 2 ml of concentrate; top up with "
    "8 ml perfumer's alcohol to a 20% EDP strength.\n"
    "Macerate: seal, store dark and cool for 4 weeks, shaking twice a week; "
    "chill 24 h, then filter through a coffee filter.\n"
    "Wear: 1-2 sprays on warm skin (wrists, neck). It opens saffron-bright, "
    "dries to amber-sweet and woody, and lasts all day.\n"
    "Store cool, dark and upright; use within 12 months."
)

if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
    raise SystemExit(f"recipe must be 1-1000 chars, got {len(RECIPE)}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(f"wrote /output/entry.txt ({len(RECIPE)} chars)")
