# knight-tour-backtracking

A knight's tour - a sequence of knight moves visiting every square
of an n x n board exactly once - built entirely from scratch via
backtracking guided by Warnsdorff's rule.

## Decisions worth knowing

- **Plain unordered backtracking is intractable for this problem**
  on anything bigger than a small board - the search tree is
  exponential, and a naive depth-first search trying moves in a
  fixed order can take an extremely long time to either find a
  tour or exhaust all possibilities. Warnsdorff's rule - always
  trying the move that leads to the square with the *fewest*
  onward moves first - is what makes an 8x8 (or larger) tour
  findable in a fraction of a second: a square with few remaining
  options is more likely to become unreachable later if it's left
  for last, so visiting it early avoids painting the search into a
  corner.
- **Backtracking is still used, not just a greedy Warnsdorff
  walk**: candidates at each step are sorted by Warnsdorff's
  heuristic and tried in that order, but if a choice leads to a
  dead end, the search backtracks and tries the next-best
  candidate - the heuristic makes the search fast in practice, but
  correctness still comes from genuine backtracking, not blind
  faith in the heuristic always working.
- **`is_valid_tour` is a fully independent verification function**
  - it does not call into any of the tour-finding logic at all,
  checking from scratch that every square is visited exactly once
  and every consecutive pair is a legal knight move apart - used
  throughout the tests to verify what the search actually produced
  rather than just trusting that it "didn't crash."

## Usage

```python
from knight_tour_backtracking import find_knight_tour, is_valid_tour

tour = find_knight_tour(8, start=(0, 0))
is_valid_tour(8, tour)  # True
```

## Tests

`pytest` (13 tests) plus an end-to-end demo: a puzzle-level-
generator scenario on a full 8x8 board (timed, to confirm
Warnsdorff's rule keeps the search fast), smaller boards, a
non-corner starting square, boards too small to have any tour,
and independent verification catching a deliberately broken tour.

- Every found tour is checked with the fully independent
  `is_valid_tour`, not just trusted because the search returned
  without error - this is the strongest correctness guarantee
  available here, short of an exhaustive proof.

## Known limitations

- This finds *a* valid tour, not every possible tour, and does not
  attempt to find a "closed" tour (one that ends a knight's move
  away from its own start) specifically - it stops at the first
  complete open tour Warnsdorff-guided backtracking finds.
- For boards smaller than 5x5 (other than the trivial 1x1 case),
  whether a tour exists depends on the specific size; this
  implementation does not special-case known impossible sizes and
  simply lets the backtracking search exhaust itself to discover
  that no tour exists, which is fast only because those boards are
  so small.
