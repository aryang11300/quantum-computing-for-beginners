# 11. Project 3: Grover's search

You are going to build a real quantum algorithm, published by Lov Grover in 1996.

## The problem

Four closed boxes are labelled 00, 01, 10 and 11. One holds a prize. You can ask a helper "is it in this box?", and each question counts as one step.

With an ordinary computer you might need 3 questions. (If the first three are empty, it must be the fourth.) Grover's algorithm finds it with **one** use of the helper.

For bigger searches, ordinary checking takes about *N* steps and Grover's takes about √*N*. For a million items that is roughly 800 steps instead of up to a million.

## The recipe

It is the pattern from section 10: spread out, change a sign, mix.

**Step 1: spread out.** H on both qubits. All four amplitudes are 0.5.

**Step 2: the oracle marks the prize.** The **oracle** is the helper. It flips the *sign* of the prize's amplitude. If the prize is in 10:

| 00 | 01 | 10 | 11 |
|---|---|---|---|
| 0.5 | 0.5 | **−0.5** | 0.5 |

Measuring now would still give 25% each. The mark is hidden in the sign.

**Step 3: the diffuser boosts it.** The **diffuser** reflects every amplitude across the average. The average is (0.5 + 0.5 − 0.5 + 0.5) / 4 = 0.25. Each new value is 2 × 0.25 − old value:

- Unmarked: 0.5 − 0.5 = **0**
- Marked: 0.5 − (−0.5) = **1**

All the wrong answers cancel, and the right one is certain.

## Building the parts

**CZ gate.** CZ flips the sign of 11 and leaves the rest alone. So CZ by itself is the oracle for 11.

**Oracle for other boxes.** Turn the box you want into 11, apply CZ, and turn it back. For each qubit that should be **0**, put an X before and after the CZ. For 10, qubit 0 should be 0 (it's on the right!), so: X on qubit 0, CZ, X on qubit 0.

**Diffuser.** H on both, X on both, CZ, X on both, H on both. (This gives the reflection with every sign flipped. That makes no difference, because squaring removes it.)

## Your job

1. Fill in the three functions in [`starter.py`](starter.py).
2. Check your work:
   ```bash
   python 11-project-grover-search/check.py
   ```
3. Compare with [`solution.py`](solution.py).

## Hints

<details><summary>Hint 1: which qubits need X?</summary>

Reverse the text so position 0 matches qubit 0: `for qubit, bit in enumerate(reversed(marked)):`

</details>

<details><summary>Hint 2: gates on both qubits</summary>

`circuit.h([0, 1])` applies H to both.

</details>

<details><summary>Hint 3: joining circuits</summary>

`circuit.compose(oracle(marked), inplace=True)` adds one circuit to the end of another.

</details>

## Isn't the oracle cheating?

A fair question! In our toy version we tell the oracle the answer. In a real problem the oracle *checks* an answer without knowing it. Think of a Sudoku: checking a finished grid is easy, and finding one is hard. An oracle would flip the sign of any grid that follows the rules, and nobody needs to know the solution first.

## Go further

- Run the diffuser and oracle twice. Does the answer get better? (It gets worse! There is a right number of repeats, about 0.785 × √*N* for large *N*. Going past it overshoots.)
- Try three qubits. You need a CCZ gate (`circuit.ccz(0, 1, 2)`) and two rounds. You should find the prize about 94.5% of the time.

**Next:** [12. Noise and what's next](../12-noise-and-whats-next/)
