"""Write the Baccarat Rouge 540 home-recipe entry to /output/entry.txt."""

import os

ENTRY = """CRYSTAL AMBER, AT HOME (original, inspired by BR540's public notes)
From a perfumery supplier: ambroxan, Timbersilk (amberwood), Hedione, ethyl maltol, Safraleine (saffron), jasmine, cedarwood, fir balsam, low-allergen oakmoss; perfumer's alcohol, pipettes, amber bottle.
Concentrate = 100 drops (absolutes/ambroxan pre-diluted 10% in DPG; ethyl maltol 5% in alcohol): ambroxan 31, Timbersilk 20, Hedione 15, ethyl maltol 12, Safraleine 6, jasmine 5, cedarwood 5, fir balsam 4, oakmoss 2.
Mix base first (ambroxan, Timbersilk, cedar, fir, oakmoss), then Hedione/ethyl maltol, saffron/jasmine last. Rest 7 days, shaking daily.
Dilute 5 ml concentrate in 20 ml alcohol: 25 ml at 20%. Macerate sealed, dark, cool 3-4 weeks, shaking twice weekly. Settled when raw saffron melts into sweet, airy amber on a strip after 30 minutes.
Wear 2 sprays on pulse points; patch-test first. Store upright, away from heat/light. Too sweet: ethyl maltol 9. Too faint: ambroxan 34, Hedione 12."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
