"""Project 1: a quantum coin and a quantum die. Fill in the two TODOs."""
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

simulator = AerSimulator()


def flip_coin():
    """Return "heads" or "tails", each with a 50% chance."""
    # TODO: make a circuit with one qubit, apply H, and measure.
    # TODO: run it with shots=1. Return "heads" for 0 and "tails" for 1.
    raise NotImplementedError("flip_coin is not written yet")


def roll_die():
    """Return a whole number from 1 to 6, each equally likely."""
    # TODO: use three qubits to get a number from 0 to 7.
    # TODO: if it is 0 or 7, roll again. Otherwise return it.
    raise NotImplementedError("roll_die is not written yet")


if __name__ == "__main__":
    print("Coin:", flip_coin())
    print("Die: ", roll_die())
