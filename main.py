#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One Line: The Fridge at Midnight 参赛入口。

把选定的一行句写到环境变量 OUTPUT_PATH 指定路径，
未指定时写到 /output/entry.txt。UTF-8 编码，
正文加结尾换行，自动创建父目录。
"""

import os
import sys

# 参赛句：免费模型生成并已选定，原文一字不改
SENTENCE = (
    "Opening the fridge at midnight, I drank three tablespoons of "
    "maple syrup straight from the bottle and checked my pulse for "
    "impending pancakes."
)

# 选定句的预期长度常量，用于防止误改
EXPECTED_LENGTH = 142


def self_check(text: str) -> None:
    """写出前自检，任一项不满足即抛 AssertionError。"""
    # 单行无换行
    assert "\n" not in text and "\r" not in text, "必须单行无换行"
    # 长度须在 1-280 字符之间，且与选定句预期长度一致
    assert 1 <= len(text) <= 280, "长度须在 1-280 字符之间"
    assert len(text) == EXPECTED_LENGTH, "长度与选定句不一致"
    # 非纯空白
    assert text.strip() != "", "不能是纯空白"
    # 恰一个句号且以句号结尾
    assert text.count(".") == 1, "必须恰好一个句号"
    assert text.endswith("."), "必须以句号结尾"


def main() -> int:
    self_check(SENTENCE)

    # 输出路径：优先读环境变量，默认 /output/entry.txt
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

    # 自动创建父目录
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)

    # 以 UTF-8 写出正文加结尾换行
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
