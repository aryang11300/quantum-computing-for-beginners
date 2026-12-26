# 2. Setup

By the end of this section you will have run your first quantum circuit. Allow 15 to 30 minutes, mostly waiting for downloads.

## What we are installing

- **Python**: the programming language. You need version 3.10 or newer.
- **Qiskit**: IBM's free toolkit for writing quantum programs.
- **Qiskit Aer**: a simulator, so your computer can pretend to be a quantum computer.
- **JupyterLab**: lets you run code in small blocks and see results right away.

## Step by step

**1. Check Python.** Open a terminal (Mac: Terminal, Windows: PowerShell) and type:

```bash
python3 --version
```

On Windows, use `python --version`. If it is missing or older than 3.10, install it from [python.org](https://www.python.org/downloads/). On Windows, tick **Add Python to PATH** in the installer.

**2. Get the course files.** With Git:

```bash
git clone https://github.com/aryang11300/quantum-computing-for-beginners.git
cd quantum-computing-for-beginners
```

No Git? On the GitHub page choose **Code → Download ZIP**, unzip it, and `cd` into the folder.

**3. Make a virtual environment.** This is a private box for the course's packages, so they can't clash with anything else.

```bash
python3 -m venv .venv              # Windows: python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
```

You should now see `(.venv)` at the start of the line. Do the *activate* step each time you open a new terminal.

**4. Install everything.**

```bash
pip install -r requirements.txt
```

**5. Test it.**

```bash
python 02-setup/check_setup.py
```

You want to see `All good!` at the end.

**6. Open the notebooks.**

```bash
jupyter lab
```

Your browser opens. Go into `02-setup` and open `notebook.ipynb`. Click a cell and press **Shift + Enter** to run it. Run cells from top to bottom.

## If something goes wrong

| Problem | Try this |
|---|---|
| `python3: command not found` | Use `python`. Still nothing? Install Python (step 1). |
| `No module named qiskit` | Your environment isn't active. Repeat the activate step. |
| PowerShell says running scripts is disabled | Run `Set-ExecutionPolicy -Scope Process RemoteSigned`, then activate again. |
| Notebook can't find qiskit | Close Jupyter, activate `.venv`, and start `jupyter lab` from that same terminal. |

## What is a circuit?

A quantum program is called a **circuit**. You read its picture left to right, like sheet music. Each horizontal line is a qubit, and each box on the line is something done to it.

Nearly every program in this course has the same four steps:

1. **Make** a circuit with some qubits.
2. **Add** gates.
3. **Measure**.
4. **Run** it many times and count the results.

## New to Python?

The notebook starts with a five-minute refresher covering variables, lists, dictionaries, loops and functions. That is all the Python we need.

**Next:** [3. Qubits and measurement](../03-qubits-and-measurement/)
