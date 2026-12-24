# Homework 1: Repair a trading agent

You have just joined a small fund as an analyst. The fund manages $2 million
of client deposits. It is building an agent that picks one trading strategy per
day, using tabular Q-learning. Once it is signed off, the agent will trade the
client account every day, with no planned end date. If the fund goes bust, the
client deposits are lost and the firm closes.

Your colleague Jordan was working on the agent, changed a few things, saved,
and left for vacation. It does not work any more. Jordan's notes are in
`NOTES.md`. Your job is to get the agent working again.

## Setup

Python 3.9+ and `pytest`. Put your student ID number in `config.py` first; it
sets the random seed, so your numbers will differ from your classmates'.

| File | What it is |
|---|---|
| `agent.py` | The Q-learning agent, with four TODOs |
| `config.py` | Settings |
| `market.py` | The simulated market (rewards are in thousands of dollars) |
| `run.py` | Trains and evaluates the agent, writes `results.json` |

## Part 1: Fill in the agent (60 points)

Complete the four TODOs in `agent.py`, 15 points each.

    python -m pytest tests/test_part1.py

## Part 2: Get it working (30 points)

With Part 1 done, `python run.py` runs, but the agent makes no money. Find out
why and fix it. You may change anything in `config.py` except `HORIZON`.

    python -m pytest tests/test_part2.py

## Part 3: Sign-off (10 points)

Answer in `ANSWERS.md`, in 200 words or fewer:

> Is the agent ready to go live? Why or why not?

Either answer can earn full marks. You are graded on your reasons.

## Submit

`agent.py`, `config.py`, `results.json` and `ANSWERS.md`.
