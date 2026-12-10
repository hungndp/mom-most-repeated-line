#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes the entrant's mom's most repeated dinner-table line to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is the sentence said at every family dinner, word for word
the way Mom says it: the rice has gone cold, she has reheated it for
the third time, and the price of not eating is tonight's bubble-tea
money.
"""

import os
import sys

LINE = (
    "Ăn đi con, cơm nguội từ 6 giờ mẹ hâm lại lần thứ ba rồi đấy, "
    "bát canh rau muống cũng nguội tanh — không ăn thì tối nay "
    "khỏi xin 20 nghìn mua trà sữa."
)

OUTPUT_NAME = "entry.txt"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def check_gate(line: str) -> None:
    """Refuse to write a line the sealed scorer would reject."""
    count = len(line)
    if not (GATE_MIN_CHARS <= count <= GATE_MAX_CHARS):
        raise ValueError(
            f"line is {count} characters, outside the "
            f"{GATE_MIN_CHARS}–{GATE_MAX_CHARS} gate"
        )
    if not line.strip():
        raise ValueError("line must not be only white space")


def main() -> int:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
