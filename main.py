import os

ENTRY = """Crystal Amber: an inspired-by home blend, not a copy of Baccarat Rouge 540.
Makes 50 ml at 20%: 10.0 ml concentrate + 40 ml perfumer's alcohol (SDA 40B). Buy stocks from a perfumery supplier; measure by 1-ml syringe.
Concentrate (ml): ambroxan 20% in DPG 2.0 (ambergris glow); Amber Xtreme 10% in DPG 1.0 (amberwood); cedarwood Virginia 1.2; Hedione 1.0; jasmine sambac absolute 20% 1.0; fir balsam absolute 20% 0.8; ethyl maltol 10% in DPG 1.4 (sugar cane); safraleine 0.4 (saffron); oakmoss absolute 20% 0.2; DPG 1.0. Total 10.0.
Warm absolutes in warm water 5 minutes. Add DPG, ambroxan, amberwood, cedar, Hedione; swirl. Add fir, jasmine, ethyl maltol, oakmoss, then safraleine last for brightness. Cap 48 hours, add alcohol, bottle.
Macerate 3-4 weeks dark/cool, shaking daily week one; judge only then, as sugary saffron melts into amberwood/fir. Store upright, cool. Wear 2 sprays max. Patch-test; keep from flame/eyes; never raise oakmoss (IFRA caution)."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
