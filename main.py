import os

ENTRY = "Inspired 10ml: top orange3 mandarin2 bergamot2 orange blossom2; heart Turkish rose5 jasmine4 ylang ylang2 mimosa1; base patchouli3 white musk3 vanilla1 vetiver1 tonka1 opoponax1 drops+8.5ml perfumer's alcohol. Rest dark 14d, shake daily. Patch-test diluted; flammable, avoid eyes."


def main():
    # Keep this little flacon inside the gate: a scent note that spills
    # past the limit would never reach the judge's blotter.
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("perfume entry overflowed its tiny bottle")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
