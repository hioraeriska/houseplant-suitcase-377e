"""One sentence from the houseplant that died on day six."""

import os

LINE = (
    "Nine days, one ice cube, one 'back soon' note: I died on day six, "
    "but first I planted my brownest leaf in your suitcase as evidence."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert "suitcase" in LINE and "evidence" in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
