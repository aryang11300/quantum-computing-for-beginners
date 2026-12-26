"""Checks your work. Add the word "solution" to check solution.py instead."""
import importlib
import sys

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


def check(sim):
    assert np.allclose(sim.zero_state(), [1, 0]), "zero_state should be [1, 0]"
    print("zero_state ... ok")

    assert np.allclose(sim.apply_gate(sim.X, sim.zero_state()), [0, 1]), "X on |0> should give [0, 1]"
    print("apply_gate ... ok")

    assert np.allclose(sim.probabilities(np.array([0.6, -0.8])), [0.36, 0.64]), "[0.6, -0.8] should give [0.36, 0.64]"
    assert np.allclose(sim.probabilities(np.array([0.6, 0.8j])), [0.36, 0.64]), "Use np.abs so complex amplitudes work too"
    print("probabilities ... ok")

    counts = sim.measure(np.array([0.6, 0.8]), 10_000, np.random.default_rng(1))
    assert set(counts) == {"0", "1"}, f"measure should return the keys '0' and '1', not {set(counts)}"
    assert sum(counts.values()) == 10_000, "The counts should add up to the number of shots"
    assert abs(counts["1"] - 6400) < 300, f"Expected about 6400 ones, got {counts['1']}"
    print("measure ... ok", counts)

    for recipe in ["H", "HH", "HZH", "XH", "HXZH", "XHZ"]:
        state, circuit = sim.zero_state(), QuantumCircuit(1)
        for letter in recipe:
            state = sim.apply_gate(getattr(sim, letter), state)
            getattr(circuit, letter.lower())(0)
        assert np.allclose(state, Statevector(circuit).data), f"Doesn't match Qiskit for the gates {recipe}"
    print("matches Qiskit ... ok")


if __name__ == "__main__":
    name = "solution" if "solution" in sys.argv[1:] else "starter"
    try:
        check(importlib.import_module(name))
    except (AssertionError, NotImplementedError) as problem:
        sys.exit(f"Not yet: {problem}")
    print("\nProject 2 complete! You wrote a quantum simulator.")
