import os

LINE = (
    "Yes, borrow the truck. Bring back my 10mm socket first, "
    "it's been 3 years. Your brother already called dibs on the toolbox."
)


def main():
    # Gate: one dad-reply line, 1-160 characters, no newline.
    # Fail loudly rather than write an entry the judge never sees.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
