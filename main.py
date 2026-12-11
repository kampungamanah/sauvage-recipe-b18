import os

ENTRY = """Sauvage-inspired EDT, 30 ml at 15% (original home formula, not Dior's).

Concentrate, 10 ml (pipette/syringe):
Calabrian bergamot FCF oil 2.8 ml; ambroxan 10% in DPG 3.0 ml; lavender oil 1.6 ml; vanilla absolute 10% in DPG 1.4 ml; Sichuan pepper oil 0.35 ml; star anise oil 0.25 ml; DPG 0.6 ml.

In a glass vial mix DPG, ambroxan and vanilla first (woody base), then lavender, star anise and Sichuan pepper (spicy heart), bergamot last (citrus top). Cap, swirl, rest 24 hours. Add 4.5 ml concentrate to a 30 ml spray bottle, top slowly with 25.5 ml perfumer's alcohol (96%), shake gently.

Macerate sealed, dark and cool 3-4 weeks, shaking daily in week 1; rest 48 hours before use. If cloudy, chill overnight and coffee-filter.

Safety: patch-test inner elbow 24 hours; stop if irritated. Follow supplier/IFRA limits; use FCF bergamot. Alcohol is flammable: ventilate, no flames/heat, wear gloves, keep from eyes/broken skin. Label date/ingredients; store upright, cool, dark, away from children."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
