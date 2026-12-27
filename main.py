import os

LINE = (
    "Sorry for the late reply \u2014 I answered you instantly in my head "
    "and only just remembered you can't actually hear my thoughts yet."
)


def main():
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    assert "http" not in LINE and "@" not in LINE
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
