"""One-line note for the bathroom mirror.

Warmth first: hot water saved, coffee waiting in a chipped blue mug,
and a cat named Marjorie asleep in a slipper again.
"""

BEAT_WATER = "I saved you the hot water"
BEAT_COFFEE = "coffee's in the chipped blue mug"
BEAT_CAT = "Marjorie's asleep in your left slipper again"

LINE = BEAT_WATER + " — " + BEAT_COFFEE + ", and " + BEAT_CAT + "."


def write_entry(text):
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        pass


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
