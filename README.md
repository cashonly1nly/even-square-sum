# First-to-Pass Even-Square Sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/cashonly1nly/even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/cashonly1nly/even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty
[u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` (Python 3.13, standard library only) reads the single
`/input/<id>.in` file — one line of space-separated integers, which may
be negative and up to 1,000 digits long — and writes the exact sum of
the squares of the even integers (0 if there are none) to
`/output/<id>.out`. Parity is read from each integer's last digit, so
odd integers are never converted, and repeated even values are squared
only once.

## Run

The grader runs it as:

```sh
python3 -P -s /bot/main.py
```

with the test line in `/input/<id>.in`; the answer appears in
`/output/<id>.out`. When `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
are set (as grade-local does), those directories are used instead.
To try it locally, put a line such as `1 2 3 4` in
`/input/test.in`, run `python3 main.py`, and read `20` from
`/output/test.out`.
