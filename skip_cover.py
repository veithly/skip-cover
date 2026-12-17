"""Shortest offer sequence with an optional skip at each position."""
from __future__ import annotations


def _inputs(actions, starts, goal, limit):
    rows = tuple(tuple(r) for r in actions)
    if type(limit) is not int or limit < 0:
        raise ValueError("limit must be a nonnegative integer")
    if not rows:
        raise ValueError("at least one action is required")
    n = len(rows[0])
    if any(len(r) != n for r in rows):
        raise ValueError("different action widths")
    starts, goal = frozenset(starts), frozenset(goal)
    for s in (*rows, starts, goal):
        if any(type(i) is not int or not 0 <= i < n for i in s):
            raise ValueError("invalid state")
    return rows, starts, goal


def shortest(actions, starts, goal, limit):
    """Return a shortest tuple of action indices, or None if impossible.

    >>> shortest([[1, 2, 2]], {0, 1}, {2}, 2)
    (0, 0)
    """
    rows, starts, goal = _inputs(actions, starts, goal, limit)
    frontier = {goal: ()}
    for depth in range(limit + 1):
        candidates = {}
        for covered, word in frontier.items():
            if starts <= covered:
                return word
            if depth == limit:
                continue
            for i, row in enumerate(rows):
                new = covered.union(x for x, y in enumerate(row) if y in covered)
                if any(new <= old for old in candidates):
                    continue
                for old in [a for a in candidates if a < new]:
                    del candidates[old]
                candidates[new] = (i,) + word
        if candidates.keys() == frontier.keys():
            return None
        frontier = candidates
    return None
