#!/usr/bin/env python3
"""Pull Solana pool cohorts from CoinGecko Onchain megafilter via the registered
custom connector helper (cg.py). The API key never appears here: cg.py attaches
it through the connector's surrogate mechanism.

Cohorts (pool age in hours, relative to pull time):
  - cohort7d : created 144-192 hours ago  (~7 days, window 6-8 days)
  - cohort30d: created 696-744 hours ago  (~30 days, window 29-31 days)

For each cohort we save pages 1..PAGES of the megafilter response verbatim to
data/megafilter_cohort<label>_p<page>.json. The study sample is defined as
exactly those pages (API default order), deduplicated by pool address.
"""
import json
import subprocess
import sys
from pathlib import Path

CG = Path.home() / "workspace/custom-connectors/custom.coingecko/bin/cg.py"
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PAGES = 5

COHORTS = {
    "7d": (144, 192),
    "30d": (696, 744),
}


def pull(label: str, hour_min: int, hour_max: int) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    for page in range(1, PAGES + 1):
        out = DATA / f"megafilter_cohort{label}_p{page}.json"
        cmd = [
            sys.executable, str(CG), "get", "/onchain/pools/megafilter",
            "--param", "networks=solana",
            "--param", f"pool_created_hour_min={hour_min}",
            "--param", f"pool_created_hour_max={hour_max}",
            "--param", f"page={page}",
            "--out", str(out),
        ]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if r.returncode != 0:
            raise SystemExit(f"pull failed cohort={label} page={page}: {r.stdout[-500:]}")
        saved = json.loads(out.read_text())
        n = len(saved["data"]["data"])
        print(f"cohort {label} page {page}: status {saved['status']}, {n} pools -> {out.name}")


if __name__ == "__main__":
    for label, (hmin, hmax) in COHORTS.items():
        pull(label, hmin, hmax)
    print("done")
