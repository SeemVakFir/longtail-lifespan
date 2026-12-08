#!/usr/bin/env python3
"""Compute survival statistics from saved CoinGecko megafilter cohort samples.

Definitions (kept identical in the report, README and dashboard):
  - ALIVE   : reserve_in_usd >= 5000 AND volume_usd.h24 > 0   (current values
              as returned by the megafilter response at pull time)
  - DORMANT : reserve_in_usd >= 5000 AND volume_usd.h24 == 0
  - DEAD    : reserve_in_usd < 5000 (regardless of volume)
  - A pool's DEX is relationships.dex.data.id from the same response.
  - A base token counts as a pump.fun launch token when its mint address
    (relationships.base_token.data.id minus the 'solana_' prefix) ends
    with 'pump'.

Every number in the outputs traces to fields in data/megafilter_cohort*.json.
No values are estimated or filled in.
"""
import glob
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
ALIVE_RESERVE_MIN = 5000.0


def load_cohort(data_dir: Path, label: str) -> list[dict]:
    pools, seen = [], set()
    for f in sorted(glob.glob(str(data_dir / f"megafilter_cohort{label}_p*.json"))):
        payload = json.loads(Path(f).read_text())
        for p in payload["data"]["data"]:
            addr = p["attributes"]["address"]
            if addr in seen:
                continue
            seen.add(addr)
            pools.append(p)
    return pools


def classify(pool: dict) -> str:
    a = pool["attributes"]
    raw_reserve = a.get("reserve_in_usd")
    raw_vol = (a.get("volume_usd") or {}).get("h24")
    if raw_reserve is None or raw_vol is None:
        return "unknown"  # API returned no value; never guessed
    reserve = float(raw_reserve)
    vol24 = float(raw_vol)
    if reserve >= ALIVE_RESERVE_MIN and vol24 > 0:
        return "alive"
    if reserve >= ALIVE_RESERVE_MIN:
        return "dormant"
    return "dead"


def dex_of(pool: dict) -> str:
    return pool["relationships"]["dex"]["data"]["id"]


def is_pump_token(pool: dict) -> bool:
    mint = pool["relationships"]["base_token"]["data"]["id"].removeprefix("solana_")
    return mint.endswith("pump")


def summarize(pools: list[dict]) -> dict:
    classes = Counter(classify(p) for p in pools)
    reserves = sorted(
        float(p["attributes"]["reserve_in_usd"])
        for p in pools
        if p["attributes"].get("reserve_in_usd") is not None
    )
    by_dex: dict[str, dict] = {}
    groups: dict[str, list[dict]] = defaultdict(list)
    for p in pools:
        groups[dex_of(p)].append(p)
    for dex, ps in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        c = Counter(classify(p) for p in ps)
        by_dex[dex] = {
            "n": len(ps),
            "alive": c["alive"],
            "alive_pct": round(100.0 * c["alive"] / len(ps), 1) if ps else 0.0,
        }
    created = [p["attributes"]["pool_created_at"] for p in pools]
    return {
        "n": len(pools),
        "alive": classes["alive"],
        "dormant": classes["dormant"],
        "dead": classes["dead"],
        "unknown": classes["unknown"],
        "alive_pct": round(100.0 * classes["alive"] / len(pools), 1) if pools else 0.0,
        "median_reserve_usd": round(statistics.median(reserves), 2) if reserves else 0.0,
        "pump_token_pools": sum(1 for p in pools if is_pump_token(p)),
        "created_min": min(created) if created else None,
        "created_max": max(created) if created else None,
        "by_dex": by_dex,
    }


def compute_all(data_dir: Path) -> dict:
    return {label: summarize(load_cohort(data_dir, label)) for label in ("7d", "30d")}
