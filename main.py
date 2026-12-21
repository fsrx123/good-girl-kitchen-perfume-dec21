#!/usr/bin/env python3
"""Write the kitchen perfumery entry (max 1000 characters)."""
import os

ENTRY = """Good Girl, Inspired: Kitchen Perfumery (20g batch)
Inspired-by only; use cosmetic-grade fragrance oils/extracts, not food flavourings.

Top: almond 0.8g, coffee 0.6g
Heart: tuberose 0.9g, jasmine sambac 0.7g
Base: tonka bean 0.5g, cacao 0.3g, vanilla 0.7g
Carrier: perfumer's alcohol 15.5g

Method:
1. Weigh base, then heart, then top into a clean glass bottle on a 0.01g scale.
2. Add alcohol slowly, cap, and roll gently (do not shake hard) until clear.
3. Macerate 14 days in a dark cupboard; roll once daily. Rest 2 more days before use.
4. Decant into a labelled spray bottle, avoiding sediment.

Safety: Patch-test one drop inside the elbow; wait 24 hours and stop if redness/itching occurs. Flammable: keep from heat/flames. Avoid eyes, broken skin, ingestion, children and pets. Store cool and dark."""

assert len(ENTRY) <= 1000, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
