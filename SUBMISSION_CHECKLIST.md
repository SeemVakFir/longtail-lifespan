# Submission Checklist — Long Tail Lifespan

Prepared 8 Dec 2026. Project is submission-ready; what remains is Sem's
upload + repo creation + form submission (Sem does those with the main agent).
Status key: `DONE` / `TODO-SEM`

## Exact values for the Superteam Earn submission form

| Field | Value |
| --- | --- |
| Project name | Long Tail Lifespan |
| Track | Analytics, Data & Media |
| Listing | Long Tail: Analytics, Data & Media with Coingecko Data |
| Listing URL | https://superteam.fun/earn/listing/long-tail-analytics-data-and-media-with-coingecko-data/ |
| Deadline | 16 Dec 2026, 06:59 WIB |
| Team member | Sem |
| Superteam username | SemVakfir |
| GitHub | SeemVakFir |
| X | @tiwtod |

Do not invent any other value. Repo URL and demo-video URL are filled in
only once they really exist (see steps below) — never before.

Ready-to-paste form texts (from README, verified against the project):

- **Project name and one-line pitch:**
  `Long Tail Lifespan — a survival study of new Solana DEX pools: of 100 pools created ~7 days earlier, 56.0% were still alive; of 100 created ~30 days earlier, only 29.0%. Every figure computed from CoinGecko Onchain API data.`
- **What role does CoinGecko API play in your project?**
  `CoinGecko API is the study's only data source. The Onchain megafilter endpoint (Analyst plan) selects Solana pools by creation-age window (pool_created_hour_min/max) and returns each pool's current reserve_in_usd, volume_usd.h24, pool_created_at and DEX in the same response. Survival classification is computed locally from those fields; the raw API responses are saved in the repo (data/) behind every published number.`
- **How does your project use Solana?**
  `Every pool studied is a Solana network pool (networks=solana): Solana DEXes (PumpSwap, pump.fun, Raydium, Meteora, Orca, …) and Solana token mints. Pool and mint addresses in the data are Solana addresses verifiable on any Solana explorer; the pump.fun launch-token share is identified from Solana mint addresses ending in 'pump'.`
- **Team members' X handles:** `@tiwtod`

## Requirements checklist

| Requirement | Status | Notes |
| --- | --- | --- |
| Public GitHub repo | DONE | https://github.com/SeemVakFir/longtail-lifespan — public, 29 files, created 8 Dec 2026, HEAD 63b5ef4 verified. |
| Demo video ≤ 3 minutes, public link | DONE | https://youtu.be/EHP48jjIopE — uploaded by Sem to YouTube 8 Dec 2026, verified publicly accessible (title and description checked), video built by Arum from the project's real computed output (2:06). |
| Live/demo link | DONE | `outputs/dashboard.html` in the repo (static dashboard, acceptable demo link for a read product); repo link also acceptable. |
| README — Setup section + `.env.example` | DONE | Setup section in README.md; `.env.example` in project root with placeholder only. |
| README — "How CoinGecko API is used" section | DONE | Present in README.md (megafilter endpoint, fields used). |
| README — "How Solana is used" section | DONE | Present in README.md (Solana network pools, DEXes, mint addresses). |
| README — Team section matches form | DONE | Project Long Tail Lifespan; Sem (Superteam SemVakfir, GitHub SeemVakFir, X @tiwtod). |
| Screenshots / GIFs (2–4) | DONE | 3 PNGs in `assets/`, rendered 8 Dec 2026 from the real polished dashboard: `dashboard-overview.png`, `dashboard-cohort-7d.png`, `dashboard-cohort-30d.png`; embedded in README Demo section. |
| CoinGecko attribution on all data displays | DONE | Attribution in README, report.md, dashboard (header/footer), and on every demo-video slide. |
| Real data behind every number | DONE | Cohorts pulled 8 Dec 2026 via the secure connector (megafilter, HTTP 200): 100 pools per cohort from `data/megafilter_cohort{7d,30d}_p{1..5}.json`. Stats recomputed with the shipped code; survival rates carry the explicit upper-bound caveat (megafilter only returns pools still in CoinGecko's index) and the sample definition (pages 1–5, API default order). |
| API key safety | DONE | No `.env` file in the tree (verified 8 Dec 2026). The key lives only in the secure connector helper; it was never printed, logged, or written into any project file. Key leak = disqualification. |
| Unit tests passing | DONE | 5/5 passed 8 Dec 2026 (classification + pump-token detection; synthetic fixtures, clearly labelled). Note: pytest is not installed in this VM, so the suite was run with a direct test-function runner; `python3 -m pytest tests/` works in a judge's environment. |
| Secret hygiene check | DONE | Tree grepped 8 Dec 2026 for API-key / private-key patterns: no secret found — only the placeholder in `.env.example` and the `x-cg-pro-api-key` header name in README setup instructions. |
| Submit the form on Superteam Earn | TODO-SEM | Sem submits from his own account (SemVakfir) — see ordered steps below. Winners announced 22 Dec 2026. |

## Ordered submission steps

1. **TODO-SEM — Upload the demo video.** Sem uploads
   `demo-video/longtail-lifespan-demo.mp4` to YouTube/Loom/X (Public, or
   Unlisted as long as anyone with the link can open it) and sends the link
   to the main agent.
2. **TODO-AGENT — README video link.** Replace the Demo section TODO in
   README.md with the real video link (the only TODO left in the README).
3. **TODO-SEM — Public repo.** Create the public GitHub repo with the whole
   project tree (including `data/`, `outputs/`, `assets/`, `demo-video/`),
   verify the page loads publicly with README, screenshots and dashboard
   visible. Re-run the secret grep before pushing.
4. **TODO-SEM — Submit.** Sem opens the Analytics listing (URL above) while
   logged in as SemVakfir and submits with the exact values and
   ready-to-paste texts in this file. Before clicking: repo Public ✓,
   video link opens ✓, no API key anywhere in the form ✓.
5. **TODO-SEM — Confirm.** Screenshot the "Submission Received!" page and
   save it; winners are announced 22 Dec 2026.
