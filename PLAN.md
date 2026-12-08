# PLAN — Long Tail Lifespan (Solana Launchpad Survival Study)

Hackathon: CoinGecko **Long Tail** on Superteam Earn — track: **Analytics, Data & Media**.
This is a *different project* from LongTail Scout (AI Agents track): Scout is an
agent that screens new pools for a user; this is a research study people read.
No code, scoring, or product is shared between them.

- Submission deadline: **16 Dec 2026, 06:59 WIB** (15 Dec 23:59 UTC)
- Winners announced: **22 Dec 2026**
- Prizes (this track): USDC $3,000 / $2,000 / $1,250 for 1st–3rd

## Concept

Thousands of Solana DEX pools are created every day. Almost nobody measures
what happens next. This study samples pools created ~7 days ago and ~30 days
ago and measures, from CoinGecko Onchain data, how many still hold real
liquidity and still trade today — overall and broken down by DEX/launchpad —
and publishes the result as a Markdown research report plus a static HTML
dashboard that anyone can open and share.

## Cohort definitions (verified feasible 8 Dec 2026)

Source endpoint: `GET /onchain/pools/megafilter` (CoinGecko Onchain API,
Analyst plan), `networks=solana`, no reserve/volume filters (filtering on
current reserve would bias the survival measurement).

| Cohort | pool_created_hour_min | pool_created_hour_max | Meaning |
|---|---|---|---|
| 7d  | 144 | 192 | pools created 6–8 days before pull |
| 30d | 696 | 744 | pools created 29–31 days before pull |

Sample = pages 1–5 of each response (20 pools/page, API default order),
deduplicated by pool address → **100 pools per cohort**. The population is
much larger (the 7d window returned at least 25 pages), so the report always
labels results as this defined sample, never as the full population.

Verified 8 Dec 2026: both windows returned HTTP 200; creation timestamps in
the 7d sample ran 2026-11-30T05:08Z → 2026-12-02T04:12Z and in the 30d sample
2026-11-07T04:26Z → 2026-11-09T04:12Z; every pool carried `reserve_in_usd`,
`volume_usd.h24`, `pool_created_at`, and a `relationships.dex.data.id`.

## Survival metrics

From the *same* megafilter response that selected the cohort (current values
at pull time):

- **Alive**: `reserve_in_usd >= 5000` AND `volume_usd.h24 > 0`
- **Dormant**: `reserve_in_usd >= 5000` AND `volume_usd.h24 == 0`
- **Dead**: `reserve_in_usd < 5000`
- **Unknown**: API returned null reserve or volume (counted, never guessed;
  observed in practice for `manifest` DEX pools in the 30d cohort)
- Breakdowns: by DEX (`relationships.dex.data.id`); pump.fun launch-token
  share (base-token mint ends in `pump`); median current reserve per cohort.

### Data source per number

| Number | Source field (CoinGecko Onchain megafilter response) |
|---|---|
| Pool age / cohort membership | `attributes.pool_created_at` (window enforced server-side by `pool_created_hour_min/max`) |
| Current liquidity | `attributes.reserve_in_usd` |
| Current activity | `attributes.volume_usd.h24` |
| DEX / launchpad | `relationships.dex.data.id` |
| pump.fun launch token | `relationships.base_token.data.id` suffix `pump` |
| Solana usage | All pools are Solana network pools (`networks=solana`); pool and token addresses are Solana addresses, verifiable on any Solana explorer |

### Known caveats (stated in the report itself)

- Megafilter only returns pools still in CoinGecko's index, so measured
  survival is an **upper bound** for the full population.
- Sample is API default order, pages 1–5 — defined and reproducible, not random.
- Reserve/volume are point-in-time at pull.

## Outputs

- `outputs/report.md` — the research report (headline survival rates, DEX table, caveats)
- `outputs/dashboard.html` — static shareable dashboard (same numbers, no build step)
- `outputs/survival_stats.json` — machine-readable stats
- `data/megafilter_cohort{7d,30d}_p{1..5}.json` — raw API responses behind every number

## Build steps

1. [done] Feasibility pulls + generic GET in connector helper
2. [done] `scripts/pull_cohorts.py` (pull via connector helper), `src/longtail_lifespan/survival.py` (compute), `src/longtail_lifespan/report.py` (report + dashboard)
3. [done] First-cut numbers from real samples (8 Dec 2026)
4. [ ] Final pull close to the deadline for fresh cohorts; regenerate outputs
5. [done] Polish dashboard (chart of alive % by DEX), 3 screenshots into `assets/`
6. [done] Demo video ≤ 3 min: `demo-video/longtail-lifespan-demo.mp4` (2:06, slides generated from `outputs/survival_stats.json` by `demo-video/make_slides.py`) — file ready, Sem uploads
7. [ ] Public GitHub repo + Superteam submission (Sem submits from his account)

## Submission requirements (Analytics track, Superteam Earn)

- Public GitHub repo
- Demo video ≤ 3 min, public link (YouTube/Loom/X)
- Live/demo link (dashboard in repo is acceptable for a read product)
- README with: setup steps, `.env.example`, "How CoinGecko API is used",
  "How Solana is used", 2–4 screenshots/GIFs
- CoinGecko attribution wherever data is displayed
- Never commit the API key; no fabricated results

## First-cut results (real data, pulled 8 Dec 2026)

- 7d cohort (n=100): **56.0% alive**, 0 dormant, 44 dead, 0 unknown; median reserve $7,956.01; 49 pools on pump.fun launch tokens. pump-fun (bonding curve) pools: 0/15 alive; raydium-clmm: 13/13 alive.
- 30d cohort (n=100): **29.0% alive**, 2 dormant, 53 dead, 16 unknown (all `manifest` DEX, null reserve); median reserve $2,868.52; 43 pump-token pools.
