import os

GATE_MAX = 180

LINE = (
    "I stir 100g coarse, sea-salt-crumb coffee into 500g room-temp water, "
    "cover 16 hours, filter without squeezing, then dilute 1:1 over ice "
    "— patience, not pressure, kills bitterness."
)


def main():
    """Write the one-line cold brew concentrate recipe (179 of 180 gate chars)."""
    assert 1 <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
