import os

RECIPE = """Midnight Bitter Vanilla - 30.00g, 15% perfume
Weigh (0.01g scale): coffee CO2 extract 1.30g; vanilla absolute 1.00g; cedarwood oil 0.55g; jasmine absolute 0.45g; patchouli oil 0.45g; orange-blossom absolute 0.30g; pear accord 0.30g; pink-pepper oil 0.15g; perfumer's alcohol 25.50g. Aromatics 4.50g.
1) Alcohol in amber glass; stir in vanilla, then coffee, till dispersed (brief warm-water bath if thick, never flame). 2) Add cedar, patchouli, jasmine, orange blossom, pear, then pink pepper last. Cap, shake 1 min.
Coffee leads vanilla; no caramel/milk notes, so dark bitter gourmand, not cafe latte. Florals/pear only lift; patchouli/cedar ground without swamping.
Macerate dark/cool 14-21 days, shake daily week 1. Blotter-test days 7 and 14; rest 48h after last shake, decant off sediment.
Patch test: 1 drop inner elbow, wait 24h; do not use if red/itchy. External only; avoid eyes/broken skin; keep from flame/children; check supplier IFRA limits."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(len(RECIPE))
