# Long Tail Lifespan — Solana Launchpad Survival Study

*How many new Solana DEX pools are still alive a week later? A month later?
Every figure below is computed from CoinGecko Onchain API responses saved in
`data/` — see PLAN.md for methodology and the exact source of each number.*

Data: CoinGecko API (Onchain megafilter, Solana network).

## Headline numbers

- Of 100 pools created ~7 days before the pull, **56.0% are still alive**
  (reserve >= $5,000 and traded in the last 24h).
- Of 100 pools created ~30 days before the pull, **29.0% are still alive**.

### Cohort ~7 days old — pools created 2026-11-30T05:08:42Z to 2026-12-02T04:12:35Z (UTC)

- Sample size: **100 pools** (megafilter pages 1-5, API default order, deduplicated by pool address)
- Alive (reserve >= $5,000 and 24h volume > 0): **56 (56.0%)**
- Dormant (reserve >= $5,000, zero 24h volume): 0
- Dead (reserve < $5,000): 44
- Unknown (API returned no reserve/volume value; counted, never guessed): 0
- Median current reserve: $7,956.01
- Pools whose base token is a pump.fun launch token (mint ends in 'pump'): 49

| DEX | Pools | Alive | Alive % |
|---|---|---|---|
| pumpswap | 45 | 28 | 62.2% |
| pump-fun | 15 | 0 | 0.0% |
| raydium-clmm | 13 | 13 | 100.0% |
| meteora | 12 | 7 | 58.3% |
| raydium | 6 | 4 | 66.7% |
| orca | 3 | 1 | 33.3% |
| meteora-dlmm-pro | 3 | 0 | 0.0% |
| meteora-damm-v2 | 3 | 3 | 100.0% |

### Cohort ~30 days old — pools created 2026-11-07T04:26:22Z to 2026-11-09T04:12:18Z (UTC)

- Sample size: **100 pools** (megafilter pages 1-5, API default order, deduplicated by pool address)
- Alive (reserve >= $5,000 and 24h volume > 0): **29 (29.0%)**
- Dormant (reserve >= $5,000, zero 24h volume): 2
- Dead (reserve < $5,000): 53
- Unknown (API returned no reserve/volume value; counted, never guessed): 16
- Median current reserve: $2,868.52
- Pools whose base token is a pump.fun launch token (mint ends in 'pump'): 43

| DEX | Pools | Alive | Alive % |
|---|---|---|---|
| pumpswap | 28 | 8 | 28.6% |
| manifest | 16 | 0 | 0.0% |
| meteora-damm-v2 | 14 | 2 | 14.3% |
| raydium-clmm | 13 | 11 | 84.6% |
| raydium | 12 | 7 | 58.3% |
| pump-fun | 8 | 0 | 0.0% |
| orca | 4 | 1 | 25.0% |
| meteora | 2 | 0 | 0.0% |
| bags-fm | 2 | 0 | 0.0% |
| meteora-dbc | 1 | 0 | 0.0% |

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
Data: CoinGecko API (Onchain megafilter, Solana network).
