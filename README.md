# Exact Set Cover Benchmark

[![Bounty](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![Rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/siguzam/exact-set-cover-entry/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![Reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/siguzam/exact-set-cover-entry/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Uses integer bitmasks, essential-set and dominated-set reductions, and a greedy upper bound improved with local replacements. Branch and bound searches for the optimum using a packing lower bound and memoization for small remainders.

The result is the exact optimum; the implementation is deterministic and uses only the Python standard library.

## Run

```sh
python3 main.py
```
