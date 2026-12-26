"""Project 1 solution: a quantum coin and a quantum die."""
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

simulator = AerSimulator()


def random_bits(number_of_qubits):
    """Put every qubit in superposition, measure once, return e.g. '101'."""
    circuit = QuantumCircuit(number_of_qubits)
    circuit.h(range(number_of_qubits))
    circuit.measure_all()
    counts = simulator.run(circuit, shots=1).result().get_counts()
    return list(counts)[0]


def flip_coin():
    """Return "heads" or "tails", each with a 50% chance."""
    return "heads" if random_bits(1) == "0" else "tails"


def roll_die():
    """Return a whole number from 1 to 6, each equally likely."""
    while True:
        number = int(random_bits(3), 2)  # 0 to 7
        if 1 <= number <= 6:
            return number
        # 0 and 7 don't exist on a die, so go round again.


if __name__ == "__main__":
    print("Coin:", flip_coin())
    print("Die: ", roll_die())
    print("Ten rolls:", [roll_die() for _ in range(10)])
