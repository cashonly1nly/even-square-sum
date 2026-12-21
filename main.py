"""First-to-Pass Even-Square Sum entry.

Reads the single <id>.in file in the input directory (one line of
space-separated integers) and writes the sum of the squares of the
even integers to <id>.out in the output directory. The directories
come from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when set (grade-local
hands them over that way) and fall back to /input and /output.
Exact big-integer arithmetic throughout.
"""

import os
import sys

# Inputs are at most 1,000 digits and the answer at most 2,006, both
# under Python's default conversion limit; raise it anyway so nothing
# near the boundary can ever trip it.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(100_000)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()

    # Parity is decided by the last digit, so odd integers (which can be
    # 1,000 digits long) never need converting at all.
    total = 0
    squares: dict[bytes, int] = {}  # repeated values square only once
    for token in data.split():
        if token[-1] in b"02468":
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, name[:-3] + ".out")
    with open(out_path, "w", encoding="ascii") as fh:
        fh.write(f"{total}\n")


if __name__ == "__main__":
    main()
