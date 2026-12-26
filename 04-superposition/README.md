# 4. Superposition and the Hadamard gate

## The Hadamard gate

The **Hadamard gate**, or **H**, takes a qubit in |0⟩ and puts it in an equal blend of |0⟩ and |1⟩. On the globe from section 3, the arrow swings from the north pole to the equator.

Measure now and you get 0 half the time and 1 half the time.

## Isn't that just a coin flip?

Good question, and the answer is the heart of this section.

A coin spinning in the air is *already* a normal object. We just don't know how it will land. If a qubit after H were like that, a second H should leave it random, because shaking a random coin again gives you a random coin.

Here is what really happens:

| Circuit | Result |
|---|---|
| H, then measure | 0 or 1, 50/50 |
| H, H, then measure | **Always 0** |

The second H brings the qubit *back* to |0⟩, every time. Randomness can't be undone like that. So a superposition isn't "secretly 0 or 1 and we don't know which". It is a definite state of its own.

You will see exactly *why* this works in section 10.

## Two kinds of 50/50

H also works on |1⟩. It gives another equal blend, and measuring it is also 50/50. The two blends have names:

- H on |0⟩ gives |+⟩ ("plus")
- H on |1⟩ gives |−⟩ ("minus")

Measure them and you can't tell them apart. Apply another H first and you can: |+⟩ goes back to 0, and |−⟩ goes back to 1. There is hidden information that simple measuring doesn't show. It is called **phase**, and it turns out to be very useful.

## More qubits, more possibilities

Put H on 3 qubits and you get an equal blend of all 8 patterns: 000, 001, 010, and so on up to 111. With *n* qubits there are 2ⁿ patterns.

Remember myth 2 from section 1, though. When you measure, you still get just **one** pattern.

## Try it

Open [`notebook.ipynb`](notebook.ipynb). You will run H, H twice, and H on three qubits, and look at the results as bar charts.

## Common mistakes

- **Thinking H means "make it random".** H is an exact, reversible step. The randomness appears when you measure.
- **Measuring in the middle.** H, measure, H is *not* the same as H, H. You will test this in the exercises.

## Check yourself

1. What do you get from H, H, H, then measure?
2. How many patterns are in the superposition after H on 5 qubits?
3. How can you tell |+⟩ from |−⟩?

<details><summary>Answers</summary>

1. 50/50. The first two cancel, so one H is left.
2. 2⁵ = 32.
3. Apply H and measure. |+⟩ always gives 0 and |−⟩ always gives 1.

</details>

**Next:** [5. Project 1: Quantum dice](../05-project-quantum-dice/)
