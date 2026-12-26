"""Project 2: your own one-qubit simulator. Fill in the four TODOs."""
import numpy as np

X = np.array([[0, 1], [1, 0]])
Z = np.array([[1, 0], [0, -1]])
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)


def zero_state():
    """Return the amplitudes of the state |0>."""
    # TODO: return a NumPy array with two numbers.
    raise NotImplementedError("zero_state is not written yet")


def apply_gate(gate, state):
    """Return the new state after applying a gate."""
    # TODO: multiply the matrix by the vector.
    raise NotImplementedError("apply_gate is not written yet")


def probabilities(state):
    """Return the chance of each result."""
    # TODO: square the size of each amplitude.
    raise NotImplementedError("probabilities is not written yet")


def measure(state, shots, rng):
    """Measure many times. Return counts such as {'0': 503, '1': 497}.

    rng is a NumPy random generator, made with np.random.default_rng().
    """
    # TODO: pick 0 or 1 at random, `shots` times, using the probabilities.
    # TODO: count them and return a dictionary with the keys '0' and '1'.
    raise NotImplementedError("measure is not written yet")


if __name__ == "__main__":
    state = apply_gate(H, zero_state())
    print("After H:", state)
    print("Chances:", probabilities(state))
    print("Counts: ", measure(state, 1000, np.random.default_rng()))
