"""Write one funny, realistic one-line prediction about 2030."""

import os

# Chosen after self-grading three variants on wit, believability,
# wholesomeness and punch: the smart-toothbrush chain is the most
# specific, plausible slice of ordinary 2030 life, with a warm sting
# everyone who has flossed the night before an appointment recognises.
LINE = (
    "In 2030, your toothbrush will email your dentist, your dentist "
    "will text you back, and you'll still floss only the night before "
    "your appointment."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
