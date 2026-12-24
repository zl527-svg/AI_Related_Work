"""The later strategies."""
import random

import pytest

import config
import market
import strategies


def walk(n, seed=1, drift=0.0005):
    r, out = random.Random(seed), [100.0]
    while len(out) < n:
        out.append(out[-1] * (1 + r.gauss(drift, 0.01)))
    return out


def dated(bars):
    bars.dates = [f"{2000 + i // 240}-{i // 20 % 12 + 1:02d}-{i % 20 + 1:02d}" for i in range(len(bars.dates))]
    return bars


@pytest.mark.parametrize("name", strategies.ALL)
def test_the_future_does_not_change_a_decision(make_bars, name):
    past, a = walk(330), market.new_account()
    one, two = dated(make_bars(past + [500.0] * 20)), dated(make_bars(past + [1.0] * 20))
    for i in range(200, 330):
        assert strategies.ALL[name](one, i, a) == strategies.ALL[name](two, i, a)


@pytest.mark.parametrize("name", strategies.ALL)
def test_every_decision_is_allowed(make_bars, name):
    _, _, trades, notes = market.simulate(dated(make_bars(walk(600))), 210, strategies.agent(name))
    assert trades and not notes


def test_average_rule(make_bars):
    a = market.new_account()
    up, down = make_bars([100] * 210 + [101]), make_bars([100] * 210 + [99])
    assert strategies.average_daily(up, 210, a)["SPY"][0] == int(50_000 / 101)
    assert strategies.average_daily(down, 210, a)["SPY"][0] == 0


@pytest.mark.parametrize("check_day", [0, 7])
def test_monthly_rule_trades_only_on_its_day(make_bars, monkeypatch, check_day):
    monkeypatch.setattr(config, "CHECK_DAY", check_day)
    bars = dated(make_bars(walk(900, seed=3, drift=0)))
    _, _, trades, _ = market.simulate(bars, 210, strategies.agent("average_monthly"))
    assert len(trades) > 3
    assert all((day - 1) % 20 == check_day or day == 211 for day, *_ in trades)


def test_smaller_position_when_prices_swing(make_bars):
    calm = make_bars([100 + i * 0.1 for i in range(230)])
    wild = make_bars([100 + i * 0.1 + (4 if i % 2 else 0) for i in range(230)])
    a = market.new_account()
    full = int(50_000 / calm.close["SPY"][229])
    assert strategies.average_sized(calm, 229, a)["SPY"][0] == full
    swings = strategies._swings(wild, 229, "SPY")
    expected = int(50_000 * config.TARGET_VOL / swings / wild.close["SPY"][229])
    assert strategies.average_sized(wild, 229, a)["SPY"][0] == expected < full / 2


def test_unknown_name(monkeypatch):
    monkeypatch.setattr(config, "STRATEGY", "magic")
    with pytest.raises(SystemExit):
        strategies.explain(None, 0, None)
