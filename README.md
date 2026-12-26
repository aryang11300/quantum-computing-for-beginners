![Banner: the course title beside a Bloch sphere, a picture of a single qubit, on an interference pattern](assets/banner.png)

# Quantum Computing for Beginners

A free, hands-on course for people who are curious about quantum computing and have never touched it before. You will write real quantum programs, build your own tiny quantum simulator, and (if you like) run code on a real IBM quantum computer.

**You need:** basic algebra and a computer. A little Python helps, and section 2 has a short refresher.
**You don't need:** physics, calculus, or a paid account.

## The course

| # | Section | What you will do |
|---|---|---|
| 1 | [What quantum computing is and isn't](01-what-is-quantum-computing/) | Sort the facts from the hype |
| 2 | [Setup](02-setup/) | Install Python and Qiskit, run your first circuit |
| 3 | [Qubits and measurement](03-qubits-and-measurement/) | See what a qubit is and what measuring does to it |
| 4 | [Superposition](04-superposition/) | Use the Hadamard gate |
| 5 | [**Project 1: Quantum dice**](05-project-quantum-dice/) | Build a coin and a fair six-sided die |
| 6 | [IBM Quantum setup](06-ibm-quantum-setup/) | Run a circuit on real hardware (optional) |
| 7 | [Just enough math](07-just-enough-math/) | Vectors and matrices, only the parts we need |
| 8 | [**Project 2: Mini simulator**](08-project-mini-simulator/) | Write a quantum simulator from scratch |
| 9 | [Entanglement](09-entanglement/) | Link two qubits together |
| 10 | [Interference](10-interference/) | Make wrong answers cancel out |
| 11 | [**Project 3: Grover's search**](11-project-grover-search/) | Build a famous quantum algorithm |
| 12 | [Noise and what's next](12-noise-and-whats-next/) | See why real quantum computers make mistakes |

Go in order. Each section uses ideas from the ones before it.

## Quick start

```bash
git clone https://github.com/aryang11300/quantum-computing-for-beginners.git
cd quantum-computing-for-beginners
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python 02-setup/check_setup.py
jupyter lab
```

Stuck? [Section 2](02-setup/) goes through this one step at a time.

## How each section works

- **`README.md`**: the lesson, in plain English, with a short quiz.
- **`notebook.ipynb`**: code to run and change, ending with exercises.
- **`answers.ipynb`**: worked answers to the exercises. Try first, then look.
- **Projects** have `starter.py` (you fill it in), `check.py` (tells you if it works) and `solution.py`.

New word? Look in the [glossary](GLOSSARY.md).

## Feedback

Found a mistake or a confusing explanation? Please open an issue.

## License

[MIT](LICENSE). Use it, share it, teach with it.
