# 8. Project 2: Build your own quantum simulator

You have been using Qiskit's simulator. Now you will write one yourself, in about 20 lines, using nothing but NumPy. After this, a simulator will never look like magic again.

## What a simulator does

1. Keep a list of amplitudes.
2. For each gate, multiply by the gate's matrix.
3. To measure, square the amplitudes and pick a result at random using those chances.

That's really all it is.

## Your job

Open [`starter.py`](starter.py) and write four functions:

| Function | What it does | Example |
|---|---|---|
| `zero_state()` | Returns the state \|0⟩ | `[1, 0]` |
| `apply_gate(gate, state)` | Returns the new state after a gate | X on `[1, 0]` gives `[0, 1]` |
| `probabilities(state)` | Turns amplitudes into chances | `[0.6, 0.8]` gives `[0.36, 0.64]` |
| `measure(state, shots, rng)` | Simulates many measurements | `{'0': 503, '1': 497}` |

Then check your work:

```bash
python 08-project-mini-simulator/check.py
```

The checker also compares your simulator with Qiskit's, gate by gate.

## Hints

<details><summary>Hint 1: matrix times vector</summary>

NumPy uses `@` for this: `gate @ state`.

</details>

<details><summary>Hint 2: probabilities</summary>

`np.abs(state) ** 2` works for negative and complex amplitudes.

</details>

<details><summary>Hint 3: random picks</summary>

`rng.choice([0, 1], size=shots, p=probabilities(state))` gives you a list of 0s and 1s. Then count each.

</details>

## Go further: two qubits

For two qubits the state has four amplitudes, and gates become 4 × 4 matrices. To build one from two single-qubit gates, use the **tensor product**, which NumPy calls `np.kron`:

```python
H_on_both = np.kron(H, H)
```

Try applying it to `[1, 0, 0, 0]`. You should get four equal amplitudes of 0.5. [`solution.py`](solution.py) has a two-qubit example at the bottom. It makes an entangled pair, which is the topic of the next section.

## Think about it

Your simulator is exact, with no noise. So why does anyone build real quantum computers? Because each extra qubit doubles the list of amplitudes. At 50 qubits it would need about 18 million gigabytes.

**Next:** [9. Entanglement](../09-entanglement/)
