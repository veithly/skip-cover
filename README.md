# Skip Cover

Find a shortest sequence of offered actions that lets every initial state
reach a target. Each participant can independently skip individual offers.
An action is a complete transition table on states numbered from zero.

    >>> from skip_cover import shortest
    >>> shortest([[1, 1, 2], [0, 2, 2]], [0, 1], [2], 3)
    (0, 1)
    >>> shortest([[0, 1]], [0], [1], 100) is None
    True

Use a nonempty collection of equally sized rows. The result is a tuple
of action indices in execution order, or None if no solution fits the
nonnegative integer limit. Input states must be valid indices.

Starting at the goal set, prepend one action at a time and add its inverse
image to the current set. Superset dominance is preserved under every
possible further prefix, so discarding subsets at equal depth is exact.
A stationary frontier certifies impossibility. Worst-case memory and time
are exponential; use for small finite automata, not large production flows.

Python 3.10+, no dependencies. Run python -m unittest and
python -m doctest README.md skip_cover.py. MIT licensed.
