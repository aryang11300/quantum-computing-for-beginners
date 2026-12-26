"""Checks your work. Add the word "solution" to check solution.py instead."""
import importlib
import sys
from collections import Counter


def check(project):
    flips = Counter(project.flip_coin() for _ in range(400))
    assert set(flips) <= {"heads", "tails"}, f"flip_coin should return 'heads' or 'tails', not {set(flips)}"
    # A fair coin fails this less than once in a million runs.
    assert 150 <= flips["heads"] <= 250, f"The coin doesn't look fair: {dict(flips)}"
    print("flip_coin ... ok", dict(flips))

    rolls = Counter(project.roll_die() for _ in range(1200))
    assert set(rolls) == {1, 2, 3, 4, 5, 6}, f"roll_die should give 1 to 6, but gave {sorted(rolls)}"
    # Expected 200 of each. A die that wraps 0 and 7 around gives some sides 300.
    assert all(130 <= n <= 270 for n in rolls.values()), f"The die looks loaded: {dict(sorted(rolls.items()))}"
    print("roll_die ... ok", dict(sorted(rolls.items())))


if __name__ == "__main__":
    name = "solution" if "solution" in sys.argv[1:] else "starter"
    try:
        check(importlib.import_module(name))
    except (AssertionError, NotImplementedError) as problem:
        sys.exit(f"Not yet: {problem}")
    print("\nProject 1 complete!")
