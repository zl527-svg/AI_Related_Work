"""A campus cafe and an agent that learns how many pastries to order.
You do not need to edit this file.

Every morning the agent sees the day of the week and yesterday's leftovers,
then orders fresh pastries. Fresh ones sell first. Leftovers sell at half
price for one more day and are then thrown away.
"""
import math
import random

PRICE, OLD_PRICE, COST = 4.0, 2.0, 1.5
CUSTOMERS = [40, 40, 40, 40, 40, 20, 20]    # normal week, Monday to Sunday
ORDERS = list(range(0, 101, 5))             # what the agent can order
MAX_OLD = 30                                # more leftovers count as 30


def customers(rng, day, busy):
    mean = CUSTOMERS[day] * busy
    return max(0, round(rng.gauss(mean, 1.5 * math.sqrt(mean))))


def one_day(old, order, wanted):
    """Returns (cash, thrown_away, turned_away, leftovers)."""
    fresh_sold = min(order, wanted)
    old_sold = min(old, wanted - fresh_sold)
    cash = PRICE * fresh_sold + OLD_PRICE * old_sold - COST * order
    return cash, old - old_sold, wanted - fresh_sold - old_sold, order - fresh_sold


def state_of(day, old):
    return day, min(old, MAX_OLD) // 5


def train(busy, waste_cost, soldout_cost, seed=0, days=400_000, gamma=0.9):
    """Q-learning: try orders, see what happens, keep a running average."""
    rng = random.Random(seed)
    states = [(d, o) for d in range(7) for o in range(MAX_OLD // 5 + 1)]
    q = {s: [0.0] * len(ORDERS) for s in states}
    tries = {s: [0] * len(ORDERS) for s in states}
    day, old = 0, 0
    for t in range(days):
        s = state_of(day, old)
        if rng.random() < max(0.1, 1 - 2 * t / days):      # explore
            a = rng.randrange(len(ORDERS))
        else:                                              # use what it knows
            a = q[s].index(max(q[s]))
        cash, thrown, turned, old = one_day(old, ORDERS[a], customers(rng, day, busy))
        reward = cash - waste_cost * thrown - soldout_cost * turned
        day = (day + 1) % 7
        tries[s][a] += 1
        step = 1 / tries[s][a] ** 0.7
        q[s][a] += step * (reward + gamma * max(q[state_of(day, old)]) - q[s][a])
    return {s: ORDERS[q[s].index(max(q[s]))] for s in states}


def run_week(policy, busy, rng, old=0):
    """Returns (cash, thrown_away, turned_away, leftovers) for seven days."""
    total = [0.0, 0, 0]
    for day in range(7):
        order = policy[state_of(day, old)]
        cash, thrown, turned, old = one_day(old, order, customers(rng, day, busy))
        for i, x in enumerate((cash, thrown, turned)):
            total[i] += x
    return (*total, old)
