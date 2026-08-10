# Minimum Coin Change

Two Python implementations — one iterative, one recursive — for finding the
minimum number of coins needed to make a given amount of money from a set of
available coin denominations.

## Problem

Given a list of coin denominations and a target amount, find the **smallest
number of coins** that sum exactly to that amount.

```
make_change(15, [1, 2, 5, 10, 12, 25]) → 2   (e.g. 5 + 10)
```

## Files

| Function                  | Approach                                   |
|----------------------------|---------------------------------------------|
| `make_change_Iterative`    | Nested loops over sorted coins (greedy-style search) |
| `make_change_Recursive`    | Recursive include/exclude search over coin indices |

## Usage

```python
coins = [1, 2, 5, 10, 12, 25]
amount = 15

min_coins, combination = make_change_Iterative(amount, coins)
print(min_coins, combination)   # 2 [5, 10]

min_coins = make_change_Recursive(amount, coins, len(coins) - 1, 0, 0, 0, float("inf"))
print(min_coins)                # 2
```

### `make_change_Iterative(amount, coins)`

**Parameters**
- `amount` (`int`) — target amount to make change for
- `coins` (`list[int]`) — available coin denominations

**Returns**
- `(min_coins, winner)` — a tuple of the minimum coin count (`int`) and the
  list of coins used (`list[int]`)

**How it works**
Sorts coins in descending order, then for every starting index, greedily
accumulates coins until it either hits the target (recording it as a
candidate if it beats the current best) or overshoots (backtracks one step
and stops that branch).

### `make_change_Recursive(amount, coins, index, size_of_winner, sumI, sumE, min_coins)`

**Parameters**
- `amount` (`int`) — target amount
- `coins` (`list[int]`) — available coin denominations
- `index` (`int`) — current coin index being considered (start at `len(coins) - 1`)
- `size_of_winner` (`int`) — running coin count (start at `0`)
- `sumI` / `sumE` (`int`) — running sums for the "include" / "exclude" branches (start at `0`)
- `min_coins` (`float`) — best solution found so far (start at `float("inf")`)

**Returns**
- `min_coins` (`float` or `int`) — the minimum number of coins found

**How it works**
At each coin index, it branches into two recursive calls — one that
conceptually includes the coin, one that excludes it — and returns the best
(minimum) result across both branches, down to the base case at `index == -1`.

## Requirements

- Python 3.x
- No external dependencies (only uses the standard library's `json.encoder.INFINITY`, which is equivalent to `float("inf")`)

## Running

```bash
python coin_change.py
```

This runs both implementations against the example (`amount=15`,
`coins=[1, 2, 5, 10, 12, 25]`) and prints the results.

## ⚠️ Known Limitations

This implementation has **not been verified as fully correct** for the
general minimum-coin-change problem:

- **`make_change_Iterative`** only considers *contiguous runs* of coins from
  a given starting point in the sorted list — it doesn't explore all
  possible combinations (e.g. skipping a coin mid-sequence), so it can miss
  the true optimal answer for some coin sets/amounts.
- **`make_change_Recursive`** mixes state across branches in a way that can
  produce incorrect results — recursive calls should typically use
  independent copies of the running sum/count, not shared mutable state
  passed straight through.
- Neither approach uses memoization, so the recursive version has
  exponential time complexity (`O(2^n)`) in the number of coins.

The standard, provably-correct approach for this problem is **dynamic
programming** (bottom-up, tracking the minimum coins for every sub-amount
from `0` to `amount`), which runs in `O(amount × len(coins))` time. Consider
replacing or validating these implementations with a DP solution before
relying on them for correctness-critical use cases.

## Example

```python
>>> make_change_Iterative(15, [1, 2, 5, 10, 12, 25])
(2, [5, 10])
```

## License

MIT
