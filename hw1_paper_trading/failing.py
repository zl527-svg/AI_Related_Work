"""Can you tell a strategy that has died from one that is just unlucky?

    python failing.py

A made-up strategy has a real edge: gain per unit of risk of 0.5 a year, about
what the best rows in HISTORY.md show. Then the edge disappears. You follow a
simple rule: stop when the last so many months together lost money.
"""
import random
import statistics

EDGE, RUNS = 0.5, 3000


def months(r, n, edge):
    return [r.gauss(edge / 12, 12 ** -0.5) for _ in range(n)]


def first_alarm(x, window):
    """How many months after the first full window the rule says stop, or None."""
    total = sum(x[:window])
    for k in range(window, len(x)):
        total += x[k] - x[k - window]
        if total < 0:
            return k - window + 1
    return None


def main():
    r = random.Random(1)
    print("Stop when the last      stops a healthy strategy    months until it notices")
    print("... months lost money   within 10 years             a dead one (median)")
    for window in (12, 24, 36, 60):
        healthy = [first_alarm(months(r, window + 120, EDGE), window) for _ in range(RUNS)]
        dead = []
        while len(dead) < RUNS:
            before = months(r, window, EDGE)
            if sum(before) >= 0:
                dead.append(first_alarm(before + months(r, 600, 0), window) or 600)
        wrong = sum(x is not None for x in healthy) / RUNS
        print(f"{window:12d}{wrong:24.0%}{statistics.median(dead):27.0f}")


if __name__ == "__main__":
    main()
