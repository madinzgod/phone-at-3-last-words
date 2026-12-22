"""Your Phone at 3%: one dying line, written to /output/entry.txt."""

import os

LINE = (
    "I have 3% left, so choose: the boarding pass, your ex's apology, "
    "or the flashlight — I can't save all three of you."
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
