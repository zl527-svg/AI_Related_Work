"""Reading and writing the daily decision files."""
import json

import market

FOLDER = market.HERE / "decisions"


def read_all(folder=None):
    """Returns {date: target shares}. The date is the last close that was used."""
    out = {}
    for path in sorted((folder or FOLDER).glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["based_on"] != path.stem:
            raise SystemExit(f"{path.name}: based_on does not match the file name")
        out[data["based_on"]] = data["target_shares"]
    return out


def follow(saved):
    return lambda bars, i, account: saved.get(bars.dates[i])
