"""One Line, 2027 entry: write the single prediction sentence to entry.txt."""

import os

LINE = (
    "By late 2027, AI will beat every human Bitcoin fund manager by doing "
    "nothing, and gold will beat them both by doing it for 5,000 years."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
