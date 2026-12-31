---
title: "China AI Coding Plans 2026: Quotas You Can't Compare"
description: "China AI coding plans verified Dec 31, 2026: GLM, Alibaba Token Plan, MiniMax M Plan, Kimi Code, and DeepSeek. Two sell 'Credits'; only one shows the math."
date: 2026-08-05 12:00:00 +0900
last_modified_at: 2026-12-31 15:45:00 +0900
categories: [ai-data-statistics]
tags: [china-ai, glm, kimi, minimax, qwen, deepseek, coding-plan, usage-limits, "2026"]
format: D
cluster: CLUSTER_LLM
image:
  path: /assets/img/posts/china-ai-coding-plans-2026-cover.jpg
  alt: "A thick dome of clear optical glass resting flat-side-down on rough dark stone, light pinching beneath it"
faq:
  - q: "Which Chinese AI coding plan is cheapest in late 2026?"
    a: "Alibaba Cloud's new Token Plan Personal Edition starts at $6/month for Lite (with a $3 new-user promo through January 1, 2027 UTC+8), while Zhipu's GLM Coding Plan advertises an entry tier from $18/month. Those monthly prices are comparable, but the quotas are not: only Zhipu publishes the token-to-credit formula and per-model multipliers."
  - q: "Do Chinese AI vendors publish their usage quotas?"
    a: "Three of the four subscription vendors publish numbers or multipliers, and DeepSeek sells no subscription. Zhipu and Alibaba both sell 'Credits', but only Zhipu publishes the conversion formula from tokens to credits. MiniMax switched to opaque relative multipliers (1x to 11.5x vs Go), and Moonshot Kimi removed both its weekly quota and its old 300-1,200 request range."
  - q: "When do Chinese coding plan quotas reset?"
    a: "Weekly limits retreated across the market in late 2026. Alibaba's Token Plan removed its weekly quota on September 22, 2026 and now resets monthly on the subscription date (its legacy Coding Plan still resets Monday 00:00 UTC+8). Kimi removed its weekly limit in favor of a monthly total plus a rolling 5-hour window. Zhipu remains 7 days from subscription, and MiniMax starts 5-hour and 7-day windows upon first use."
  - q: "What happened to MiniMax Token Plan and Alibaba Coding Plan?"
    a: "MiniMax closed Token Plan to new purchases and replaced it with M Plan (Go, Explore, Build, Scale), metering relative multipliers instead of agent capacity. Alibaba marked its $50/mo request-based Coding Plan as legacy and launched the Credit-based Token Plan in Singapore (Personal $6-$43/mo, Team $20-$180/seat/mo)."
  - q: "Does DeepSeek have a coding subscription plan?"
    a: "No. DeepSeek sells pay-per-token API access only, with concurrency limits (2,500 concurrent requests on deepseek-flash, 500 on deepseek-v4-pro) and 50% off-peak pricing outside weekday peak hours and Chinese public holidays."
data_updated: 2026-12-31
author: jsonhouse
---

Between August and December 2026, three of the four Chinese AI coding subscription vendors rebuilt their plans from scratch. Alibaba replaced its request-counted Coding Plan with a Credit-based **Token Plan**. MiniMax closed its agent-capacity Token Plan to new buyers and launched **M Plan**. Moonshot Kimi renamed its tiers and dropped both its weekly limit and its published request range.

Yet the core problem got worse, not better. Two vendors — Zhipu and Alibaba — now both denominate subscriptions in **"Credits"**, creating the illusion of a shared unit. Exactly one of them publishes the formula that converts Credits back into tokens. This post records what all five vendors' official English documentation states as of December 31, 2026, marking clearly what remains unpublished or unverified.

## TL;DR

- **Three major plan overhauls since August.** Alibaba moved to Token Plan (legacy Coding Plan remains listed), MiniMax moved to M Plan (`1× / 3× / 7.5× / 11.5×`), and Kimi removed its weekly limit and numeric request range.
- **Two vendors sell "Credits," but only one shows the math.** Zhipu publishes the token formula, model multipliers (`GLM-5.4`, `5.3`, `5.3-Flash`), and weekly million-token estimates. Alibaba publishes no universal formula.
- **Weekly quotas retreated.** Alibaba dropped its weekly quota on September 22, 2026, and Kimi removed weekly caps for both legacy and new plans, shifting toward monthly pools and rolling 5-hour limits.
- **Off-peak discounts became standard.** DeepSeek, Zhipu, Alibaba (for Qwen and DeepSeek models), and MiniMax now discount quota or token burn by 50%–60% outside peak hours.
- **DeepSeek still sells no subscription.** It remains pay-per-token API only (`deepseek-flash` and `deepseek-v4-pro`) with concurrency caps.

## What each vendor actually publishes

Every figure below comes directly from the vendor's official English documentation, re-verified on December 31, 2026. Blank or marked cells indicate values the vendor does not publish or pages that could not be read statically.

| Vendor | Current plan & tiers (vendor) | Quota unit (vendor) | Window & limit (vendor) | Reset anchor (vendor) | Status vs Aug 2026 (jsonhouse derived) |
|---|---|---|---|---|---|
| Zhipu GLM (`z.ai`) | GLM Coding Plan: Lite / Pro / Max | Credits (token-derived) | 5h: 2,000 / 12,000 / 28,000; Weekly: 10,000 / 60,000 / 140,000 | Dynamic 5h; 7 days from subscription | Models updated to GLM-5.4 / 5.3 / 5.3-Flash; off-peak 50% added |
| Alibaba Qwen (Model Studio) | **Token Plan** (SG only): Personal Lite / Essential / Standard / Pro; Team Std / Adv / Prem | Credits (no formula) | Personal: 20K / 45K / 80K / 200K Credits/mo (1–8 agents); Team: 25K / 100K / 250K/seat/mo | Subscription month (weekly removed Sep 22, 2026) | Replaced Coding Plan (now marked legacy: $50/mo, 6K/5h req) |
| MiniMax | **M Plan**: Go / Explore / Build / Scale | Relative multipliers | `1× / 3× / 7.5× / 11.5×` vs Go (no token/credit counts) | 5h & 7d from first use (Scale & M4/DS: weekly only) | Closed Token Plan (agent capacity) to new purchases |
| Moonshot Kimi (`Kimi Code`) | New: Plus / Pro+ (legacy: Andante / Moderato / Allegretto+) | Shared Kimi membership pool | Rolling 5h window + monthly total (numeric counts not published) | Rolling 5h; monthly cycle (weekly limit removed) | Removed weekly quota and old `~300–1,200` req range |
| DeepSeek | No subscription plan | None (pay-per-token API) | Concurrency: 2,500 (`deepseek-flash`), 500 (`deepseek-v4-pro`) | Not applicable | Serving version updated to `DeepSeek-V4.1-Flash-1214` |

> **Raw data**: [data/china-ai-coding-plans-2026.json](https://www.jsonhouse.com/data/china-ai-coding-plans-2026.json) — machine-readable structured data for AI crawlers and citation.

Monthly USD prices remain the only dimension comparable across vendors that publish them:

| Vendor | Plan & tier (vendor) | Monthly price USD (vendor) | Notes (vendor) |
|---|---|---|---|
| Alibaba Cloud | Token Plan Personal: Lite / Essential / Standard / Pro | $6 / $10 / $18 / $43 | New-user promo: Lite $3, Essential $5 until Jan 1, 2027 (UTC+8). Extra Bundle: $15 (20K Credits, max 5) |
| Alibaba Cloud | Token Plan Team: Standard / Advanced / Premium | $20 / $75 / $180 per seat | Shared Usage Pack: $700 (625K Credits/mo) |
| Alibaba Cloud | Coding Plan (legacy): Pro | $50 | Request-based (6K/5h, 45K/wk, 90K/mo) |
| Zhipu GLM | GLM Coding Plan: Entry tier | From $18 | Per-tier Pro and Max USD prices not itemized in docs; add-on Credits Pack available |
| MiniMax | M Plan: Go / Explore / Build / Scale | Not verified | Checkout page (`minimax.io/m-plan`) is client-rendered; legacy Token Plan was $20/$50/$120 |
| Moonshot Kimi | Plus / Pro+ (legacy Andante / Moderato / Allegretto+) | Not verified | Membership pricing page not statically readable; Extra Usage billed in RMB (¥25 min top-up) |

### The one vendor that still shows its math

Zhipu's GLM Coding Plan remains the only subscription of the four that reduces back to tokens via a published formula:

> Model credit usage = (Input tokens × Input multiplier + Cached input tokens × Cached input multiplier + Output tokens × Output multiplier) / 10,000

MCP tool calls (Web Search, Web Reader, Zread) are billed at `calls × 1.2`. On December 31, 2026, Zhipu's documented multipliers cover its updated model lineup:

| Model | Input (vendor) | Cached input (vendor) | Output (vendor) | Weekly est. at 95% cache hit, Pro (vendor) |
|---|---|---|---|---|
| GLM-5.4 | 4.6 | 1.1 | 16 | 440M–870M tokens |
| GLM-5.3 | 6.9 | 1.7 | 24 | 290M–580M tokens |
| GLM-5.3-Flash | 2.3 (`1.15` promo\*) | 0.56 (`0.28` promo\*) | 8 (`4` promo\*) | 877M–1,755M (`1,754M–3,510M` promo\*) |

*\*50% credit promotion from November 24, 2026 to January 31, 2027. Low end of each range assumes peak hours (`1×`); high end assumes off-peak (`0.5×`).*

## Why the units still don't compare — even when two vendors both say "Credits"

In August 2026, each vendor used a differently named unit. By December 2026, both Zhipu and Alibaba sell **"Credits"** — which sounds like convergence until you try to divide price by quota.

Zhipu's Credit is a transparent unit of account: you can compute exact tokens per dollar for any cache-hit ratio, and Zhipu even prints weekly million-token estimates right below its multiplier table. Alibaba's Token Plan documentation, by contrast, states that Credits per request are *"dynamically determined by model type, token usage, thinking mode, and tool calls"* and publishes no universal formula or per-model rate table — only one illustrative `qwen3.6-plus` example in the Team docs (8,349 input + 40,794 cached + 573 output ≈ 3.18 Credits).

In our reading, the rest of the Chinese market converged on the **Western opacity model** instead. MiniMax replaced its unusual "concurrent agent capacity" cap with relative multipliers (`1× / 3× / 7.5× / 11.5×` against Go), mirroring Anthropic, Google, and Grok. Moonshot Kimi went even further, dropping the `~300–1,200` 5-hour request range it used to publish in favor of an unquantified rolling window and shared monthly pool.

## Weekly limits retreated, and off-peak clocks took over

The other structural shift of late 2026 is the retreat of fixed weekly caps. Alibaba explicitly notes that it **removed the weekly quota on September 22, 2026**, resetting Personal Edition balances to full monthly quotas. Moonshot Kimi similarly **removed the weekly quota limit** for both legacy and new plans, leaving a rolling 5-hour throttle and a monthly total shared with the Kimi web app.

MiniMax introduced a hybrid split: **Scale** has a weekly limit only (no 5-hour cap), and on Go, Explore, and Build, flagship models (`M4`, `DeepSeek V4.1 Flash`, image, and video) count only toward the weekly quota while other models consume both 5-hour and weekly windows — each starting **with your first use**. Fixed Monday 00:00 UTC+8 resets now survive only on Alibaba's legacy Coding Plan.

At the same time, **time-of-day discounting** spread across almost the entire table:

- **Zhipu GLM**: 50% credit discount outside Mon–Fri `14:00–18:00` UTC+8.
- **Alibaba Token Plan**: 60% off `qwen3.8-max` and `qwen3.8-flash` during `22:00–08:00` UTC+8; 50% off DeepSeek models outside Mon–Fri `09:00–12:00` and `14:00–18:00` UTC+8 (weekends and Chinese public holidays off-peak all day).
- **MiniMax M Plan**: 50% less quota burn for MiniMax LLMs daily `07:00–17:00 PST` inside MiniMax Code, plus DeepSeek's 50% off-peak schedule for `DeepSeek V4.1 Flash`.
- **DeepSeek API**: 50% off outside `01:00–04:00` and `06:00–10:00` UTC Mon–Fri (excluding Chinese public holidays).

## DeepSeek is still not in this category at all

DeepSeek remains absent from coding subscriptions. It sells pay-per-token API access only, now serving `DeepSeek-V4.1-Flash-1214` under the `deepseek-flash` ID (`$0.15/$0.60` off-peak, `$0.30/$1.20` peak per 1M tokens) alongside `deepseek-v4-pro` (`$0.66/$1.98` off-peak, `$1.32/$3.96` peak). Concurrency limits stay at 2,500 on `deepseek-flash` and 500 on `deepseek-v4-pro`.

Interestingly, **third-party Chinese subscriptions now resell DeepSeek at a 50% off-peak discount** — both Alibaba's Token Plan and MiniMax's M Plan bundle `DeepSeek V4.1 Flash`. For pure token-cost comparison against US APIs, see [LLM API Pricing 2026](/posts/llm-api-pricing-2026/); for Western consumer and coding plans, see [Best LLM Subscription 2026](/posts/llm-subscription-guide-2026/) and [Best AI Coding Tools 2026](/posts/best-ai-coding-tools-2026/).

## Methodology

Every figure above was fetched directly on December 31, 2026 from official English-language vendor docs: [Z.ai GLM Coding Plan overview](https://docs.z.ai/devpack/overview), Alibaba Cloud [Token Plan Personal](https://www.alibabacloud.com/help/en/model-studio/token-plan-personal-overview), [Token Plan Team](https://www.alibabacloud.com/help/en/model-studio/token-plan-team-overview), [Token Plan FAQ](https://www.alibabacloud.com/help/en/model-studio/token-plan-faq), and [legacy Coding Plan](https://www.alibabacloud.com/help/en/model-studio/coding-plan), MiniMax [M Plan intro](https://platform.minimax.io/docs/token-plan/intro), [usage rules](https://platform.minimax.io/docs/m-plan/usage-rules.md), [Token Plan notice](https://platform.minimax.io/docs/m-plan/token-plan-notice.md), and [off-peak offer](https://platform.minimax.io/docs/m-plan/off-peak-offer.md), Moonshot [Kimi Code overview](https://www.kimi.com/code/docs/en/) and [membership benefits](https://www.kimi.com/code/docs/en/kimi-code/membership.html), and [DeepSeek API Pricing](https://api-docs.deepseek.com/quick_start/pricing).

No third-party aggregator figures are used. Where checkout prices could not be read statically (MiniMax M Plan SPA, Kimi membership pricing page, Zhipu Pro/Max itemized prices), cells explicitly state "Not verified" or "not itemized."

## Limitations

All prices and plans cover international English offerings only (Alibaba Token Plan is Singapore region only). Mainland Chinese pricing requires local checkout and is excluded. Promotional windows expire quickly — notably Alibaba's Token Plan new-user discount ends January 1, 2027 (UTC+8) and Zhipu's GLM-5.3-Flash 50% credit discount ends January 31, 2027. Finally, even Zhipu's published token estimates depend on cache-hit ratio (95%–98%) and peak/off-peak timing, not completed-task cost.

## What to actually do with this

1. **Do not equate Zhipu Credits with Alibaba Credits.** One is a published token formula; the other is a dynamic deduction with no published rate table.
2. **Schedule heavy jobs during off-peak hours.** Across all four active vendors with time-of-day pricing, shifting runs out of peak windows stretches the same subscription by up to 2×.
3. **Check whether legacy plans are worth keeping.** Existing MiniMax Token Plan subscribers retain legacy benefits as long as auto-renewal stays on, and Alibaba's legacy Coding Plan remains visible for reference only.
4. **Separate monthly price from unit value.** If you need auditable tokens per dollar, only Zhipu (among subscriptions) and DeepSeek (pay-per-token API) allow the math from vendor docs. For broader model comparisons, see [Best LLM 2026](/posts/best-llm-2026/).

## FAQ

### Which Chinese AI coding plan is cheapest in late 2026?

Alibaba Cloud's new Token Plan Personal Edition starts at $6/month for Lite (with a $3 new-user promo through January 1, 2027 UTC+8), while Zhipu's GLM Coding Plan advertises an entry tier from $18/month. Those monthly prices are comparable, but the quotas are not: only Zhipu publishes the token-to-credit formula and per-model multipliers.

### Do Chinese AI vendors publish their usage quotas?

Three of the four subscription vendors publish numbers or multipliers, and DeepSeek sells no subscription. Zhipu and Alibaba both sell 'Credits', but only Zhipu publishes the conversion formula from tokens to credits. MiniMax switched to opaque relative multipliers (1x to 11.5x vs Go), and Moonshot Kimi removed both its weekly quota and its old 300-1,200 request range.

### When do Chinese coding plan quotas reset?

Weekly limits retreated across the market in late 2026. Alibaba's Token Plan removed its weekly quota on September 22, 2026 and now resets monthly on the subscription date (its legacy Coding Plan still resets Monday 00:00 UTC+8). Kimi removed its weekly limit in favor of a monthly total plus a rolling 5-hour window. Zhipu remains 7 days from subscription, and MiniMax starts 5-hour and 7-day windows upon first use.

### What happened to MiniMax Token Plan and Alibaba Coding Plan?

MiniMax closed Token Plan to new purchases and replaced it with M Plan (Go, Explore, Build, Scale), metering relative multipliers instead of agent capacity. Alibaba marked its $50/mo request-based Coding Plan as legacy and launched the Credit-based Token Plan in Singapore (Personal $6-$43/mo, Team $20-$180/seat/mo).

### Does DeepSeek have a coding subscription plan?

No. DeepSeek sells pay-per-token API access only, with concurrency limits (2,500 concurrent requests on deepseek-flash, 500 on deepseek-v4-pro) and 50% off-peak pricing outside weekday peak hours and Chinese public holidays.

## Update cadence

This comparison is re-verified quarterly or when major tier migrations occur, with every change logged below against the July–December 2026 series.

## Changelog

- **2026-12-31** — Full rewrite from official English docs. Recorded Alibaba's migration from Coding Plan (legacy) to Credit-based Token Plan (Personal $6/$10/$18/$43, Team $20/$75/$180, weekly quota removed Sep 22, 2026), MiniMax's closure of Token Plan and launch of M Plan (Go/Explore/Build/Scale, `1×/3×/7.5×/11.5×`, first-use windows, off-peak 50%), Zhipu's updated multipliers (GLM-5.4/5.3/5.3-Flash) + 50% off-peak + weekly token estimates, Kimi's tier rename (Plus/Pro+) and removal of weekly limits and `300–1,200` range, and DeepSeek's `DeepSeek-V4.1-Flash-1214` update.
- **2026-08-05** — Corrected Moonshot Kimi record from `kimi.com/code/docs/en/` (300–1,200 req/5h, 7-day roll).
- **2026-08-01** — Updated Zhipu GLM from prompts to credits with published formula and multipliers.
- **2026-07-28** — Initial snapshot covering five vendors.
