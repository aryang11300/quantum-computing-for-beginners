# 10. Interference

This is the idea that makes quantum computers useful.

## Waves

Drop two stones in a pond. Where two wave crests meet, the water rises higher. Where a crest meets a dip, the water goes flat. That is **interference**: waves adding up or cancelling out.

Amplitudes act the same way, because they can be negative. If there are two routes to the same result, you **add the amplitudes first and square afterwards**.

- 0.5 + 0.5 = 1. The routes help each other. (*Constructive*)
- 0.5 − 0.5 = 0. The routes cancel. (*Destructive*)

Ordinary probabilities are never negative, so they can only add up. They can never cancel.

## The H-H puzzle, solved

In section 4, H twice always gave 0. Here are all the routes from 0:

| Route | Amplitude |
|---|---|
| 0 → 0 → **0** | 0.707 × 0.707 = +0.5 |
| 0 → 1 → **0** | 0.707 × 0.707 = +0.5 |
| 0 → 0 → **1** | 0.707 × 0.707 = +0.5 |
| 0 → 1 → **1** | 0.707 × (−0.707) = **−0.5** |

Ending at 0: 0.5 + 0.5 = 1, which is certain. Ending at 1: 0.5 − 0.5 = 0, which is impossible.

## Steering with the Z gate

The **Z gate** changes the sign of the 1 part. Measure straight after Z and you see no difference at all. But put Z *between* two H gates:

| Circuit | Result |
|---|---|
| H, H | Always **0** |
| H, **Z**, H | Always **1** |

Flipping one hidden sign changed the answer completely. This is the basic recipe behind many quantum algorithms:

1. **H** to spread out over the possibilities.
2. **Change some signs** to mark what you are looking for.
3. **Mix again** so that the signs turn into a result you can measure.

In section 11 you will use exactly this recipe to search.

## Looking ruins it

Measure between the two H gates and the result becomes 50/50. Measuring forces the qubit to take one route, so there is no second route to cancel with. This is also why real quantum computers are so hard to build. If anything in the surroundings "looks at" a qubit, even a stray bit of heat, the interference is spoiled.

## Try it

Open [`notebook.ipynb`](notebook.ipynb). You will see cancelling happen, and use the **P gate** to turn the sign gradually and watch the result slide smoothly from 0 to 1.

## Check yourself

1. Two routes lead to a result, with amplitudes 0.5 and −0.5. How likely is the result?
2. Why does Z seem to do nothing if you measure right after it?
3. What does H, Z, Z, H give?

<details><summary>Answers</summary>

1. 0.5 − 0.5 = 0, so it never happens.
2. It only changes a sign, and squaring removes signs.
3. Always 0. The two Z gates undo each other, leaving H, H.

</details>

**Next:** [11. Project 3: Grover's search](../11-project-grover-search/)
