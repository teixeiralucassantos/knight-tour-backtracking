"""Knight's tour - a sequence of knight moves visiting every
square of an n x n board exactly once - built from scratch via
backtracking guided by Warnsdorff's rule: at each step, try the
move that leads to the square with the *fewest* onward moves
first, since that square is the most likely to become stranded
later if left for last. Plain unordered backtracking is
exponential and cannot find a full tour on anything bigger than a
small board in reasonable time; Warnsdorff's rule is what makes
this tractable."""

from __future__ import annotations

__all__ = ["find_knight_tour", "is_valid_tour", "KnightTourError"]

_KNIGHT_MOVES = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1),
]


class KnightTourError(ValueError):
    pass


def _on_board(n: int, row: int, col: int) -> bool:
    return 0 <= row < n and 0 <= col < n


def _onward_move_count(n: int, visited: list[list[bool]], row: int, col: int) -> int:
    """Counts how many not-yet-visited squares a knight at
    (row, col) could move to next - Warnsdorff's "accessibility"
    of a square, used to rank candidate moves.
    """
    count = 0
    for dr, dc in _KNIGHT_MOVES:
        nr, nc = row + dr, col + dc
        if _on_board(n, nr, nc) and not visited[nr][nc]:
            count += 1
    return count


def _tour_from(n: int, start: tuple[int, int]) -> list[tuple[int, int]] | None:
    visited = [[False] * n for _ in range(n)]
    path = [start]
    visited[start[0]][start[1]] = True

    def backtrack() -> bool:
        if len(path) == n * n:
            return True

        row, col = path[-1]
        candidates = []
        for dr, dc in _KNIGHT_MOVES:
            nr, nc = row + dr, col + dc
            if _on_board(n, nr, nc) and not visited[nr][nc]:
                candidates.append((nr, nc))

        candidates.sort(key=lambda cell: _onward_move_count(n, visited, *cell))

        for nr, nc in candidates:
            visited[nr][nc] = True
            path.append((nr, nc))
            if backtrack():
                return True
            path.pop()
            visited[nr][nc] = False

        return False

    return path if backtrack() else None


def find_knight_tour(n: int, start: tuple[int, int] = (0, 0)) -> list[tuple[int, int]]:
    """Finds a full knight's tour on an n x n board starting from
    `start`, returning the sequence of n*n (row, col) squares
    visited in order. Raises `KnightTourError` if `start` is off
    the board, or if no tour could be found (which, for boards of
    size 5 and above, should not happen with Warnsdorff's rule
    guiding the search, but a small board like 2x2 or 3x3 has no
    tour at all regardless of starting square).
    """
    if n < 1:
        raise KnightTourError("board size must be at least 1")
    if not _on_board(n, *start):
        raise KnightTourError(f"start {start} is off the {n}x{n} board")

    tour = _tour_from(n, start)
    if tour is None:
        raise KnightTourError(f"no knight's tour exists on a {n}x{n} board from {start}")
    return tour


def is_valid_tour(n: int, tour: list[tuple[int, int]]) -> bool:
    """Verifies that `tour` is a genuine knight's tour on an n x n
    board: it visits every one of the n*n squares exactly once,
    and every consecutive pair of squares is a legal knight move
    apart.
    """
    if len(tour) != n * n:
        return False
    if len(set(tour)) != n * n:
        return False
    if any(not _on_board(n, r, c) for r, c in tour):
        return False
    for (r1, c1), (r2, c2) in zip(tour, tour[1:]):
        if (abs(r1 - r2), abs(c1 - c2)) not in {(1, 2), (2, 1)}:
            return False
    return True
