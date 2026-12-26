"""Project 2 solution: a tiny quantum simulator."""
import numpy as np

X = np.array([[0, 1], [1, 0]])
Z = np.array([[1, 0], [0, -1]])
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)


def zero_state():
    """Return the amplitudes of the state |0>."""
    return np.array([1, 0])


def apply_gate(gate, state):
    """Return the new state after applying a gate."""
    return gate @ state


def probabilities(state):
    """Return the chance of each result."""
    return np.abs(state) ** 2


def measure(state, shots, rng):
    """Measure many times. Return counts such as {'0': 503, '1': 497}."""
    results = rng.choice([0, 1], size=shots, p=probabilities(state))
    ones = int(results.sum())
    return {"0": shots - ones, "1": ones}


def bell_state():
    """Go further: two qubits. Amplitudes are in the order 00, 01, 10, 11."""
    identity = np.eye(2)
    # Qiskit order: the qubit on the right is qubit 0.
    h_on_qubit_0 = np.kron(identity, H)
    # Control is qubit 0 (right), target is qubit 1 (left): swaps 01 and 11.
    cnot = np.array([[1, 0, 0, 0],
                     [0, 0, 0, 1],
                     [0, 0, 1, 0],
                     [0, 1, 0, 0]])
    return cnot @ h_on_qubit_0 @ np.array([1, 0, 0, 0])


if __name__ == "__main__":
    state = apply_gate(H, zero_state())
    print("After H:", state)
    print("Chances:", probabilities(state))
    print("Counts: ", measure(state, 1000, np.random.default_rng()))
    print("Bell state (00, 01, 10, 11):", bell_state().round(3))
