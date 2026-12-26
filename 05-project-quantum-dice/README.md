# 5. Project 1: Quantum coin and dice

Time to build something. You will make a coin flipper and a fair six-sided die, using only what you know so far.

## Why use a quantum computer for this?

When Python gives you a "random" number, it really follows a fixed recipe. If you know the starting point (the *seed*), you can predict every number. According to quantum physics, a qubit's measurement result isn't decided in advance by any recipe.

**An honest note:** on a simulator, your computer is *imitating* quantum randomness with ordinary random numbers. You only get true quantum randomness on real hardware. After section 6 you can try that.

## Part A: the coin

Write `flip_coin()`. It returns `"heads"` or `"tails"`.

Plan: one qubit, H, measure, one shot. Call 0 heads and 1 tails.

## Part B: the die

Write `roll_die()`. It returns a number from 1 to 6, each equally likely.

Here is the puzzle. Three qubits give 8 patterns, the numbers 0 to 7. A die has only 6 sides. What do you do with the two extra?

**A tempting wrong answer** is to wrap them around using the remainder after dividing by 6:

| Quantum number | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Remainder | 0 | 1 | 2 | 3 | 4 | 5 | **0** | **1** |

Two sides now come up twice as often as the others. The die is loaded!

**The fair answer:** if you get 0 or 7, ignore it and roll again. The numbers 1 to 6 are left, all equally likely. This is called **rejection sampling**, and it is used in real software. On average you need 8/6, or about 1.33 rolls.

## Your job

1. Open [`starter.py`](starter.py) and fill in the two `TODO` parts.
2. Check your work:
   ```bash
   python 05-project-quantum-dice/check.py
   ```
3. When it passes, compare with [`solution.py`](solution.py). Yours may look different and still be right.

## Hints

<details><summary>Hint 1: getting one result</summary>

`counts` is a dictionary such as `{'1': 1}`. With one shot it has one key. `list(counts)[0]` gives you that key as text.

</details>

<details><summary>Hint 2: pattern to number</summary>

`int("101", 2)` turns the binary text `"101"` into the number 5.

</details>

<details><summary>Hint 3: rolling again</summary>

Use `while True:` and `return` only when the number is between 1 and 6.

</details>

## Go further

- Roll 600 times and draw a bar chart. Does it look fair?
- Make a 4-sided die. Why does it never need a second roll?
- Make a 20-sided die. How many qubits do you need, and how often do you have to roll again?

<details><summary>Answers to the last two</summary>

- Two qubits give exactly 4 patterns, so nothing is left over.
- Five qubits, because 2⁵ = 32 is the first power of 2 that is at least 20. You throw away 12 of 32 patterns, or 37.5% of rolls.

</details>

**Next:** [6. IBM Quantum setup](../06-ibm-quantum-setup/)
