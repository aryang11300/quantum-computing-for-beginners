# 9. Two qubits and entanglement

## Reading two-qubit results

A result like `'10'` means one bit per qubit. **Watch out:** Qiskit puts qubit 0 on the **right**.

```
'10'
 │└── qubit 0 gave 0
 └─── qubit 1 gave 1
```

This trips up nearly everyone. It matches ordinary numbers, where the ones digit is on the right.

## The CNOT gate

The **CNOT** gate (`cx` in Qiskit) uses two qubits, a **control** and a **target**. The rule: *if the control is 1, flip the target. Otherwise do nothing.*

| Before (control, target) | After |
|---|---|
| 0, 0 | 0, 0 |
| 0, 1 | 0, 1 |
| 1, 0 | 1, **1** |
| 1, 1 | 1, **0** |

## Making entanglement

Something new happens when the control is in a superposition:

1. Start with both qubits in |0⟩.
2. Apply H to qubit 0. It is now an equal blend of 0 and 1.
3. Apply CNOT with qubit 0 as control and qubit 1 as target.

Follow each part of the blend. In the "0" part the target stays 0, giving 00. In the "1" part the target flips, giving 11. The result is an equal blend of **00 and 11**:

$$\frac{|00\rangle + |11\rangle}{\sqrt2}$$

This is a **Bell state**. Measure it and you get 00 half the time and 11 half the time. You never get 01 or 10. Each qubit alone looks like a fair coin, yet the two always agree.

## What makes it special?

**"Isn't that like a pair of gloves?"** Put one glove in each of two boxes and mail them apart. Open one, see a left glove, and you instantly know the other is a right glove. Nothing strange there, because the gloves were decided from the start.

Entangled qubits are different. If you measure both in *another* way, by applying H to each first, they *still* always agree. Ordinary 00/11 pairs that were fixed in advance would not. You will test this in the notebook.

In 1964 John Bell worked out experiments that can rule out simple "it was decided all along" explanations. The experiments have been done many times, and quantum mechanics passed. Alain Aspect, John Clauser and Anton Zeilinger shared the 2022 Nobel Prize in Physics for this work.

## Myth: entanglement sends messages faster than light

It doesn't. You can't choose whether your qubit gives 0 or 1, so you can't use it to send anything. Each person just sees random results. The match only shows up when they compare notes, by phone or email, at normal speed.

## Try it

Open [`notebook.ipynb`](notebook.ipynb) to build a Bell state and compare it with a fake "gloves" version.

## Check yourself

1. In Qiskit, what does the result `'01'` tell you about qubit 0?
2. You measure one qubit of a Bell state and get 1. What will the other give?
3. Why can't entanglement send messages?

<details><summary>Answers</summary>

1. Qubit 0 gave 1. It is the character on the right.
2. 1.
3. Nobody can control which result they get, so each side sees only random bits.

</details>

**Next:** [10. Interference](../10-interference/)
