"""Checks that everything the course needs is installed and working."""
import sys

if sys.version_info < (3, 10):
    sys.exit(f"Python 3.10 or newer is needed. You have {sys.version.split()[0]}.")
print(f"Python {sys.version.split()[0]} ... ok")

try:
    import matplotlib  # noqa: F401
    import pylatexenc  # noqa: F401
    import qiskit
    import qiskit_aer
    import qiskit_ibm_runtime
except ImportError as error:
    sys.exit(f"Missing package: {error.name}\nRun: pip install -r requirements.txt")
print(f"Qiskit {qiskit.__version__} ... ok")
print(f"Qiskit Aer {qiskit_aer.__version__} ... ok")
print(f"IBM Runtime {qiskit_ibm_runtime.__version__} ... ok")

# Run a tiny circuit: flip a qubit from 0 to 1, then measure it.
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

circuit = QuantumCircuit(1)
circuit.x(0)
circuit.measure_all()
counts = AerSimulator().run(circuit, shots=100).result().get_counts()
if counts != {"1": 100}:
    sys.exit(f"The test circuit gave an unexpected result: {counts}")
print("Test circuit ... ok")
print("\nAll good! You are ready for section 3.")
