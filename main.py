"""Your Phone at 3%: one dying line, written to /output/entry.txt."""

import os

LINE = (
    "At 3% I bequeath you 47 tabs, a decorative charger, and your ex "
    "mid-typing — plus a 6 a.m. alarm that dies with me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
