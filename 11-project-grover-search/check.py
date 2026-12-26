"""Checks your work. Add the word "solution" to check solution.py instead."""
import importlib
import sys

import numpy as np
from qiskit.quantum_info import Operator, Statevector

BOXES = ["00", "01", "10", "11"]


def same_up_to_sign(a, b):
    """True if two matrices match, ignoring an overall sign."""
    return np.allclose(a, b) or np.allclose(a, -b)


def check(project):
    for position, box in enumerate(BOXES):
        wanted = np.eye(4)
        wanted[position, position] = -1
        assert same_up_to_sign(Operator(project.oracle(box)).data, wanted), (
            f"oracle('{box}') should flip the sign of {box} only. Check the qubit order!")
    print("oracle ... ok")

    assert same_up_to_sign(Operator(project.diffuser()).data, np.full((4, 4), 0.5) - np.eye(4)), (
        "The diffuser isn't right yet. Compare it with the recipe in the README.")
    print("diffuser ... ok")

    for position, box in enumerate(BOXES):
        chance = Statevector(project.grover_circuit(box)).probabilities()[position]
        assert np.isclose(chance, 1), f"With the prize in {box}, it is found {chance:.0%} of the time, not 100%"
        assert project.search(box, shots=100) == {box: 100}, f"search('{box}') didn't find the prize"
    print("search ... ok, all four boxes found every time")


if __name__ == "__main__":
    name = "solution" if "solution" in sys.argv[1:] else "starter"
    try:
        check(importlib.import_module(name))
    except (AssertionError, NotImplementedError) as problem:
        sys.exit(f"Not yet: {problem}")
    print("\nProject 3 complete! You built Grover's algorithm.")
