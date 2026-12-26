# 7. Just enough math

So far we have used pictures. Now we look underneath. The good news: a qubit is a list of two numbers, and a gate is a small table of numbers. You need multiplication, addition and square roots.

## A qubit is two numbers

We write the state as a column with two numbers, called **amplitudes**:

$$|0\rangle = \begin{pmatrix}1\\0\end{pmatrix} \qquad |1\rangle = \begin{pmatrix}0\\1\end{pmatrix}$$

The top number belongs to 0 and the bottom number belongs to 1. A column of numbers is called a **vector**, so this is the **state vector**.

A general qubit has amplitude *a* for 0 and *b* for 1:

$$a|0\rangle + b|1\rangle = \begin{pmatrix}a\\b\end{pmatrix}$$

## From amplitudes to probabilities

**Square the amplitude to get the probability.** This is called the **Born rule**.

- Chance of 0 = *a*²
- Chance of 1 = *b*²

One of them must happen, so *a*² + *b*² = 1.

**Example.** If *a* = 0.6 and *b* = 0.8, then 0.36 + 0.64 = 1. You get 0 with a 36% chance and 1 with a 64% chance.

**Another.** For a 50/50 qubit we need *a*² = 0.5, so *a* = 1/√2 ≈ 0.707. That is why 0.707 appears all over quantum computing.

## Amplitudes can be negative

This is the big difference from ordinary probability. A probability can't be −0.7, but an amplitude can. Squaring removes the minus sign, so these two states both measure 50/50:

$$|+\rangle = \begin{pmatrix}0.707\\0.707\end{pmatrix} \qquad |-\rangle = \begin{pmatrix}0.707\\-0.707\end{pmatrix}$$

That minus sign is the hidden **phase** from section 4.

(Amplitudes can also be complex numbers. We don't need them in this course. With them, you square the *size* of the number.)

## A gate is a table

A gate is a 2 × 2 **matrix**:

$$X = \begin{pmatrix}0&1\\1&0\end{pmatrix} \qquad H = \frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix} \qquad Z = \begin{pmatrix}1&0\\0&-1\end{pmatrix}$$

To apply a gate, multiply the matrix by the vector. Take each row, multiply it by the column number by number, and add up:

$$\begin{pmatrix}p&q\\r&s\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix} = \begin{pmatrix}pa+qb\\ra+sb\end{pmatrix}$$

**X on |0⟩:** the top is 0·1 + 1·0 = 0 and the bottom is 1·1 + 0·0 = 1. That is |1⟩. The flip works!

**H on |0⟩:** the top is 0.707·1 + 0.707·0 = 0.707 and the bottom is the same. That is |+⟩.

**H again:** the top is 0.707·0.707 + 0.707·0.707 = 0.5 + 0.5 = **1**. The bottom is 0.707·0.707 − 0.707·0.707 = 0.5 − 0.5 = **0**. We are back at |0⟩.

Look at the bottom row. Two amounts of 0.5 *cancelled out*. That is why H twice gives 0 every time.

## Two qubits, four numbers

Two qubits have four possible results, so their state has four amplitudes: 00, 01, 10 and 11. Three qubits have eight. This is the doubling from section 1.

## Try it

Open [`notebook.ipynb`](notebook.ipynb). You will do these sums in NumPy, Python's math library, and check them against Qiskit.

## Check yourself

1. A qubit has amplitudes 0.8 and −0.6. What is the chance of measuring 1?
2. Can the amplitudes be 0.5 and 0.5?
3. Work out Z on |+⟩ by hand. Which state is it?

<details><summary>Answers</summary>

1. (−0.6)² = 0.36, or 36%.
2. No. 0.25 + 0.25 = 0.5, and it must equal 1.
3. (0.707, −0.707), which is |−⟩.

</details>

**Next:** [8. Project 2: Mini simulator](../08-project-mini-simulator/)
