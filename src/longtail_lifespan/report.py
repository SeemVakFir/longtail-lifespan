#!/usr/bin/env python3
"""Generate outputs/report.md and outputs/dashboard.html from data/ samples.

Run:  python3 -m src.longtail_lifespan.report   (from the project root)
All figures come from survival.compute_all over the raw files in data/.
Data source for every figure: CoinGecko Onchain API, GET /onchain/pools/megafilter.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from longtail_lifespan.survival import compute_all, ROOT

ATTRIBUTION = "Data: CoinGecko API (Onchain megafilter, Solana network)."


def cohort_block(label: str, s: dict) -> str:
    rows = "\n".join(
        f"| {dex} | {v['n']} | {v['alive']} | {v['alive_pct']}% |"
        for dex, v in s["by_dex"].items()
    )
    return f"""### Cohort {label} — pools created {s['created_min']} to {s['created_max']} (UTC)

- Sample size: **{s['n']} pools** (megafilter pages 1-5, API default order, deduplicated by pool address)
- Alive (reserve >= $5,000 and 24h volume > 0): **{s['alive']} ({s['alive_pct']}%)**
- Dormant (reserve >= $5,000, zero 24h volume): {s['dormant']}
- Dead (reserve < $5,000): {s['dead']}
- Unknown (API returned no reserve/volume value; counted, never guessed): {s['unknown']}
- Median current reserve: ${s['median_reserve_usd']:,.2f}
- Pools whose base token is a pump.fun launch token (mint ends in 'pump'): {s['pump_token_pools']}

| DEX | Pools | Alive | Alive % |
|---|---|---|---|
{rows}
"""


def build_report(stats: dict) -> str:
    s7, s30 = stats["7d"], stats["30d"]
    return f"""# Long Tail Lifespan — Solana Launchpad Survival Study

*How many new Solana DEX pools are still alive a week later? A month later?
Every figure below is computed from CoinGecko Onchain API responses saved in
`data/` — see PLAN.md for methodology and the exact source of each number.*

{ATTRIBUTION}

## Headline numbers

- Of {s7['n']} pools created ~7 days before the pull, **{s7['alive_pct']}% are still alive**
  (reserve >= $5,000 and traded in the last 24h).
- Of {s30['n']} pools created ~30 days before the pull, **{s30['alive_pct']}% are still alive**.

{cohort_block("~7 days old", s7)}
{cohort_block("~30 days old", s30)}
## How to read this

"Alive" is deliberately strict: a pool must still hold at least $5,000 of
liquidity AND have traded in the last 24 hours, using the current values in
the same megafilter response that selected the cohort. The sample is the
first 5 megafilter pages (100 pools) per cohort in API default order — a
defined, reproducible sample, not the full population (the API returned at
least 25 pages for the 7-day window).

## Caveats

- Megafilter only returns pools still present in CoinGecko's index; a pool
  whose liquidity was fully pulled may drop out of the index entirely, so
  these survival rates are an upper bound for the full population.
- Reserve and volume are point-in-time values at pull time.

---
{ATTRIBUTION}
"""


SAMPLE_NOTE = ("Sample: megafilter pages 1\u20135 per cohort (100 pools each, API default "
               "order, deduplicated by pool address), pulled 8 Dec 2026.")


def _dex_rows(s: dict) -> str:
    rows = ""
    for dex, v in s["by_dex"].items():
        pct = v["alive_pct"]
        rows += (
            f"<tr><td class='dex'>{dex}</td><td>{v['n']}</td><td>{v['alive']}</td>"
            f"<td class='pct'><div class='bar'><div class='fill' style='width:{pct}%'></div>"
            f"<span>{pct}%</span></div></td></tr>"
        )
    return rows


def _stacked_bar(s: dict) -> str:
    n = s["n"] or 1
    parts = []
    for key, cls in (("alive", "alive"), ("dormant", "dormant"), ("dead", "dead"), ("unknown", "unknown")):
        w = 100.0 * s[key] / n
        if w > 0:
            parts.append(f"<div class='seg {cls}' style='width:{w}%'></div>")
    return "<div class='stack'>" + "".join(parts) + "</div>"


def build_dashboard(stats: dict) -> str:
    cards = ""
    for label, key in (("~7 days old", "7d"), ("~30 days old", "30d")):
        s = stats[key]
        cards += f"""<section class="card">
<h2>Cohort {label}</h2>
<p class="created">Pools created {s['created_min']} \u2192 {s['created_max']} (UTC)</p>
<p class="big">{s['alive_pct']}% <span class="biglabel">still alive</span></p>
{_stacked_bar(s)}
<p class="legend"><span class="dot alive"></span>Alive {s['alive']} &nbsp;
<span class="dot dormant"></span>Dormant {s['dormant']} &nbsp;
<span class="dot dead"></span>Dead {s['dead']} &nbsp;
<span class="dot unknown"></span>Unknown {s['unknown']}</p>
<p>{s['alive']} of {s['n']} pools still hold &ge; $5,000 reserve and traded in the last 24h.
Median current reserve: <strong>${s['median_reserve_usd']:,.2f}</strong>.
Base token is a pump.fun launch token in {s['pump_token_pools']} of {s['n']} pools.</p>
<h3>Survival by DEX</h3>
<table><tr><th>DEX</th><th>Pools</th><th>Alive</th><th>Alive %</th></tr>{_dex_rows(s)}</table>
</section>"""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Long Tail Lifespan \u2014 Solana Launchpad Survival Study</title>
<style>
body{{font-family:system-ui,-apple-system,sans-serif;max-width:900px;margin:0 auto;padding:2rem 1.2rem;color:#14213d;background:#f7f8fa}}
h1{{font-size:2.4rem;margin-bottom:.2rem}}
.sub{{font-size:1.15rem;color:#444;margin-top:0}}
.sample{{background:#eef2ff;border:1px solid #c7d2fe;border-radius:8px;padding:.6rem .9rem;font-size:.95rem}}
.card{{background:#fff;border:1px solid #dde1e8;border-radius:12px;padding:1.2rem 1.4rem;margin:1.4rem 0;box-shadow:0 1px 3px rgba(0,0,0,.05)}}
.card h2{{margin-top:0;font-size:1.5rem}}
.created{{color:#666;font-size:.9rem;margin-top:-.4rem}}
.big{{font-size:3.4rem;font-weight:800;color:#166534;margin:.4rem 0}}
.biglabel{{font-size:1.4rem;font-weight:600;color:#14213d}}
.stack{{display:flex;height:26px;border-radius:6px;overflow:hidden;background:#e5e7eb;margin:.6rem 0}}
.seg.alive{{background:#22c55e}}.seg.dormant{{background:#facc15}}.seg.dead{{background:#ef4444}}.seg.unknown{{background:#9ca3af}}
.legend{{font-size:.95rem;color:#333}}
.dot{{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:4px}}
.dot.alive{{background:#22c55e}}.dot.dormant{{background:#facc15}}.dot.dead{{background:#ef4444}}.dot.unknown{{background:#9ca3af}}
table{{border-collapse:collapse;width:100%}}
td,th{{border-bottom:1px solid #e5e7eb;padding:.4rem .6rem;text-align:left}}
td.dex{{font-weight:600}}
td.pct{{width:45%}}
.bar{{position:relative;background:#eef0f3;border-radius:5px;height:22px;min-width:170px}}
.bar .fill{{background:#22c55e;height:100%;border-radius:5px}}
.bar span{{position:absolute;left:8px;top:2px;font-weight:700;font-size:.9rem;color:#14213d}}
.caveats{{background:#fff7ed;border:1px solid #fed7aa;border-radius:8px;padding:.8rem 1rem;font-size:.95rem}}
footer{{color:#555;font-size:.95rem;margin-top:1.6rem}}
</style></head><body>
<h1>Long Tail Lifespan</h1>
<p class="sub">Solana Launchpad Survival Study \u2014 how many new DEX pools are still alive a week later? A month later?</p>
<p class="sample">{SAMPLE_NOTE} "Alive" = reserve &ge; $5,000 <em>and</em> traded in the last 24h, from the same CoinGecko megafilter response that selected each cohort.</p>
{cards}
<div class="caveats"><strong>How to read this:</strong> megafilter only returns pools still present in CoinGecko's index, so these survival rates are an <strong>upper bound</strong> for the full population. Pools whose API response lacks reserve/volume are counted as "unknown", never guessed. Reserve and volume are point-in-time values at pull time.</div>
<footer><p>{ATTRIBUTION}</p><p>Project: Long Tail Lifespan \u2014 CoinGecko Long Tail hackathon (Superteam Earn), Analytics, Data &amp; Media track.</p></footer>
</body></html>
"""


def main() -> None:
    stats = compute_all(ROOT / "data")
    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    (out / "survival_stats.json").write_text(json.dumps(stats, indent=2))
    (out / "report.md").write_text(build_report(stats))
    (out / "dashboard.html").write_text(build_dashboard(stats))
    print(json.dumps(stats, indent=2))
    print(f"\nwrote {out}/report.md, {out}/dashboard.html, {out}/survival_stats.json")


if __name__ == "__main__":
    main()
