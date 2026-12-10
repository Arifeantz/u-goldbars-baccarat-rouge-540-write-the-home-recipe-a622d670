#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 inspired-by home recipe entry."""

from pathlib import Path

ENTRY = """Original inspired-by blend, not the commercial formula: 9 public notes, 40 drops = 2ml concentrate (20 drops/ml).
Buy from a perfumery supplier, pre-diluted 10% in DPG unless stated.
BASE: ambroxan 10% 12 drops (ambergris glow); Iso E Super 8 (amberwood); ethyl maltol 10% 6 (sugar cane, behind ambroxan because more turns candy); fir balsam absolute 10% 1; cedarwood 1 (cedar); oakmoss absolute 10% 1 (tiny: sensitiser).
HEART/TOP: Hedione 5 + jasmine absolute 10% 3 (airy jasmine); safraleine 1% 3 (saffron; 1% because neat turns medicinal).
12+8+6+1+1+1+5+3+3=40. Mix base→heart→top in glass, swirl 2min, rest 7 days dark. Add 8ml perfumer's alcohol: 2+8=10ml, 20% extrait.
Macerate 21 days cool/dark, shake daily week 1, then weekly. Settled: clear, alcohol blast gone, opening fused to sweet amber; cloudy = rest 7 more days.
Patch-test 1 drop inside elbow, 24h; stop if itch/redness. Apply 2 sprays (~0.2ml) to pulse points, don't rub. Store upright, amber glass, cool/dark."""

def main() -> None:
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path(__file__).resolve().parent
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} characters)")

if __name__ == "__main__":
    main()
