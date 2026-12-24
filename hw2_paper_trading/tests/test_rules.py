"""The demo agent does what AGENTS.md says."""
import ast
import random
import re

import market
import rules
from conftest import ROOT


def holding(bars, day, price, shares=100, times=1):
    a = market.new_account()
    a.shares["SPY"], a.cash = shares, a.cash - shares * price
    a.buys["SPY"] = [(day, price)] * times
    return a


def spy(bars, account):
    return rules.explain(bars, len(bars.dates) - 1, account)["SPY"]


def test_average_range(make_bars):
    n = make_bars([100.0] * 25).n["SPY"]
    assert n[18] is None and n[19] == 2.0 and n[24] == 2.0
    jump = make_bars([100.0] * 25 + [110.0]).n["SPY"][-1]     # range 111 - 100 = 11
    assert abs(jump - (2 * 19 + 11) / 20) < 1e-9


def test_buys_only_above_the_20_day_high(make_bars):
    a = market.new_account()
    assert spy(make_bars([100] * 30 + [101]), a)[0] == 0        # equal to the high
    bars = make_bars([100] * 30 + [102])
    shares, reason = spy(bars, a)
    assert shares == int(0.0025 * 100_000 / bars.n["SPY"][-1])
    assert "buy one unit" in reason


def test_sells_below_the_10_day_low(make_bars):
    bars = make_bars([100] * 30 + [98.5])
    assert spy(bars, holding(bars, 25, 100.0))[0] == 0          # low was 99, stop is 96
    bars = make_bars([100] * 30 + [99])
    assert spy(bars, holding(bars, 25, 100.0))[0] == 100


def test_sells_at_the_stop(make_bars):
    closes = [100] * 25 + [94] * 11 + [95]                      # above the 10-day low of 93
    bars = make_bars(closes)
    shares, reason = spy(bars, holding(bars, 25, 100.0))
    assert shares == 0 and "stop" in reason


def test_adds_up_to_four_times(make_bars):
    bars = make_bars([100] * 30 + [101])                        # 0.5 N above 100
    assert spy(bars, holding(bars, 25, 100.0))[0] > 100
    assert spy(bars, holding(bars, 25, 100.0, times=4))[0] == 100
    lower = make_bars([100] * 30 + [100.9])
    assert spy(lower, holding(lower, 25, 100.0))[0] == 100


def test_never_buys_more_than_half(make_bars):
    bars = make_bars([100] * 30 + [101])
    assert spy(bars, holding(bars, 25, 100.0, shares=480))[0] <= 500


def test_the_future_does_not_change_a_decision(make_bars):
    r = random.Random(1)
    past = [100.0]
    for _ in range(299):
        past.append(past[-1] * (1 + r.gauss(0.0005, 0.01)))
    one, two = make_bars(past + [500.0] * 20), make_bars(past + [1.0] * 20)
    a = market.new_account()
    for i in range(300):
        assert rules.explain(one, i, a) == rules.explain(two, i, a)


def test_instructions_match_the_settings():
    """This one does look at your own config.py and AGENTS.md."""
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| `([A-Z_]+)` \| ([^|]+?) \|", text, re.M))
    code = ast.parse((ROOT / "config.py").read_text(encoding="utf-8"))
    settings = {x.targets[0].id: ast.literal_eval(x.value) for x in code.body if isinstance(x, ast.Assign)}
    assert {"STRATEGY", "TICKERS", "RISK", "STOP", "COST"} <= set(table)
    for name, written in table.items():
        real = settings[name]
        if isinstance(real, list):
            real = ", ".join(real)
        same = written == real if isinstance(real, str) else float(written) == real
        assert same, f"{name}: AGENTS.md says {written}, config.py says {real}"
