"""Saves your IBM Quantum API key in your home folder, not in this repo."""
from getpass import getpass

from qiskit_ibm_runtime import QiskitRuntimeService

if __name__ == "__main__":
    print("Paste your API key and press Enter. Nothing will show as you paste.")
    key = getpass("API key: ").strip()
    if not key:
        raise SystemExit("No key entered. Nothing was saved.")
    QiskitRuntimeService.save_account(token=key, set_as_default=True, overwrite=True)
    print("Saved. Checking the connection...")
    service = QiskitRuntimeService()
    print("Connected. Machines you can use:", [b.name for b in service.backends()])
