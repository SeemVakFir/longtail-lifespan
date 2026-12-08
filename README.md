# Long Tail Lifespan — Solana Launchpad Survival Study

**How many new Solana DEX pools are still alive a week later? A month later?**

Long Tail Lifespan is a data study built for the CoinGecko **Long Tail**
hackathon (Superteam Earn), **Analytics, Data & Media** track. It samples
Solana pools created ~7 days ago and ~30 days ago, measures how many still
hold real liquidity and still trade today — overall and by DEX/launchpad —
and publishes the result as a research report and a static dashboard.
Every figure is computed from CoinGecko Onchain API responses saved in this
repo (`data/`); nothing is estimated or fabricated.

Data: CoinGecko API.

## Findings (final first cut, pulled 8 Dec 2026)

Sample for every figure below: **pages 1–5 of CoinGecko megafilter results
per cohort (100 pools each, API default order, deduplicated by pool
address), pulled 8 Dec 2026.** "Alive" = reserve ≥ $5,000 and traded in the
last 24h.

- Pools created ~7 days earlier (n=100): **56.0% still alive**
  (56 alive, 0 dormant, 44 dead, 0 unknown; median reserve $7,956.01;
  49 pools on pump.fun launch tokens)
- Pools created ~30 days earlier (n=100): **29.0% still alive**
  (29 alive, 2 dormant, 53 dead, 16 unknown; median reserve $2,868.52;
  43 pools on pump.fun launch tokens)
- By DEX, the pattern is stark: raydium-clmm pools survive best
  (13 of 13 alive at ~7 days; 11 of 13, 84.6%, at ~30 days), while
  pump-fun bonding-curve pools are 0 of 15 alive at ~7 days and
  0 of 8 at ~30 days.
- Caveat: megafilter only returns pools still in CoinGecko's index, so
  these survival rates are an **upper bound** for the full population.
- Full tables by DEX, methodology and caveats: `outputs/report.md`
- Shareable dashboard: `outputs/dashboard.html`
- Machine-readable stats: `outputs/survival_stats.json`

## Demo

- 🎥 Demo video (2:06, ≤ 3 min limit): https://youtu.be/EHP48jjIopE

Screenshots (rendered from `outputs/dashboard.html`, real computed output):

![Dashboard overview — headline survival rates](assets/dashboard-overview.png)

![Cohort ~7 days old — survival by DEX](assets/dashboard-cohort-7d.png)

![Cohort ~30 days old — survival by DEX, caveats and attribution](assets/dashboard-cohort-30d.png)

## Setup

Requirements: Python 3.11+, a CoinGecko API key with Analyst plan or higher
(the Onchain megafilter endpoint is a paid-plan endpoint).

```bash
cp .env.example .env   # then put your own key in COINGECKO_API_KEY
```

This repo's data was pulled through the author's authenticated tooling; to
reproduce with your own key, call the same endpoints with your key in the
`x-cg-pro-api-key` header:

1. Pull the cohorts (windows: 144–192h and 696–744h pool age, pages 1–5):
   `GET https://pro-api.coingecko.com/api/v3/onchain/pools/megafilter?networks=solana&pool_created_hour_min=144&pool_created_hour_max=192&page=1`
   (and likewise for the 30-day window) — save each response under `data/`
   in the `megafilter_cohort<label>_p<page>.json` shape used here.
2. Compute + generate outputs:
   ```bash
   PYTHONPATH=src python3 -m longtail_lifespan.report
   ```
3. Run the tests: `python3 -m pytest tests/`

## How CoinGecko API is used

The CoinGecko Onchain API is the study's only data source. The
**megafilter** endpoint (`/onchain/pools/megafilter`) selects Solana pools by
creation-age window (`pool_created_hour_min/max`) and returns, in the same
response, each pool's current `reserve_in_usd`, `volume_usd.h24`,
`pool_created_at`, DEX relationship, and base/quote token relationships.
Survival classification (alive / dormant / dead / unknown) is computed
locally from those fields — see `src/longtail_lifespan/survival.py`.

## How Solana is used

Every pool in the study is a **Solana** network pool (`networks=solana`):
Solana DEXes (PumpSwap, pump.fun, Raydium, Meteora, Orca, …) and Solana token
mints. Pool addresses and token mint addresses in `data/` are Solana
addresses that can be verified on any Solana explorer, and the DEX breakdown
is a breakdown of Solana on-chain markets. The pump.fun launch-token share
is identified from Solana mint addresses ending in `pump`, the convention of
Solana's pump.fun launchpad.

## Methodology & caveats

- Sample = megafilter pages 1–5 per cohort (100 pools), API default order,
  deduplicated by pool address — a defined, reproducible sample, not the
  full population.
- Megafilter only returns pools still in CoinGecko's index, so survival
  rates are an upper bound for the full population.
- Pools whose API response lacks reserve/volume are counted as "unknown",
  never guessed.
- Full methodology: `PLAN.md`.

## Team

- Project: Long Tail Lifespan
- Team member: Sem
- Superteam: SemVakfir
- GitHub: SeemVakFir
- X: @tiwtod

## Attribution

Data: CoinGecko API — https://www.coingecko.com
