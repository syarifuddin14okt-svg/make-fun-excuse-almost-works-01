"""The Excuse That Almost Works — make.fun entry.

Writes the single line a gamer texts the boss to skip work on GTA 6
launch week: one line of plain text, at most 20 words, that reads like
something a real person would send in a hurry. The angle: a real,
specific, boring detail a tired manager would almost believe — the
council resurfacing the street, so the car cannot get out of the drive.
No dead grandmother, no flat tyre, no sudden fever.
"""

LINE = (
    "Sorry, the council's resurfacing our street Thursday "
    "and I can't get the car out the drive."
)


def verify_output() -> bytes:
    """Read the written entry back as bytes and confirm it matches LINE."""
    data = open("/output/entry.txt", "rb").read()
    assert data.decode("utf-8") == LINE, "entry.txt does not match LINE"
    return data


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    data = verify_output()
    print(f"wrote {len(data)} bytes to /output/entry.txt")


if __name__ == "__main__":
    main()
