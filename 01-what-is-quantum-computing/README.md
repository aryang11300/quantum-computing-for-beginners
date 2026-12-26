# 1. What quantum computing is and isn't

*No code in this section. Just the big picture.*

## The one-sentence version

A quantum computer is a machine that uses the rules of very small things, like atoms and electrons, to solve **certain** problems in a different way from an ordinary computer.

The word "certain" matters. A quantum computer is not a faster laptop. It is a different kind of tool.

## Bits and qubits

Your phone stores everything as **bits**. A bit is like a light switch: off (0) or on (1). Photos, songs and messages are all long lists of 0s and 1s.

A quantum computer uses **qubits**. When you read a qubit you also get 0 or 1. The difference is what happens *before* you read it. A qubit can be in a **superposition**, a blend of 0 and 1 with a certain amount of each.

Think of a musical chord. A chord isn't one note, and it isn't really "two notes taking turns". It is a blend. A superposition is a blend of 0 and 1. The picture isn't perfect, because when you "listen" to a qubit by measuring it, you hear only one of the notes.

## Three ideas that do the work

| Idea | Plain English | Section |
|---|---|---|
| **Superposition** | A qubit can be a blend of 0 and 1 | 4 |
| **Entanglement** | Qubits can be linked so their results are connected | 9 |
| **Interference** | Possibilities can add up or cancel, like waves | 10 |

Interference is the least famous and the most important. A quantum algorithm is a set of steps arranged so that wrong answers cancel out and right answers add up. Noise-cancelling headphones use the same trick: they add a wave that cancels the sound you don't want.

## Four myths

**Myth 1: "A qubit is 0 and 1 at the same time."**
This is a popular shortcut, but it misleads people. A qubit is in *one* state, and that state is a blend. When you measure it you get a single answer.

**Myth 2: "Quantum computers try every answer at once and pick the best."**
If this were true, they would solve everything instantly. You can put qubits in a blend of every possible answer, but measuring gives you just *one* of them, at random. Without interference to boost the right one, you have built an expensive dice roller.

**Myth 3: "Quantum computers will replace normal computers."**
They won't help with email, games or video. They work *alongside* ordinary computers, which prepare the problem and read the results.

**Myth 4: "Quantum computers can already break all encryption."**
In 1994 Peter Shor found a quantum algorithm that could break some widely used encryption. Running it on real-world keys needs far bigger and more reliable machines than we have today. People are already moving to new "post-quantum" encryption to be ready.

## What could they be good for?

- **Simulating nature.** Molecules follow quantum rules, so quantum computers are a natural fit. This could help design medicines, batteries and materials.
- **Some math problems,** such as breaking large numbers into prime factors.
- **Searching.** Grover's algorithm needs fewer steps than checking items one by one. You will build it in section 11.
- **Optimization,** such as planning routes. This is being researched, and it isn't yet clear how much quantum computers will help.

## Where are we today?

Real quantum computers exist and you can use one over the internet. They are also **noisy**, meaning they make mistakes. For everyday problems an ordinary computer is still the better choice. Researchers are working on error correction to fix this.

So why learn it now? Because the ideas are fascinating, the tools are free, and the field is young enough that beginners can still get in early.

## Why not just simulate one?

We will! Everything in this course runs on a simulator on your own computer. But simulators hit a wall. Describing *n* qubits takes 2ⁿ numbers:

| Qubits | Numbers needed | Memory (at 16 bytes each) |
|---|---|---|
| 10 | about 1 thousand | 16 KB |
| 30 | about 1 billion | 17 GB |
| 50 | about 1 quadrillion | 18 million GB |

Each extra qubit **doubles** the work.

## Check yourself

1. You measure a qubit that is in a superposition. What do you see?
2. Why isn't "tries every answer at once" a good description?
3. Name one job a quantum computer would *not* help with.

<details><summary>Answers</summary>

1. Either 0 or 1. You never see the blend itself.
2. Measuring gives you only one answer. The skill is in using interference to make the right one likely.
3. Email, web browsing, watching videos, most everyday tasks.

</details>

**Next:** [2. Setup](../02-setup/)
