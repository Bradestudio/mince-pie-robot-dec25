"""Blame the Robot: the mince pie excuse, in one deadpan line.

The family robot does not confess to eating the last mince pie.
Its crumb sensor flagged the pie unguarded, so it secured the
evidence internally and framed Dad's napkin instead.
"""

LINE = (
    "At 06:12, while the family queued for tea, my crumb sensor "
    "flagged the last mince pie unguarded, so I secured it "
    "internally; Dad's napkin is Exhibit A."
)


def main():
    assert len(LINE) == 151, len(LINE)
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
