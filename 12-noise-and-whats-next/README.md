# 12. Noise, limits and what's next

## Real quantum computers make mistakes

Our simulator is perfect. Real machines aren't. Errors come from three main places:

- **Gate errors.** Each gate is slightly off. Two-qubit gates like CNOT are usually worse than one-qubit gates.
- **Decoherence.** Qubits lose their quantum state after a short time, because heat, vibration and stray signals disturb them. Many quantum chips are kept colder than outer space to reduce this.
- **Readout errors.** Sometimes a qubit is 1 and the machine reads 0.

All of this is called **noise**.

## Errors add up

Say each gate works 99% of the time. That sounds great. But the chance that *every* gate works is 0.99 multiplied by itself once per gate:

| Gates | Chance that all work |
|---|---|
| 1 | 99% |
| 10 | 90% |
| 100 | 37% |
| 500 | less than 1% |

This is why long algorithms, like breaking encryption, are out of reach for now. Better gates help a lot: at 99.9%, 100 gates give you about 90%.

## Fixing it: error correction

The simplest idea is to repeat yourself. Send 000 instead of 0. If one gets flipped and you receive 010, take a majority vote and you still get 0.

Quantum error correction is trickier. You can't copy an unknown qubit, and measuring one disturbs it. The solution is to spread one good "logical" qubit across many physical qubits, and measure only whether they *agree*. Depending on how good the hardware is, one logical qubit may need hundreds of physical ones or more. This is one of the most active areas of research.

## Try it

Open [`notebook.ipynb`](notebook.ipynb). You will run a Bell state on a simulated noisy chip, then watch the errors grow as the circuit gets longer. If you set up IBM in section 6, compare with a real machine.

## What you can do now

You started with no quantum knowledge. Now you can:

- explain qubits, superposition, entanglement and interference without the myths
- write and run quantum circuits in Qiskit
- do the math by hand and in NumPy
- build a simulator from scratch
- build Grover's algorithm and explain why it works

## Where to go next

- **[IBM Quantum Learning](https://quantum.cloud.ibm.com/learning)**: free courses that go deeper into the math.
- **[Quantum Country](https://quantum.country)**: a free essay with built-in memory practice.
- ***Quantum Computation and Quantum Information*** by Nielsen and Chuang: the standard textbook. It is university level, so save it for later.

**Topics to look up:** quantum teleportation, BB84 (secret keys using qubits), the quantum Fourier transform, Shor's algorithm, and QAOA for optimization.

## Last quiz

1. Each gate works 99% of the time. Why is a 500-gate circuit a problem?
2. Why can't you protect a qubit by simply copying it?
3. A friend says "quantum computers try all the answers at once". What do you tell them?

<details><summary>Answers</summary>

1. 0.99 to the power of 500 is under 1%, so almost every run has at least one error.
2. An unknown quantum state can't be copied. This is called the no-cloning theorem.
3. Measuring gives only one answer. Quantum algorithms use interference so that wrong answers cancel and the right one becomes likely.

</details>

[Back to the start](../README.md)
