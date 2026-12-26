"""Project 3: Grover's search on two qubits. Fill in the three TODOs."""
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

simulator = AerSimulator()


def oracle(marked):
    """Return a circuit that flips the sign of one box, such as "10".

    Remember: the character on the RIGHT is qubit 0.
    """
    circuit = QuantumCircuit(2)
    # TODO: put X on each qubit that should be 0.
    # TODO: apply CZ.
    # TODO: put the same X gates again to undo them.
    raise NotImplementedError("oracle is not written yet")


def diffuser():
    """Return a circuit that boosts the marked box."""
    circuit = QuantumCircuit(2)
    # TODO: H on both, X on both, CZ, X on both, H on both.
    raise NotImplementedError("diffuser is not written yet")


def grover_circuit(marked):
    """Return the full search circuit, without measurement."""
    circuit = QuantumCircuit(2)
    # TODO: H on both qubits, then add the oracle, then the diffuser.
    raise NotImplementedError("grover_circuit is not written yet")


def search(marked, shots=1000):
    """Run the search and return the counts."""
    circuit = grover_circuit(marked)
    circuit.measure_all()
    return simulator.run(circuit, shots=shots).result().get_counts()


if __name__ == "__main__":
    for box in ["00", "01", "10", "11"]:
        print(f"Prize in {box}: found {search(box)}")
