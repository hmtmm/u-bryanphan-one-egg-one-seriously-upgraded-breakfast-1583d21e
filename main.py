"""One egg, one smart addition: chili crisp.

A plain fried egg is fine but forgettable. One spoonful of chili crisp
changes everything at once — the red, garlicky oil fries the white into
lacy, crackly edges, then bastes the jammy yolk so every bite is seasoned
without any extra pan, sauce, or side dish. Naming the amount ("a spoon")
keeps it honest: this is still a one-pan, two-minute weekday breakfast,
just one you can picture — and crave — before the pan is even hot.
"""

import os

MAX_CHARS = 180

LINE = (
    "Fry the egg in a spoon of chili crisp until the edges lace and "
    "crackle, baste the jammy yolk with that red, garlicky oil, and "
    "eat it straight from the pan."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, max {MAX_CHARS}"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "round-trip mismatch"
    assert written.strip() == LINE and written.count("\n") == 1

    print(LINE)
    print(f"{len(LINE)} characters, {len(LINE.split())} words -> {out_path}")


if __name__ == "__main__":
    main()
