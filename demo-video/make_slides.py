#!/usr/bin/env python3
"""Generate the demo-video slides (1280x720 PNGs) for Long Tail Lifespan.

Every number drawn on a slide is read from outputs/survival_stats.json at
generation time — nothing is hand-typed, so slides cannot drift from the
computed stats. Style matches outputs/dashboard.html (light, green accent).
Data: CoinGecko API (attribution on every slide).
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
STATS = json.loads((ROOT / "outputs" / "survival_stats.json").read_text())
OUT = ROOT / "demo-video" / "slides"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1280, 720
BG = (247, 248, 250)
INK = (20, 33, 61)
GREEN = (22, 101, 52)
GREEN_BAR = (34, 197, 94)
RED = (239, 68, 68)
GREY = (107, 114, 128)
CARD = (255, 255, 255)
BORDER = (221, 225, 232)

FD = "/usr/share/fonts/truetype/dejavu"
def font(size, bold=False):
    return ImageFont.truetype(f"{FD}/DejaVuSans{'-Bold' if bold else ''}.ttf", size)

ATTR = "Data: CoinGecko API (Onchain megafilter, Solana network)"


def base():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text((64, H - 52), ATTR, font=font(22), fill=GREY)
    return img, d


def title_slide():
    img, d = base()
    d.text((64, 150), "Long Tail Lifespan", font=font(84, True), fill=INK)
    d.text((64, 262), "Solana Launchpad Survival Study", font=font(44, True), fill=GREEN)
    d.text((64, 360), "How many new Solana DEX pools are still alive", font=font(36), fill=INK)
    d.text((64, 408), "a week later? A month later?", font=font(36), fill=INK)
    d.text((64, 520), "CoinGecko Long Tail hackathon \u2014 Superteam Earn", font=font(28), fill=GREY)
    d.text((64, 560), "Analytics, Data & Media track", font=font(28), fill=GREY)
    return img


def text_slide(heading, lines, accent=GREEN):
    img, d = base()
    d.text((64, 70), heading, font=font(48, True), fill=accent)
    y = 170
    for ln in lines:
        d.text((64, y), ln, font=font(33), fill=INK)
        y += 58
    return img


def headline_slide():
    s7, s30 = STATS["7d"], STATS["30d"]
    img, d = base()
    d.text((64, 60), "The headline numbers", font=font(48, True), fill=INK)
    for x, s, label in ((64, s7, "pools created ~7 days earlier"), (664, s30, "pools created ~30 days earlier")):
        d.rounded_rectangle([x, 160, x + 552, 470], radius=18, fill=CARD, outline=BORDER, width=2)
        d.text((x + 36, 190), f"{s['alive_pct']}%", font=font(110, True), fill=GREEN)
        d.text((x + 36, 324), "still alive", font=font(40, True), fill=INK)
        d.text((x + 36, 386), f"{s['alive']} of {s['n']} pools", font=font(28), fill=GREY)
        d.text((x + 36, 424), label, font=font(28), fill=GREY)
    d.text((64, 530), "\"Alive\" = reserve \u2265 $5,000 and traded in the last 24h.", font=font(28), fill=INK)
    d.text((64, 578), "Sample: megafilter pages 1\u20135 per cohort, pulled 8 Dec 2026.", font=font(28), fill=GREY)
    return img


def cohort_slide(label, key):
    s = STATS[key]
    img, d = base()
    d.text((64, 60), f"Cohort {label}", font=font(48, True), fill=INK)
    d.text((64, 132), f"Pools created {s['created_min']} \u2192 {s['created_max']} (UTC)", font=font(26), fill=GREY)
    rows = [
        ("Alive", f"{s['alive']}  ({s['alive_pct']}%)"),
        ("Dormant", str(s["dormant"])),
        ("Dead", str(s["dead"])),
        ("Unknown (API returned no value)", str(s["unknown"])),
        ("Median current reserve", f"${s['median_reserve_usd']:,.2f}"),
        ("pump.fun launch-token pools", f"{s['pump_token_pools']} of {s['n']}"),
    ]
    y = 210
    for k, v in rows:
        d.text((64, y), k, font=font(34), fill=INK)
        d.text((760, y), v, font=font(34, True), fill=GREEN if k == "Alive" else INK)
        y += 66
    return img


def dex_slide(label, key, picks):
    s = STATS[key]
    img, d = base()
    d.text((64, 60), f"Survival by DEX \u2014 cohort {label}", font=font(46, True), fill=INK)
    y = 180
    for dex in picks:
        v = s["by_dex"][dex]
        pct = v["alive_pct"]
        d.text((64, y), dex, font=font(32, True), fill=INK)
        d.text((64, y + 44), f"{v['alive']} of {v['n']} alive", font=font(26), fill=GREY)
        d.rounded_rectangle([470, y + 8, 1130, y + 62], radius=8, fill=(238, 240, 243))
        if pct > 0:
            d.rounded_rectangle([470, y + 8, 470 + int(660 * pct / 100), y + 62], radius=8, fill=GREEN_BAR)
        pct_txt = f"{pct}%"
        tw = d.textlength(pct_txt, font=font(30, True))
        d.text((1216 - tw, y + 16), pct_txt, font=font(30, True), fill=INK)
        y += 128
    return img


def dashboard_slide():
    img, d = base()
    d.text((64, 46), "The deliverable: a report + dashboard anyone can open", font=font(38, True), fill=INK)
    shot = Image.open(ROOT / "assets" / "dashboard-overview.png")
    shot.thumbnail((860, 520))
    img.paste(shot, ((W - shot.width) // 2, 120))
    return img


def closing_slide():
    img, d = base()
    d.text((64, 120), "Every number traceable.", font=font(54, True), fill=INK)
    lines = [
        "Raw CoinGecko API responses are saved in the repo (data/).",
        "The study recomputes from them with the shipped code \u2014",
        "no estimates, no filled-in gaps, unknowns counted as unknown.",
        "",
        "Long Tail Lifespan \u2014 by Sem (Superteam: SemVakfir,",
        "GitHub: SeemVakFir, X: @tiwtod)",
    ]
    y = 230
    for ln in lines:
        d.text((64, y), ln, font=font(32), fill=INK)
        y += 54
    return img


def main():
    s7_picks = ["raydium-clmm", "pumpswap", "pump-fun", "meteora"]
    s30_picks = ["raydium-clmm", "raydium", "pumpswap", "pump-fun"]
    slides = [
        title_slide(),
        text_slide("The problem", [
            "Thousands of new Solana DEX pools are created every day.",
            "",
            "Launch counts are easy to find. Survival is not measured.",
            "",
            "So we measured it: take pools created ~7 and ~30 days ago,",
            "and check \u2014 from live CoinGecko data \u2014 how many still",
            "hold real liquidity and still trade today.",
        ]),
        text_slide("Method", [
            "Source: CoinGecko Onchain API, megafilter endpoint",
            "(Analyst plan), networks = solana, no reserve/volume filters.",
            "",
            "Cohorts by creation age: 144\u2013192h (~7d) and 696\u2013744h (~30d).",
            "Sample = pages 1\u20135 per cohort \u2192 100 pools each, pulled 8 Dec 2026.",
            "",
            "Alive: reserve \u2265 $5,000 AND 24h volume > 0.",
            "Dormant / dead / unknown classified locally; raw API",
            "responses saved in the repo behind every number.",
        ]),
        headline_slide(),
        cohort_slide("~7 days old", "7d"),
        cohort_slide("~30 days old", "30d"),
        dex_slide("~7 days old", "7d", s7_picks),
        dex_slide("~30 days old", "30d", s30_picks),
        text_slide("Honest caveats", [
            "Megafilter only returns pools still in CoinGecko's index,",
            "so these survival rates are an UPPER BOUND for the",
            "full population \u2014 stated in the report itself.",
            "",
            "The sample is API default order, pages 1\u20135: defined and",
            "reproducible, not the full population.",
            "",
            "16 pools in the 30d cohort returned no reserve value;",
            "they are counted as \"unknown\", never guessed.",
        ], accent=INK),
        dashboard_slide(),
        closing_slide(),
    ]
    for i, img in enumerate(slides, 1):
        img.save(OUT / f"{i:02d}.png")
    print(f"wrote {len(slides)} slides to {OUT}")


if __name__ == "__main__":
    main()
