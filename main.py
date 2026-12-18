"""One Line: The Fridge at Midnight — write the one-sentence entry to /output/entry.txt."""

import os

ENTRY = (
    "Opening the fridge at midnight, I drank three tablespoons of maple syrup "
    "straight from the bottle and checked my pulse for impending pancakes."
)


def main() -> None:
    # 参赛要求：单句、1-280 字符、UTF-8 非空白，写出前先自检。
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # 只写一句正文加结尾换行，不带多余空白。
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY.strip() + "\n")


if __name__ == "__main__":
    main()
