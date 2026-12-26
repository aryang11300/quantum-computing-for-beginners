# 6. Running on a real quantum computer

IBM lets anyone run circuits on real quantum computers over the internet. This section is **optional**. Everything else in the course works without it, and the notebook here runs on a simulator until you switch it over.

## What you get for free

IBM's [Open Plan](https://www.ibm.com/quantum/products) gives you up to 10 minutes of quantum computer time a month. That sounds tiny, but a small circuit uses only seconds.

## Before you sign up

- **Under 18?** Ask a parent or guardian to read IBM's terms and set the account up with you.
- **Credit card.** IBM currently asks for a card to verify a new account, even for the free plan. IBM's 2026 summer school [FAQ](https://github.com/qiskit-community/qgss-2026/blob/main/FAQ.md) describes a 30-day trial that doesn't need one.
- **Choose the Open Plan.** The Pay-As-You-Go plan charges by the minute, and it isn't cheap.

## Set up your account

IBM changes its website now and then, so buttons may have moved. If a step doesn't match, follow IBM's [setup guide](https://quantum.cloud.ibm.com/docs/en/guides/cloud-setup).

1. Go to [quantum.cloud.ibm.com](https://quantum.cloud.ibm.com) and create an account.
2. On the **[Instances](https://quantum.cloud.ibm.com/instances)** page, create an instance and pick the **Open Plan**. An instance is your own slot on IBM's service.
3. Create an **API key** and copy it somewhere safe, such as a password manager.

## Keep your key secret

An API key is a password. Anyone who has it can use your account.

- **Never** type it into a notebook or a file in this repo.
- **Never** show it in a video or screenshot.
- If it leaks, delete it on IBM's site straight away and make a new one.

Run this script instead. It asks for the key without showing it on screen, and saves it in your home folder, outside the repo:

```bash
python 06-ibm-quantum-setup/save_key.py
```

Only do this on your own computer, not a shared one.

## Your first real run

Open [`notebook.ipynb`](notebook.ipynb). Run it once as it is, on the simulator. Then change this line and run it again:

```python
USE_REAL_COMPUTER = True
```

Three new things happen:

1. **Pick a machine.** We ask for the one with the shortest queue.
2. **Transpile.** Each chip only knows a few gates. Transpiling rewrites your circuit using those gates, like translating a recipe for a kitchen with different equipment.
3. **Wait.** Your job joins a queue. It might take seconds or much longer.

## Why are the results slightly off?

We send a circuit that flips a qubit to 1. The simulator says 1 every time. A real machine will probably give you a few 0s. That isn't your mistake. It is **noise**, and section 12 is all about it.

## Check yourself

1. Why do we transpile?
2. Where should your API key *not* go?

<details><summary>Answers</summary>

1. Each quantum chip supports only certain gates, so the circuit has to be rewritten to use them.
2. In a notebook, a file in the repo, a commit, a screenshot or a video.

</details>

**Next:** [7. Just enough math](../07-just-enough-math/)
