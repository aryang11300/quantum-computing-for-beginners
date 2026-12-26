"""Project 3 solution: Grover's search on two qubits."""
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

simulator = AerSimulator()


def oracle(marked):
    """Return a circuit that flips the sign of one box, such as "10"."""
    circuit = QuantumCircuit(2)
    # The character on the right is qubit 0, so read the text backwards.
    zeros = [qubit for qubit, bit in enumerate(reversed(marked)) if bit == "0"]
    for qubit in zeros:
        circuit.x(qubit)
    circuit.cz(0, 1)
    for qubit in zeros:
        circuit.x(qubit)
    return circuit


def diffuser():
    """Return a circuit that boosts the marked box."""
    circuit = QuantumCircuit(2)
    circuit.h([0, 1])
    circuit.x([0, 1])
    circuit.cz(0, 1)
    circuit.x([0, 1])
    circuit.h([0, 1])
    return circuit


def grover_circuit(marked):
    """Return the full search circuit, without measurement."""
    circuit = QuantumCircuit(2)
    circuit.h([0, 1])
    circuit.compose(oracle(marked), inplace=True)
    circuit.compose(diffuser(), inplace=True)
    return circuit


def search(marked, shots=1000):
    """Run the search and return the counts."""
    circuit = grover_circuit(marked)
    circuit.measure_all()
    return simulator.run(circuit, shots=shots).result().get_counts()


def three_qubit_search(marked="101", rounds=2, shots=1000):
    """Go further: eight boxes and two rounds."""
    circuit = QuantumCircuit(3)
    circuit.h([0, 1, 2])
    zeros = [qubit for qubit, bit in enumerate(reversed(marked)) if bit == "0"]
    for _ in range(rounds):
        for qubit in zeros:
            circuit.x(qubit)
        circuit.ccz(0, 1, 2)
        for qubit in zeros:
            circuit.x(qubit)
        circuit.h([0, 1, 2])
        circuit.x([0, 1, 2])
        circuit.ccz(0, 1, 2)
        circuit.x([0, 1, 2])
        circuit.h([0, 1, 2])
    circuit.measure_all()
    return simulator.run(circuit, shots=shots).result().get_counts()


if __name__ == "__main__":
    for box in ["00", "01", "10", "11"]:
        print(f"Prize in {box}: found {search(box)}")
    print("Three qubits, prize in 101:", three_qubit_search())
