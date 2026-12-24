"""Play a student who runs decide.py every day in a copy of this folder."""
import csv
import datetime
import json
import random
import shutil
import subprocess
import sys

import pytest

from conftest import FIXED, ROOT


@pytest.fixture
def desk(tmp_path):
    for f in ROOT.glob("*.py"):
        shutil.copy(f, tmp_path)
    with open(tmp_path / "config.py", "a") as f:
        f.writelines(f"\n{name} = {value!r}" for name, value in FIXED.items())
    r, day, rows = random.Random(4), datetime.date(2020, 1, 1), {"SPY": [], "QQQ": []}
    price = {"SPY": 300.0, "QQQ": 200.0}
    while len(rows["SPY"]) < 110:
        day += datetime.timedelta(days=1)
        if day.weekday() >= 5:
            continue
        for t in rows:
            o = price[t] * (1 + r.gauss(0, 0.003))
            c = price[t] = o * (1 + r.gauss(0.002, 0.01))
            rows[t].append([day.isoformat(), o, max(o, c) * 1.003, min(o, c) * 0.997, c])

    def show(days):
        (tmp_path / "prices").mkdir(exist_ok=True)
        for t, x in rows.items():
            with open(tmp_path / "prices" / f"{t}.csv", "w", newline="") as f:
                csv.writer(f).writerows([["Date", "Open", "High", "Low", "Close"], *x[:days]])

    def run(*args):
        return subprocess.run([sys.executable, "-B", *args], cwd=tmp_path,
                              capture_output=True, text=True, encoding="utf-8")
    return tmp_path, show, run


def test_following_the_agent_every_day_gives_the_agent_result(desk):
    folder, show, run = desk
    for days in range(60, 110):
        show(days)
        result = run("decide.py")
        assert result.returncode == 0, result.stderr
    lines = run("settle.py").stdout.splitlines()
    you = next(x for x in lines if x.startswith("You")).split()[1:]
    agent = next(x for x in lines if x.startswith("Agent")).split()[3:]
    assert you == agent and int(you[-1]) > 0


def test_changing_and_not_overwriting(desk):
    folder, show, run = desk
    show(60)
    assert run("decide.py", "--look").returncode == 0
    assert not (folder / "decisions").exists()
    assert run("decide.py", "SPY=9999").returncode != 0         # over the limit, nothing saved
    assert run("decide.py", "spy=7").returncode == 0
    saved = json.loads(next((folder / "decisions").glob("*.json")).read_text())
    assert saved["target_shares"]["SPY"] == 7 and saved["changed_by_me"]
    again = run("decide.py")
    assert again.returncode != 0 and "already exists" in again.stderr
