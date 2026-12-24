"""Train the agent with your inputs and see what it plans to do.
Writes results.json."""
import json
import random

import my_inputs as me
from cafe import run_week, train

WEEKS = 500


def main():
    rows, trained = [], {}
    print("If your inputs are right, an average week looks like this:\n")
    print("week  busy   profit  thrown away  turned away   orders Mon-Sun")
    for week, busy in enumerate(me.BUSY, 1):
        if busy not in trained:
            trained[busy] = train(busy, me.WASTE_COST, me.SOLDOUT_COST)
        policy = trained[busy]
        rng, old, total = random.Random(me.STUDENT_ID), 0, [0, 0, 0]
        for _ in range(WEEKS):
            *result, old = run_week(policy, busy, rng, old)
            total = [a + b for a, b in zip(total, result)]
        profit, thrown, turned = (x / WEEKS for x in total)
        orders = [policy[day, 0] for day in range(7)]
        print(f"{week:4d}  {busy:4.2f}  ${profit:6.0f}  {thrown:11.0f}  {turned:11.0f}   {orders}")
        rows.append({"week": week, "busy": busy, "profit": round(profit),
                     "thrown_away": round(thrown), "turned_away": round(turned),
                     "orders": orders})
    with open("results.json", "w") as f:
        json.dump({"student_id": me.STUDENT_ID, "waste_cost": me.WASTE_COST,
                   "soldout_cost": me.SOLDOUT_COST, "weeks": rows}, f, indent=2)


if __name__ == "__main__":
    main()
