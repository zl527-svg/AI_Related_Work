"""The four live weeks. Everyone faces exactly the same customers.

One student:      python live.py 1.0 1.0 1.0 1.0
A whole class:    python live.py 1.0 1.0 1.0 1.0 --class submissions
                  (a folder of my_inputs.py files; writes ranking.csv)

The four numbers are how busy each week really was. Your teacher has them.
"""
import argparse
import ast
import csv
import functools
import pathlib
import random

from cafe import run_week, train

train = functools.lru_cache(maxsize=None)(train)


def read_inputs(path):
    """Read the numbers from a my_inputs.py file without running it."""
    found = {}
    for node in ast.parse(pathlib.Path(path).read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign):
            found[node.targets[0].id] = ast.literal_eval(node.value)
    busy = [float(b) for b in found["BUSY"]]
    costs = float(found["WASTE_COST"]), float(found["SOLDOUT_COST"])
    if len(busy) != 4 or not all(0 <= b <= 2.5 for b in busy):
        raise ValueError("BUSY needs four numbers from 0 to 2.5")
    if not all(0 <= c <= 100 for c in costs):
        raise ValueError("the two costs must be from 0 to 100")
    return found["STUDENT_ID"], busy, *costs


def play(given, real, waste_cost=0.0, soldout_cost=0.0, seed=1):
    """The agent plans with `given`; the customers follow `real`."""
    rng, old, weeks = random.Random(seed), 0, []
    for g, r in zip(given, real):
        *result, old = run_week(train(g, waste_cost, soldout_cost), r, rng, old)
        weeks.append(result)
    return weeks


def main():
    p = argparse.ArgumentParser()
    p.add_argument("real", nargs=4, type=float)
    p.add_argument("--class", dest="folder")
    p.add_argument("--seed", type=int, default=1)
    args = p.parse_args()

    if args.folder:
        rows = []
        for path in sorted(pathlib.Path(args.folder).rglob("*.py")):
            try:
                sid, busy, waste, soldout = read_inputs(path)
            except Exception as e:
                print(f"{path}: could not read ({e})")
                continue
            total = [sum(x) for x in zip(*play(busy, args.real, waste, soldout, args.seed))]
            rows.append([sid, round(total[0]), total[1], total[2]])
        rows.sort(key=lambda r: -r[1])
        with open("ranking.csv", "w", newline="") as f:
            csv.writer(f).writerows([["student_id", "profit", "thrown_away", "turned_away"], *rows])
        print(f"{len(rows)} students written to ranking.csv")
        return

    _, busy, waste, soldout = read_inputs("my_inputs.py")
    print("week  you said  really   profit  thrown away  turned away")
    mine = play(busy, args.real, waste, soldout, args.seed)
    for i, (given, real, (profit, thrown, turned)) in enumerate(zip(busy, args.real, mine), 1):
        print(f"{i:4d}  {given:8.2f}  {real:6.2f}  ${profit:6.0f}  {thrown:11d}  {turned:11d}")
    print(f"\nYour profit:                                  ${sum(w[0] for w in mine):.0f}")
    for label, given in (("Same agent, told every week is normal:", [1.0] * 4),
                         ("Same agent, told exactly how busy it was:", args.real)):
        print(f"{label:45s} ${sum(w[0] for w in play(given, args.real, seed=args.seed)):.0f}")


if __name__ == "__main__":
    main()
