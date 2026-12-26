# 3. Qubits and measurement

## A qubit has a state

A bit is 0 or 1. A qubit has a **state**, and we write the two basic states with a funny bracket:

- |0⟩, said "ket zero"
- |1⟩, said "ket one"

The bracket just means "this is a quantum state". Every qubit in Qiskit starts in |0⟩.

## A qubit you can picture

Think of an arrow stuck in the middle of a globe.

- Pointing to the **north pole**: |0⟩
- Pointing to the **south pole**: |1⟩
- Pointing **anywhere else**: a superposition

This globe is called the **Bloch sphere**. A gate is something that turns the arrow. It works for one qubit at a time.

## Your first gate: X

The **X gate** flips the arrow from north to south, so |0⟩ becomes |1⟩ and |1⟩ becomes |0⟩. It is the quantum version of NOT.

## Measurement

Measuring asks the qubit one question: *are you 0 or 1?* Three rules:

1. **You only get 0 or 1.** Never "a bit of both".
2. **The chance depends on the state.** An arrow near the north pole usually gives 0. An arrow on the equator gives 0 or 1 with equal chance.
3. **Measuring changes the qubit.** If you got 0, the qubit is now |0⟩. Measure again straight away and you get 0 again. The superposition is gone.

Rule 3 is the strange one. Checking a coin under your hand doesn't change the coin. Measuring a qubit really does change it.

## Why we use many shots

One measurement tells you very little. If a coin lands heads once, is it a fair coin? You can't tell. So we run the same circuit many times. Each run is a **shot**, and the totals are called **counts**:

```
{'0': 507, '1': 493}
```

That says: out of 1000 shots, 507 gave 0 and 493 gave 1. Run it again and you will get slightly different numbers. That is normal, and more shots bring you closer to the true probability.

## Try it

Open [`notebook.ipynb`](notebook.ipynb). You will flip a qubit, tilt the arrow part of the way with the **RY gate**, and see what measuring twice does.

## Common mistakes

- **Forgetting to measure.** With no measurement there are no counts, and Qiskit gives an error.
- **Expecting exactly 500/500.** Random results wobble. With 1000 shots, anything from about 470 to 530 is ordinary.

## Check yourself

1. A qubit starts in |0⟩. You apply X twice and measure. What do you get?
2. You measure a qubit and get 1. You measure it again right away. What do you get?
3. You run one shot and get 0. Can you be sure the qubit was in |0⟩?

<details><summary>Answers</summary>

1. Always 0. The second flip undoes the first.
2. 1. The first measurement left the qubit in |1⟩.
3. No. A superposition can also give 0. You need many shots.

</details>

**Next:** [4. Superposition](../04-superposition/)
