---
title: "LLM Cache Pricing 2026: The Real Cost of Cached Input"
description: "LLM cache pricing 2026 normalized across six providers: effective input cost at real hit rates, hidden write fees, and which vendors publish nothing at all."
date: 2026-08-01 10:00:00 +0000
last_modified_at: 2026-12-17 03:00:00 +0000
categories: [ai-data-statistics]
tags: [prompt-caching, llm-pricing, api-cost, claude, gpt-5, gemini, deepseek, "2026"]
format: D
cluster: CLUSTER_LLM
category_id: CAT5
image:
  path: /assets/img/posts/llm-cache-pricing-2026-cover.jpg
  alt: "A shallow pool of still water in a carved dark stone basin, one shaft of light bending at the surface"
faq:
  - q: "How much does prompt caching actually save in 2026?"
    a: "The cached-read discount converged on 90% at OpenAI, Google, and most of Anthropic's line, and by 2026-10-14 none of the three still holds it flat. Anthropic runs three multipliers — 97.5% on Claude Fable 5.1, 5.2 and the matching Mythos models, 95% on Claude Opus 5.5 and Sonnet 5.5, 90% on the rest — OpenAI discounts 95% on GPT-6.1-sol, GPT-6.1-terra and the GPT-6.2 models and Google 95% on all four Gemini 4 models, with 90% on their other rows. DeepSeek discounts 98% on deepseek-flash, Mistral a flat 90%, and xAI 75–85%. The discount applies only to the cached portion of your prompt, so the saving you actually see is roughly your cache hit rate times the discount. At a 50% hit rate a 90% discount is a 45% saving on input, not 90%."
  - q: "Do you pay to write to the cache?"
    a: "At Anthropic, yes and always: a 5-minute cache write costs 1.25x base input, a 1-hour write 2x. OpenAI introduced the same 1.25x write charge with the GPT-5.6 family; models before it had none. Google charges no write fee today but bills cache storage per hour; from January 12, 2027 a cache write on any Gemini 4 model costs 1.25x base input. xAI, DeepSeek, and Mistral publish no write price at all."
  - q: "Which LLM API is cheapest for a cache-heavy agent?"
    a: "It depends on your hit rate, and the hinge moved back into normal agent territory on 2026-09-14. Gemini 2.5 Flash-Lite is cheapest from 0% to 87.7% — tied there by GPT-6-luna since 2026-09-28 and Claude Haiku 5.5 since 2026-10-14, all three on identical base and cache-read prices — and above 87.7% DeepSeek flash wins, reaching $0.0104 per 1M effective input tokens at a 95% hit rate against the $0.0145 those three share. That crossover was 84.7% before August 17, 97.6% after it, and 87.7% now — measure your own hit rate rather than inheriting the answer."
  - q: "Can a more expensive model be cheaper for a cache-heavy agent?"
    a: "Yes, and as of 2026-09-28 it happens at a hit rate agents actually reach. Claude Opus 5.5 costs $4.00 per 1M input tokens against Grok 4.6's $2.00, but discounts a cache read 95% against xAI's 75%, so above an 87.0% hit rate the $4.00 model is the cheaper one per effective input token. Every earlier crossover of this kind sat above 95%, which is a hit rate few workloads hold."
  - q: "Is a newer model at the same list price ever cheaper for cached work?"
    a: "Yes. GPT-6.1-sol (from 2026-10-05) and Claude Sonnet 5.5 (from 2026-10-14) both carry their predecessors' $2.00 per 1M input tokens but bill a cache read at $0.10 instead of $0.20. At a 0% hit rate each pair costs the same; at any higher hit rate the newer model is cheaper, reaching $0.1950 per 1M effective input tokens at 95% against $0.2900. A list-price comparison shows no difference at all."
  - q: "Is prompt caching automatic or do I have to enable it?"
    a: "OpenAI, Google, DeepSeek, and xAI cache automatically. Anthropic requires an explicit cache_control field. The distinction now carries a price: because OpenAI's GPT-5.6 family caches automatically and bills writes at 1.25x, a long prompt you never reuse can be billed above the base rate unless you set prompt_cache_options.mode to explicit."
  - q: "Why can't I compare cache prices straight from provider pricing pages?"
    a: "Because no two publish the same fields. Anthropic states multipliers, DeepSeek an absolute cache-hit price, xAI and Mistral a single cached-input column, and Google a per-hour storage rate on top of a cache-read price. Four of the six publish no cache TTL. Normalizing them to one unit is the reason this table exists."
data_updated: 2026-12-14
author: jsonhouse
---

Prompt caching is sold as a 90% discount, and it was true almost everywhere until September: Anthropic, OpenAI, and Google all priced a cache read at exactly one tenth of base input. Anthropic now runs three multipliers instead of one, OpenAI started running two on 2026-10-05, and Google followed on 2026-10-14 — none of the three original 90% vendors is flat any more. The number that decides your invoice is a different thing again. It is the **effective input price** — what you pay per million input tokens once your actual cache hit rate, the write surcharge, and the storage fee are all folded in.

On that measure the answer reversed on 2026-09-14, four weeks after it had reversed the other way, and it has held there since. DeepSeek's August rise had pushed the budget-tier crossover out to 97.6%, past where any real workload sits, and sticker price took over the ranking. Retiring v4-flash for `deepseek-flash` at $0.15 base / $0.003 cache read **brought that crossover back to 87.7%** — inside the band where long-running agents operate. At a 95% hit rate DeepSeek is still the cheapest row on this page.

The flagship end flipped on 2026-09-28, when Claude Opus 5.5 paired a $4.00 base with a 0.05x cache read and undercut Grok 4.6's $2.00 base above **87.0%**. The 2026-10-05 change is quieter and arguably more useful. GPT-6.1-sol arrived at GPT-6-sol's $2.00 list price with the cache read halved to $0.10, also 0.05x. It ties the older model at a 0% hit rate and beats it at every rate above that, so the saving is invisible on a price list and certain on an invoice.

The 2026-10-14 collection repeated that move on a row that already existed. Claude Sonnet 5.5's cache read fell from $0.20 to $0.10, so it now sits on GPT-6.1-sol's curve, and so did the new Gemini 4 Argon. Three vendors sold a $2.00 model with a 95% cache discount until Argon doubled on 2026-12-01. The same collection also filled a gap: Mistral's per-model cache prices were recorded for the first time, and Grok 4.3 × Mistral Medium 3.5 became the lowest crossover on the page at 83.3%.

That crossover is gone as of 2026-11-10, and not because a price moved. [Mistral's pricing page](https://docs.mistral.ai/inference/pricing) moved to a new address whose table no longer lists Medium 3.5, so the row has no observable price. **The lowest crossover is a flagship pair again: Grok 4.6 × Claude Opus 5.5 at 87.0%.** Three rows arrived. Claude Fable 5.2 ($8.00 / $0.20) keeps the 97.5% discount on a lower base. GPT-6.1-terra ($1.00 / $0.05) takes OpenAI's 95% discount down to a $1.00 model. Mistral Large 4 ($0.70 / $0.07) is the Mistral row now.

The crossover set went from eighteen pairs to twenty-one that week: four involving Medium 3.5 left and seven new ones arrived. The budget hinge, Flash-Lite × DeepSeek flash at 87.7%, did not move.

The 2026-11-17 collection moved the lowest crossover down by twenty points without changing a single carried price. Google's new Gemini 4 Hydrogen pairs a $1.50 base with a $0.075 cache read, 95% off, and **crosses Grok 4.3 ($1.25 / $0.20, 84% off) at 66.7%**. That is the lowest crossover on this page since GPT-5.6-luna × DeepSeek at 60.6% left on 2026-09-14. Hydrogen is also cheaper than every $2.00 row at every hit rate, its own vendor's Gemini 4 Argon included. Gemini 4 Carbon arrived on Argon's figures to the cent and, like other same-vendor duplicates, has no row of its own. The crossover set went to twenty-three.

The 2026-11-23 collection added two more 95% rows without moving a carried price. Gemini 4 Neon ($3.00 / $0.15) **crosses Grok 4.6 at 74.1%**, now the second-lowest crossover on the page. GPT-6.2-astra ($8.00 / $0.40) brings OpenAI's 0.05x to the top of its line, where GPT-6-astra stays at 0.1x. GPT-6.2-sol arrived on GPT-6.1-sol's figures and has no row of its own. The crossover set goes from twenty-three pairs to thirty-two.

The 2026-12-14 collection is the first this page has taken since then, so it also carries the dated changes of 2026-12-07. Two rows were repriced, both up and both on dates their vendors had printed. GPT-5.6-sol's promotion ended and it went back to $5.00 / $0.50, which is Claude Opus 5's curve to the cent. Gemini 4 Argon and Carbon doubled to $4.00 / $0.20, which is Claude Opus 5.5's curve to the cent, and kept their 95% discount. **The 0.05x survived the doubling, because Google doubled the base and the cache read together.**

The Gemini 4 row now shows Carbon, since Google routes `gemini-4-argon` to `gemini-4-carbon` from 2026-12-15. Gemini 2.5 Flash left with Google's 2026-12-01 routing, and GPT-6.3-astra arrived on GPT-6.2-astra's figures and has no row of its own. The crossover set stays at thirty-two pairs: three left, three arrived and two moved. Google also published the first change to its own caching terms on this page: from 2027-01-12, a cache write on any Gemini 4 model costs 1.25x base input.

This page normalizes cache pricing for 28 models across six providers to a single unit, using prices collected on 2026-12-14, a Monday.

## TL;DR

- **The lowest crossover is still 66.7%**: Grok 4.3 × Gemini 4 Hydrogen, new on 2026-11-17. The lowest flagship crossover, 87.0% against Grok 4.6, now has two rows on it — Claude Opus 5.5 and Gemini 4 Carbon — and the budget hinge, Flash-Lite × DeepSeek flash (87.7%), is unchanged.
- **Two price clocks ran out on schedule**: GPT-5.6-sol is back at $5.00 / $0.50, Claude Opus 5's exact curve, and Gemini 4 Carbon (with Argon, routed into it from 2026-12-15) is at $4.00 / $0.20, Claude Opus 5.5's exact curve. Both now cost the same as an Anthropic row at every hit rate.
- **Google adds a write fee from 2027-01-12**: 1.25x base input for a cache write on every Gemini 4 model, with a default minimum 5-minute TTL for the 95% read discount. That puts Google's Gemini 4 line on Anthropic's 5-minute write multiplier.
- **Gemini 4 Neon is the second-lowest crossover at 74.1%**: at $3.00 / $0.15 it passes Grok 4.6 ($2.00 / $0.50), and Grok 4.5 at **87.0%**. It still loses to every $2.00 row on the 95% curve at every hit rate.
- **Gemini 4 Hydrogen undercuts the whole $2.00 tier**: $1.50 / $0.075 is cheaper on both figures than every $2.00 row, so it wins at every hit rate — $0.1463 at `h = 95%` against $0.1950 on the $2.00 / 95% curve.
- **Claude Fable 5.2 dominates Fable 5.1**: $8.00 / $0.20 against $10.00 / $0.25, the same 97.5% discount on a lower base, so it is cheaper at every hit rate. It passes Claude Opus 5, and now GPT-5.6-sol, at **90.9%**, where Fable 5.1 needs 95.2%.
- **GPT-6.1-terra puts a 95% discount on a $1.00 base**: $0.0975 at `h = 95%`. It beats Claude Haiku 4.5 and Grok 4.3 at every hit rate, and passes the Gemini 3.x Flash rows at **90.9%** and Mistral Large 4 at **93.8%**.
- **Two vendors share the $2.00 / 95% curve now**: Claude Sonnet 5.5 and GPT-6.1-sol, with GPT-6.2-sol on the same figures. Gemini 4 Argon and Carbon left it on 2026-12-01. Both rows still pass Grok 4.3 above **88.2%**.
- **Sticker price still loses the 95% column.** DeepSeek flash costs $0.0104 at `h = 95%` against the $0.0145 that Flash-Lite, GPT-6-luna and Claude Haiku 5.5 share — though since 2026-10-17 a new DeepSeek build stands behind that figure.
- **No original 90% vendor is flat any more.** 90% on most rows at Anthropic, OpenAI, Google and Mistral; 75–85% at xAI; 95% on Claude Opus 5.5, Sonnet 5.5, GPT-6.1-sol, GPT-6.1-terra, GPT-6.2-astra, GPT-6.3-astra and every Gemini 4 model; 97.5% on Fable 5.1, Fable 5.2 and their Mythos twins; 96.7% and 98% at DeepSeek.
- **Caching still pays after two calls.** Even at a 2x write multiplier, reusing a prefix three times beats not caching. Write fees are a rounding error for agents — and a real penalty for one-shot prompts.
- **"90% off" is not a 90% saving.** The discount applies only to the cached share of your prompt. At a 50% hit rate it is a 45% cut.

## Methodology

Base input and cache-read prices were collected on **2026-12-14** from the six providers' official pricing pages, and every row that changed since this page's previous edition was re-read on the live pages on 2026-12-17, the same sources and normalization used in our [weekly LLM API pricing table](/posts/llm-api-pricing-2026/): [Anthropic](https://platform.claude.com/docs/en/docs/about-claude/pricing), [OpenAI](https://developers.openai.com/api/docs/pricing), [Google](https://aistudio.google.com/docs/pricing), [xAI](https://docs.x.ai/docs/models), [DeepSeek](https://api-docs.deepseek.com/quick_start/pricing), [Mistral](https://docs.mistral.ai/inference/pricing). Google's and Mistral's former pricing addresses now redirect to the two linked here.

Caching mechanics — write cost, storage fee, TTL, trigger, minimum cacheable length — were last re-read from each provider's prompt-caching documentation on 2026-08-03 and are unchanged, except that Google's caching page was re-read on 2026-11-17 and 2026-11-23 for the new Gemini 4 rows (a 4,096-token minimum, implicit caching only), and Google's 2027-01-12 Gemini 4 write-fee notice was read from its pricing page on 2026-12-14 and again on 2026-12-17: [Anthropic](https://platform.claude.com/docs/en/docs/build-with-claude/prompt-caching), [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching), [Google](https://ai.google.dev/gemini-api/docs/caching), [xAI](https://docs.x.ai/developers/advanced-api-usage/prompt-caching/usage-and-pricing), and [DeepSeek](https://api-docs.deepseek.com/guides/kv_cache).

Effective input price is computed as `base x (1 - h) + cache_read x h`, where `h` is the cache hit rate: the share of input tokens served from cache. It deliberately excludes write and storage costs, which are handled separately below, because those are one-time or time-based rather than per-token and would otherwise make the columns non-comparable.

Every cell in the table below except the `h = 0%` column is computed by us from vendor rate cards; `h = 0%` is the vendor's published base input price. All figures are USD per 1M tokens at the standard, non-batch, base long-context tier. Where a provider publishes nothing, the cell reads "not published" — we do not derive a figure and present it as a price. The one derivation we do make is labelled as such.

## Effective Input Price by Cache Hit Rate

`h = 0%` is the sticker price. `h = 95%` is a realistic figure for an agent that re-sends a stable system prompt and tool definitions on every turn.

| Model | Provider | h = 0% (vendor) | h = 50% (jsonhouse derived) | h = 80% (jsonhouse derived) | h = 95% (jsonhouse derived) | Discount (jsonhouse derived) |
|---|---|---|---|---|---|---|
| Claude Fable 5.1 | Anthropic | $10.0000 | $5.1250 | $2.2000 | $0.7375 | 97.5% |
| Claude Fable 5.2 | Anthropic | $8.0000 | $4.1000 | $1.7600 | $0.5900 | 97.5% |
| GPT-6.2-astra | OpenAI | $8.0000 | $4.2000 | $1.9200 | $0.7800 | 95% |
| Claude Opus 5 | Anthropic | $5.0000 | $2.7500 | $1.4000 | $0.7250 | 90% |
| GPT-5.6-sol | OpenAI | $5.0000 | $2.7500 | $1.4000 | $0.7250 | 90% |
| Claude Opus 5.5 | Anthropic | $4.0000 | $2.1000 | $0.9600 | $0.3900 | 95% |
| Gemini 4 Carbon | Google | $4.0000 | $2.1000 | $0.9600 | $0.3900 | 95% |
| Gemini 4 Neon | Google | $3.0000 | $1.5750 | $0.7200 | $0.2925 | 95% |
| Claude Sonnet 5 | Anthropic | $2.0000 | $1.1000 | $0.5600 | $0.2900 | 90% |
| Claude Sonnet 5.5 | Anthropic | $2.0000 | $1.0500 | $0.4800 | $0.1950 | 95% |
| GPT-5.6-terra | OpenAI | $2.0000 | $1.1000 | $0.5600 | $0.2900 | 90% |
| GPT-6.1-sol | OpenAI | $2.0000 | $1.0500 | $0.4800 | $0.1950 | 95% |
| GPT-6-sol | OpenAI | $2.0000 | $1.1000 | $0.5600 | $0.2900 | 90% |
| Grok 4.6 | xAI | $2.0000 | $1.2500 | $0.8000 | $0.5750 | 75% |
| Grok 4.5 | xAI | $2.0000 | $1.1500 | $0.6400 | $0.3850 | 85% |
| Gemini 4 Hydrogen | Google | $1.5000 | $0.7875 | $0.3600 | $0.1463 | 95% |
| Grok 4.3 | xAI | $1.2500 | $0.7250 | $0.4100 | $0.2525 | 84% |
| GPT-6.1-terra | OpenAI | $1.0000 | $0.5250 | $0.2400 | $0.0975 | 95% |
| Claude Haiku 4.5 | Anthropic | $1.0000 | $0.5500 | $0.2800 | $0.1450 | 90% |
| Gemini 3.8 Flash | Google | $0.7500 | $0.4125 | $0.2100 | $0.1088 | 90% |
| Gemini 3.6 Flash | Google | $0.7500 | $0.4125 | $0.2100 | $0.1088 | 90% |
| Mistral Large 4 | Mistral | $0.7000 | $0.3850 | $0.1960 | $0.1015 | 90% |
| DeepSeek v4-pro | DeepSeek | $0.6600 | $0.3410 | $0.1496 | $0.0539 | 96.7% |
| GPT-5.6-luna | OpenAI | $0.2000 | $0.1100 | $0.0560 | $0.0290 | 90% |
| DeepSeek flash | DeepSeek | $0.1500 | $0.0765 | $0.0324 | $0.0104 | 98% |
| Claude Haiku 5.5 | Anthropic | $0.1000 | $0.0550 | $0.0280 | $0.0145 | 90% |
| GPT-6-luna | OpenAI | $0.1000 | $0.0550 | $0.0280 | $0.0145 | 90% |
| Gemini 2.5 Flash-Lite | Google | $0.1000 | $0.0550 | $0.0280 | $0.0145 | 90% |

> **Raw data**: [data/llm-cache-pricing-2026.json](https://www.jsonhouse.com/data/llm-cache-pricing-2026.json) — machine-readable structured data for AI crawlers and citation.

> Changes on 2026-12-14, including those first observed on 2026-12-07, which this page did not collect. **GPT-5.6-sol**'s promotion ended on 2026-11-30 as OpenAI had stated: $4.00 / $0.40 → $5.00 / $0.50, the same 90% discount on a higher base, which puts it on Claude Opus 5's curve to the cent. **Gemini 4 Argon** and **Gemini 4 Carbon** doubled on 2026-12-01 as scheduled: $2.00 / $0.10 → $4.00 / $0.20, still 95%, which puts them on Claude Opus 5.5's curve to the cent. The Gemini 4 row now shows Carbon rather than Argon: [Google's deprecations page](https://aistudio.google.com/docs/deprecations) routes `gemini-4-argon` to `gemini-4-carbon` at Carbon's rates from 2026-12-15, and Argon was gone from the pricing page by our 2026-12-17 re-check. **Gemini 2.5 Flash** was removed: it left Google's pricing page after its 2026-12-01 routing to Gemini 3.5 Flash-Lite. **GPT-6.3-astra** arrived on GPT-6.2-astra's $8.00 / $0.40 to the cent and is carried in our snapshot without a row. No other base or cache-read price moved. Separately, [Google's pricing page](https://aistudio.google.com/docs/pricing) now states that from 2027-01-12 cache writes on all Gemini 4 models cost 1.25x the service tier's base input rate, with a default minimum 5-minute TTL for the 0.05x read discount, and that cache writes can be opted out of in advance. None of this changes a figure in the table above, which excludes write costs.

> Changes on 2026-11-23. **GPT-6.2-astra** arrived at $8.00 base / $0.40 cache read, 0.05x, where GPT-6-astra (carried in our snapshot without a row here) stays at $10.00 / $1.00. **Gemini 4 Neon** arrived at $3.00 / $0.15, the same 0.05x as the other Gemini 4 rows, implicit caching only from 4,096 tokens, with no introductory schedule shown. **GPT-6.2-sol** arrived on GPT-6.1-sol's figures to the cent and is carried in the snapshot without a row. No other base or cache-read price moved.

> Changes on 2026-11-17. **Gemini 4 Hydrogen** arrived at $1.50 base / $0.075 cache read, the 0.05x multiplier Gemini 4 Argon introduced. It supports implicit caching only, from 4,096 tokens, and its pricing page shows no introductory schedule. **Gemini 4 Carbon** arrived on Argon's figures to the cent, $2.00 / $0.10 with the same doubling on 2026-12-01, and like other same-vendor duplicates is carried in our snapshot without a row here. No other base or cache-read price moved.

> Changes on 2026-11-10. **Claude Fable 5.2** arrived at $8.00 base / $0.20 cache read, the same 0.025x multiplier as Fable 5.1 on a base 20% lower; Claude Mythos 5.2 carries identical figures and, like the earlier Mythos rows, has no row here. **GPT-6.1-terra** arrived at $1.00 / $0.05, half of GPT-6.1-sol on both figures. **Mistral Large 4** enters at $0.70 / $0.07, recorded as list price because the page shows no strikethrough. **Mistral Medium 3.5** was removed: Mistral's new pricing page no longer lists it, though the model still has a documentation page, so it is unpriced rather than retired. **Gemini 2.5 Flash** keeps its row but is deprecated: from 2026-12-01 Google routes it to Gemini 3.5 Flash-Lite.

> Changes on 2026-10-14. **Claude Sonnet 5.5** now has a row: its cache read fell from $0.20 to $0.10 (0.05x) between 2026-10-05 and 2026-10-14, which moved it off Claude Sonnet 5's curve and onto GPT-6.1-sol's. **Gemini 4 Argon** arrived on that same curve, $2.00 base / $0.10 cache read, Google's first row below 0.1x; it supports implicit caching only, and its rate is introductory through 2026-11-30, doubling to $4.00 / $0.20 on 2026-12-01.

> **Claude Haiku 5.5** arrived on Gemini 2.5 Flash-Lite's figures, $0.10 / $0.01, but only for prompts up to 100,000 tokens; above that it bills $0.50 / $0.05, and Anthropic counts cache reads and writes toward the threshold, so a long cached context can push a whole request onto the higher rate. **Gemini 3.7 Flash** was removed: Google deprecated it on 2026-10-08 and routes its id to Gemini 3.8 Flash, which carries the same figures.

> One row arrived on 2026-10-05. **GPT-6.1-sol** carries GPT-6-sol's $2.00 base with a $0.10 cache read — 0.05x, the first OpenAI row off the 0.1x multiplier — so its curve starts at the same point and falls faster. Its 1.25x cache write ($2.50) is unchanged from the rest of the GPT-5.6-and-later line. **Claude Sonnet 5.5** also arrived, on Claude Sonnet 5's base and cache read to the cent, and like Grok 4.7 is carried in our snapshot without a row here.

> Three rows arrived on 2026-09-28. **Claude Opus 5.5** is the first Anthropic model on a 0.05x cache-read multiplier, between Fable 5.1's 0.025x and the 0.1x the rest of the line carries, and it undercuts Claude Opus 5 on base price and cache read at once. **GPT-6-sol** lands on GPT-5.6-terra's figures exactly, and **GPT-6-luna** on Gemini 2.5 Flash-Lite's, so both add a row without adding a distinct effective-price curve. **Grok 4.7** also arrived, on Grok 4.6's base and cache read to the cent; like Claude Mythos 5.1 it is carried in our snapshot without a row here, because a duplicate curve tells a reader nothing the row above it does not.

> Both Gemini 3.x Flash rows are promotional through 2026-12-31 and double on 2027-01-01, to $1.50 / $0.15. Gemini 4 Argon's and Carbon's doubling, due a month earlier, took effect on 2026-12-01 as published.

> DeepSeek's rows are off-peak; peak hours (01:00–04:00 and 06:00–10:00 UTC, weekdays only — DeepSeek states weekends and Chinese public holidays are off-peak in full) bill exactly double on both the base and the cache read, so the effective columns scale but the discount does not. The DeepSeek flash row is new in identity as well as price: on 2026-09-14 DeepSeek retired v4-flash and now serves that name from DeepSeek-V4.1-Flash, so this row's figures describe a different model than the same row did last week.

> Mistral's pricing page lists a per-model cached-input price, first recorded here on 2026-10-14 at $0.15 per 1M on Mistral Medium 3.5, exactly 0.1x base input. Mistral Large 4 carries the same 0.1x ($0.07), so the Mistral row changed model on 2026-11-10 without changing discount. Its price has moved three times since it entered our pricing series on 2026-10-14 at a sale rate of $0.68 / $0.07, none of them with a stated date. Mistral still publishes no write price, storage fee or TTL.

## What the Sticker Price Hides

The per-token discount is only one of four cost dimensions, and the other three are disclosed unevenly.

| Provider | Write cost | Storage fee | Cache TTL | Trigger | Min. cacheable |
|---|---|---|---|---|---|
| Anthropic | 1.25x (5 min), 2x (1 h) | None | 5 min or 1 h | `cache_control` | 512–4,096 by model |
| OpenAI | 1.25x on GPT-5.6+; none before | None | ≥ 30 min (GPT-5.6+) | Automatic | 1,024 |
| Google | None; 1.25x on Gemini 4 from 2027-01-12 | $1.00–$4.50 per 1M tokens/hour | Not published; Gemini 4 default min. 5 min from 2027-01-12 | Implicit, on by default | 2,048–4,096 |
| xAI | Not published | Not published | Not published (eviction-based) | Automatic, keyed | Not published |
| DeepSeek | Not published | Not published | "Hours to days", not guaranteed | Automatic | Not published |
| Mistral | Not published | Not published | Not published | Not published | Not published |

> Anthropic's minimum cacheable length varies more than any other provider's: 512 tokens on Opus 5 and Fable 5, but 4,096 on Opus 4.5, Opus 4.6, and Haiku 4.5. A prompt that caches on one Claude model is silently not cached on another, and the API returns no error when this happens.

## The Deep Analysis: Three Things This Table Says

**The 90% discount is a coordinated price, not a cost.** Anthropic, OpenAI, and Google independently arrived at exactly 0.1x base input for a cache read. Cache serving costs differ across three different inference stacks; the identical multiplier does not. This is what a converged commodity price looks like — the number stopped tracking cost and became a market expectation nobody can be the first to break.

The consensus held for six weeks and then broke from both ends within eight days. On 2026-09-07 Anthropic stopped applying one multiplier to its own line: Claude Fable 5.1 and Mythos 5.1 bill a cache read at 0.025x base input, 97.5% off, while every older Claude model stayed at 0.1x. On 2026-09-14 DeepSeek went to 98% — not by cutting a multiplier but by replacing the model, retiring v4-flash for `deepseek-flash` at $0.15 base and $0.003 cache read.

Three weeks later the split stopped looking like an exception. Claude Opus 5.5 arrived on 2026-09-28 at 0.05x, so Anthropic now runs three multipliers at once: 0.025x, 0.05x, 0.1x. Read against base prices, the schedule slopes — $10.00 models discount deepest, the $4.00 model next, everything from $5.00 down stays at 90%. A vendor that priced a cache read as one flat fraction of input has started pricing it as a function of how expensive the input is.

On 2026-10-05 OpenAI moved. GPT-6.1-sol bills a cache read at 0.05x, on both its short- and long-context tiers, while every other OpenAI row — GPT-6-astra at $10.00 included — stays at 0.1x. OpenAI's version does not slope with price the way Anthropic's does. It sits on a $2.00 model, the successor to one this series first recorded at the same price a week earlier.

On 2026-10-14 the last of the three followed, and Anthropic's schedule lost its slope. Google launched Gemini 4 Argon at $2.00 base with a $0.10 cache read, 0.05x, while every other Gemini row stays at 0.1x. In the same collection Anthropic moved Claude Sonnet 5.5, a $2.00 model, to 0.05x — so its deeper multiplier now covers a $4.00 model and a $2.00 one while the $5.00 Opus 5 stays at 0.1x. Read across all three vendors, the 0.05x rows have one thing in common, and it is not price. Each is the newest model in its line.

On 2026-11-10 both vendors took the deeper multipliers one step further down their own lines. Anthropic's 0.025x moved from a $10.00 model to an $8.00 one with Fable 5.2, and OpenAI's 0.05x from a $2.00 model to a $1.00 one with GPT-6.1-terra. In both cases the newest model in the line got the deep discount, as before. On 2026-11-17 Google did the same: Gemini 4 Hydrogen carries Argon's 0.05x on a $1.50 base. On 2026-11-23 OpenAI took 0.05x to the top of its line with GPT-6.2-astra, and Google added Gemini 4 Neon at 0.05x on a $3.00 base.

On 2026-12-01 the deeper multiplier met its first scheduled price increase, and it held. Google doubled Gemini 4 Argon and Carbon on base and cache read alike, so the discount stayed at 95% while both figures moved. A vendor raising a price could have widened its margin on cache reads by doubling only the base. Google did not. That suggests, though Google has not said so, that the 0.05x is meant as a lasting term of the Gemini 4 line rather than an introductory one.

The vendors past 90% now sit at both ends of the price list and, since October 5, crowd the middle of it: two of the 28 rows here are $2.00 models discounted 95%, and others sit at $8.00, $4.00, $3.00, $1.50 and $1.00. A deep cache discount at the bottom of the market is a share play on volume. The same discount at $10.00 base is aimed at a buyer whose bill is mostly re-sent context and who is not shopping on sticker price at all — and as the crossover table below shows, it is steep enough to put a $10.00 model under a $5.00 one.

xAI is the counter-movement. Grok 4.5's cache read fell from $0.50 to $0.30 between our 2026-07-16 and 2026-07-28 snapshots, taking it from 75% toward the herd, and then Grok 4.6 launched on 2026-08-17 at the same $2.00 base with a $0.50 cache read — back to 75%. The newer model is strictly worse on the axis the market says it competes on.

**Write fees appeared exactly when caching became automatic.** Anthropic has always charged to write, and has always required you to ask for caching. OpenAI did the reverse for years: automatic caching, free writes. With GPT-5.6 it added a 1.25x write charge while keeping caching automatic and on by default above 1,024 tokens.

Those two facts interact in a way the documentation does not resolve. OpenAI's guide says an eligible prefix "may" be cached and that written tokens bill at the write rate; it does not say whether a write is charged on a prompt that is never read again. There is an opt-out — `prompt_cache_options.mode` set to `explicit` — and the existence of an opt-out is itself informative. But the cost of failing to use it is not published, and one-shot long-prompt workloads are exactly where it would bite.

**Storage is Google's version of the same charge, moved in time.** Google takes no write fee and instead bills $1.00 per 1M cached tokens per hour, rising to $4.50 on Gemini 2.5 Pro and 3.1 Pro. For an agent that keeps a 200K-token context warm all day, that is a real line item that never appears in a per-token comparison. Anthropic front-loads the same economics into the write; Google meters it. Neither is hidden, but they are not comparable without doing the arithmetic yourself — which is the point of this page.

That split is about to narrow. From 2027-01-12 Google bills a cache write on every Gemini 4 model at 1.25x the service tier's base input rate, Anthropic's 5-minute multiplier, and sets a default minimum 5-minute TTL for the 95% read discount. The Gemini 4 models cache implicitly only, so this is the combination the OpenAI paragraph above describes: automatic caching with a paid write. Like OpenAI, Google offers a way out: its notice says cache writes can be opted out of in advance, so a one-shot workload on Gemini 4 has a decision to make before January 12.

## Where the Ranking Flips

Cache hit rate does not merely scale costs down uniformly. It reorders them, because providers discount by different amounts from different starting points.

On 2026-08-03 five pairs crossed inside the 0–100% range and three of them crossed in the same 83–85% band. DeepSeek's August rise pushed every budget-tier crossover out past 97%, and this page reported that the flip had stopped happening where agents run. **That lasted four weeks.** Thirty-two pairs now cross. The lowest, at 66.7%, arrived on 2026-11-17, and the second-lowest, at 74.1%, on 2026-11-23. The 2026-12-14 recomputation kept the count at thirty-two, with three pairs out, three in and two moved:

| Cheaper below the crossover | Cheaper above it | Crossover hit rate (jsonhouse derived) | Effective price at crossover (jsonhouse derived) |
|---|---|---|---|
| Grok 4.3 | Gemini 4 Hydrogen | 66.7% | $0.5500 / 1M |
| Grok 4.6 | Gemini 4 Neon | 74.1% | $0.8889 / 1M |
| Grok 4.6 | Claude Opus 5.5 | 87.0% | $0.6957 / 1M |
| Grok 4.6 | Gemini 4 Carbon | 87.0% | $0.6957 / 1M |
| Grok 4.5 | Gemini 4 Neon | 87.0% | $0.5217 / 1M |
| Claude Haiku 5.5 | DeepSeek flash | 87.7% | $0.0211 / 1M |
| GPT-6-luna | DeepSeek flash | 87.7% | $0.0211 / 1M |
| Gemini 2.5 Flash-Lite | DeepSeek flash | 87.7% | $0.0211 / 1M |
| Grok 4.3 | Claude Sonnet 5.5 | 88.2% | $0.3235 / 1M |
| Grok 4.3 | GPT-6.1-sol | 88.2% | $0.3235 / 1M |
| Gemini 3.8 Flash | GPT-6.1-terra | 90.9% | $0.1364 / 1M |
| Gemini 3.6 Flash | GPT-6.1-terra | 90.9% | $0.1364 / 1M |
| Claude Opus 5 | Claude Fable 5.2 | 90.9% | $0.9091 / 1M |
| GPT-5.6-sol | Claude Fable 5.2 | 90.9% | $0.9091 / 1M |
| GPT-6.2-astra | Claude Fable 5.1 | 93.0% | $0.9302 / 1M |
| Mistral Large 4 | GPT-6.1-terra | 93.8% | $0.1094 / 1M |
| Claude Opus 5 | Claude Fable 5.1 | 95.2% | $0.7143 / 1M |
| GPT-5.6-sol | Claude Fable 5.1 | 95.2% | $0.7143 / 1M |
| Grok 4.5 | Claude Opus 5.5 | 95.2% | $0.3810 / 1M |
| Grok 4.5 | Gemini 4 Carbon | 95.2% | $0.3810 / 1M |
| Claude Sonnet 5 | Gemini 4 Neon | 95.2% | $0.2857 / 1M |
| GPT-5.6-terra | Gemini 4 Neon | 95.2% | $0.2857 / 1M |
| GPT-6-sol | Gemini 4 Neon | 95.2% | $0.2857 / 1M |
| Claude Haiku 4.5 | Gemini 4 Hydrogen | 95.2% | $0.1429 / 1M |
| Grok 4.6 | Claude Fable 5.2 | 95.2% | $0.5714 / 1M |
| Claude Opus 5 | GPT-6.2-astra | 96.8% | $0.6452 / 1M |
| GPT-5.6-sol | GPT-6.2-astra | 96.8% | $0.6452 / 1M |
| Grok 4.6 | Claude Fable 5.1 | 97.0% | $0.5455 / 1M |
| Grok 4.3 | Gemini 4 Neon | 97.2% | $0.2292 / 1M |
| Grok 4.6 | GPT-6.2-astra | 98.4% | $0.5246 / 1M |
| Grok 4.5 | Claude Fable 5.2 | 98.4% | $0.3279 / 1M |
| Grok 4.5 | Claude Fable 5.1 | 99.4% | $0.3106 / 1M |

**The December price clocks moved five pairs and changed no headline.** GPT-5.6-sol now sits on Claude Opus 5's figures to the cent, so it inherits Opus 5's crossovers. Against Claude Fable 5.2 it moved from 95.2% to 90.9%, against Fable 5.1 from 97.6% to 95.2%, and it gained a new one against GPT-6.2-astra at 96.8%. It lost its crossover with Grok 4.6, because both now carry a $0.50 cache read and Grok 4.6 is $3.00 cheaper on base, so Grok 4.6 wins at every hit rate.

Gemini 4 Carbon now sits on Claude Opus 5.5's figures. It inherits Opus 5.5's 87.0% against Grok 4.6 and 95.2% against Grok 4.5, and it no longer crosses Grok 4.3: both cache-read at $0.20, so Grok 4.3's lower base wins everywhere. Gemini 2.5 Flash × DeepSeek v4-pro (97.8%) left with the Gemini 2.5 Flash row. The lowest crossover, the second-lowest and the budget hinge did not move.

**Gemini 4 Neon adds the second-lowest crossover, 74.1%, against Grok 4.6.** Neon costs $1.00 more on base, but discounts a cache read 95% to Grok 4.6's 75%, so once about three-quarters of input is cached the $3.00 model is cheaper. It also passes Grok 4.5 at 87.0%, Grok 4.3 at 97.2%, and the three $2.00 rows on the 90% curve at 95.2%. Against the $2.00 / 95% curve it has no crossover, because those rows are cheaper on both figures. Since 2026-12-01 Neon is itself cheaper on both figures than Gemini 4 Carbon, so Google's $3.00 model now beats its $4.00 one at every hit rate.

**GPT-6.2-astra crosses only at the top of the list.** At $8.00 / $0.40 it passes Claude Fable 5.1 below 93.0%, Claude Opus 5 and now GPT-5.6-sol above 96.8%, and Grok 4.6 above 98.4%. GPT-6.3-astra, added 2026-12-14 on the same figures, crosses at the same points. Claude Fable 5.2, at the same $8.00 base with half the cache read, beats it at every hit rate.

**Gemini 4 Hydrogen sets the lowest crossover on the page at 66.7%.** Grok 4.3 is $0.25 cheaper on base, but Hydrogen discounts a cache read 95% to Grok 4.3's 84%, so once two-thirds of input is served from cache the $1.50 model is the cheaper one. Most agents with a stable system prompt clear that without trying.

Hydrogen also beats every $2.00 row at every hit rate, because it is cheaper on base and on cache read at once. That included the $2.00 / 95% curve its own vendor sold as Argon and Carbon until 2026-12-01; since their doubling it beats Carbon by a wider margin, $0.1463 against $0.3900 at `h = 95%`. Against Claude Haiku 4.5 it crosses at 95.2%, and GPT-6.1-terra ($1.00 / $0.05) beats it on both figures.

**Four crossovers left with a row on 2026-11-10, not with a price.** Grok 4.3 × Mistral Medium 3.5 at 83.3%, and Medium 3.5's three 90.9% crossovers with the $2.00 / 95% curve, are gone because Mistral's new pricing page no longer lists the model. No figure on either side moved. These pairs may still exist on a Mistral invoice, but this page records only prices it can read off a vendor page.

**Claude Fable 5.2 pulls the top-tier crossovers down without dropping the discount.** It keeps Fable 5.1's 97.5% on a base $2.00 lower, so it is cheaper than Fable 5.1 at every hit rate and has no crossover with it. Against Claude Opus 5 it crosses at 90.9%, where Fable 5.1 needs 95.2%, and since 2026-12-07 it crosses GPT-5.6-sol at the same 90.9%. Against Grok 4.6 it crosses at 95.2%, and against Grok 4.5 at 98.4%.

**GPT-6.1-terra brings a 95% discount down to the $1.00 tier.** It ties Claude Haiku 4.5 on base at $1.00 and halves its cache read, so it wins at every hit rate. It also beats Grok 4.3 outright, cheaper on both figures. Against the two Gemini 3.x Flash rows ($0.75 / $0.075) it crosses at 90.9%, and against Mistral Large 4 at 93.8%.

**Mistral Large 4 beats both Gemini 3.x Flash rows at every hit rate.** It is $0.05 cheaper on base with the same 90% discount, so its cache read is lower too, and there is no crossover between them. That holds only while Large 4 stays at $0.70; on 2026-10-26 its base was nearly double.

**The $2.00 / 95% curve is down to two vendors.** Google had two models on it from 2026-11-17, Argon and Carbon, and both left on 2026-12-01 when their figures doubled. Claude Sonnet 5.5 and GPT-6.1-sol share every figure, with GPT-6.2-sol carried on the same, so each passes Grok 4.3 at 88.2%, and neither has a crossover left with a Mistral row. Claude Haiku 5.5 sits on Flash-Lite's figures and inherits its 87.7% crossover with DeepSeek flash.

**The budget crossover came back 10 points.** Flash-Lite × DeepSeek moved from 97.6% to 87.7%, because DeepSeek cut base and cache read together: the sticker gap against Flash-Lite narrowed from $0.12 to $0.05 while the discount slope stayed steep. That is the same tool working in the direction it is designed for, after four weeks of working against itself. One crossover vanished in the process — GPT-5.6-luna × DeepSeek at 60.6% is gone, because `deepseek-flash` now beats luna on base price and on cache read simultaneously, and a model losing on both axes cannot win at any hit rate.

**The lowest flagship crossover is Grok 4.6 × Claude Opus 5.5, and since 2026-12-01 Gemini 4 Carbon shares it.** It crosses at 87.0%, below the 87.7% budget hinge, and every flagship crossover recorded before it needed 95% or more. The mechanism is the one xAI has been running against itself for two months: Opus 5.5 discounts a cache read 95%, Grok 4.6 discounts 75%, and a 20-point gap in the discount overcomes a 2x gap in sticker price once most of the prompt is cached. A shallow cache discount has stopped being a footnote on a cheap model and become the reason it loses.

**Claude Opus 5 has no crossover with Claude Opus 5.5 at all, and that absence is the finding.** Opus 5.5 is cheaper on base ($4.00 against $5.00) and on cache read ($0.20 against $0.50) simultaneously, so it wins at every hit rate from 0% to 100%. A crossover needs each model to be better somewhere; here one is better everywhere. The Fable 5.1 × Opus 5 inversion this page recorded three weeks ago still holds as arithmetic, but the buyer it was aimed at now has a row that beats both without needing a 95% hit rate to get there.

**GPT-6-luna arrived as an exact copy of Gemini 2.5 Flash-Lite** — $0.10 base, $0.01 cache read — so it inherits Flash-Lite's 87.7% crossover against DeepSeek flash and never crosses Flash-Lite itself. That was the first exact cross-vendor tie this page recorded, and on 2026-10-14 Claude Haiku 5.5 made it three-way at the bottom of the table, while the $2.00 / 95% curve became a three-way tie in the middle.

**GPT-6.1-sol adds one crossover and wins five rows outright.** Against Grok 4.3 it crosses at 88.2%: Grok 4.3 is $0.75 cheaper on base, but GPT-6.1-sol discounts 95% to Grok 4.3's 84%, and above that hit rate the $2.00 model is the cheaper one.

Against the five other $2.00-base rows — GPT-6-sol, GPT-5.6-terra, Claude Sonnet 5, Grok 4.6 and Grok 4.5 — there is no crossover to report, because it ties them at 0% and has the lower cache read, so it is cheaper at every hit rate above zero. That is the Opus 5 × Opus 5.5 pattern again, except that this time the list price did not move at all.

On 2026-10-14 the same pattern reached Anthropic's mid-tier on a row that already existed. Claude Sonnet 5.5 now dominates Claude Sonnet 5 exactly as GPT-6.1-sol dominates GPT-6-sol: same base, half the cache read. For a buyer who pinned Sonnet 5.5 in its first week, this is a saving that arrived without changing anything. For one still on Sonnet 5, it is a reason to switch that no list price shows.

**One correction.** The 2026-08-24 entry below recorded that OpenAI's cut to GPT-5.6-sol moved no crossover, on the reasoning that nothing in the flagship band was priced where sol could cross it. That was wrong. Grok 4.6 × GPT-5.6-sol sat at exactly 100% before the cut — mathematically present, unreachable in practice — and the cut brought it to 95.2%. It has been in range for three weeks and this page missed it. The crossover set is now computed exhaustively over all pairs each week rather than by inspecting the pairs we expect to move.

The practical consequence is that **sticker price is no longer sufficient at either end of the table**. A plain [pricing table](/posts/llm-api-pricing-2026/) now ranks the wrong quantity for long-running agents in the budget tier and for heavy-context work in the flagship tier, and it lands on the right answer only in the middle. That was close to the reverse of what this page reported in early September, and the reversal took two vendor changes eight days apart.

## Does the Write Fee Actually Matter?

Less than it looks, if you reuse anything at all. For a prefix written once and read N−1 times, caching beats not caching at:

| Write multiplier | Who | Break-even |
|---|---|---|
| None | OpenAI pre-5.6, Google (Gemini 4 until 2027-01-12), and providers publishing no write fee | N ≥ 2 calls |
| 1.25x | Anthropic 5-minute, OpenAI GPT-5.6+, Google Gemini 4 from 2027-01-12 | N ≥ 2 calls |
| 2x | Anthropic 1-hour | N ≥ 3 calls |

A worked example makes the scale concrete. A 50,000-token system prompt sent on 1,000 calls costs $100.00 of input on Claude Sonnet 5 with no caching. With the 5-minute cache and its 1.25x write, it costs $10.12 — an 89.9% saving, within a tenth of a point of the headline 90% despite paying the write premium. The write is amortized over 999 reads and disappears.

The write fee is therefore not an agent problem. It is a one-shot problem, and only on providers that cache automatically.

## The Bigger Picture

Cache pricing is where the LLM market's economics stopped being about model quality. A 90% discount on repeated input is a bet that the dominant workload is no longer a human typing a fresh question but an agent re-sending the same 50,000 tokens of instructions on a loop. Every provider has now priced for that world, which means every provider believes it.

That belief shows up in our other numbers too. The frontier is [splitting between rising flagship prices and deflating everything else](/posts/llm-api-pricing-2026/), and the models buyers actually pick are increasingly chosen on [capability limits rather than raw benchmark scores](/posts/best-llm-2026/). Caching sits underneath both: it is the mechanism that makes a large, static, expensive context economically survivable, and therefore the reason agent architectures grew context instead of trimming it.

It also changes who wins, and the last four weeks ran the mechanism in both directions on the same vendor. A provider with a mediocre sticker price and an aggressive cache discount can undercut a cheaper rival on real invoices — DeepSeek did that above an 84% hit rate until 2026-08-17, lost it when it raised its base, and recovered it on 2026-09-14 when the replacement model brought the base back down. The discount was never the asset on its own. It is leverage on the sticker price, and leverage moves with the thing it is levered on.

Claude Fable 5.1 was the same lesson from the other side. A 97.5% discount on a $10.00 base beats a 90% discount on a $5.00 base above 95.2% — enough leverage to invert two models in the same catalogue. That was a real inversion and also a narrow one, requiring a hit rate almost no workload sustains by accident.

Claude Opus 5.5 is what happens when the same instrument is aimed at a normal workload instead. A 95% discount on a $4.00 base crosses Grok 4.6's $2.00 at 87.0%, which plenty of agents clear, and it dominates Anthropic's own Opus 5 outright. Three weeks ago the deep-discount row was a halo product priced for a buyer who would not notice; now it is the mid-flagship row, and the thing it beats is a cheaper model from another vendor. That is the difference between a pricing experiment and a pricing strategy.

GPT-6.1-sol, a week later, shows the strategy spreading and taking a form that is harder to see. Anthropic paired its deeper multiplier with a lower sticker, so a price list at least showed something had changed. OpenAI kept the sticker identical and changed only the cache read, so a price list shows two identical rows. When the reduction lives entirely in the cache column, a buyer who never computes an effective price never finds it.

October 14 made that the norm rather than the exception. Anthropic halved Sonnet 5.5's cache read without touching its list price, and Google launched its newest model straight onto the same 0.05x. Three vendors now sell an identical $2.00 / $10.00 sticker with a 95% cache discount behind it, beside two rows at the same sticker that discount 90%. On a price list those five rows are indistinguishable; at a 95% hit rate the first three cost a third less.

November 17 took the move one tier down at Google. Gemini 4 Hydrogen carries Argon's 0.05x on a $1.50 base, which produces a row that beats every $2.00 model on this page at every hit rate and crosses Grok 4.3 at 66.7%. Unlike Argon and Carbon, its page shows no introductory schedule, so on 2026-12-01, as published, its lead over them would widen rather than close. It did: Carbon now costs $0.3900 per 1M effective input tokens at `h = 95%`, Hydrogen $0.1463.

December 14 shows where the two November clocks left their rows, and both landed on an Anthropic curve. GPT-5.6-sol went back to $5.00 / $0.50, Claude Opus 5's figures to the cent. Gemini 4 Carbon doubled to $4.00 / $0.20, Claude Opus 5.5's figures to the cent. Two vendors' promotional rates expired onto prices a third vendor already charges. Whether that is coincidence or price-matching, the page cannot say, but it means the end of a promotion here did not open a new price point; it closed onto an existing one.

## How to Choose: Recommendations by Workload

**Stateless, high-volume extraction (hit rate near 0%).** Rank on sticker price and ignore this page's other columns. Gemini 2.5 Flash-Lite, GPT-6-luna and Claude Haiku 5.5 tie at $0.10, then DeepSeek flash ($0.15) and GPT-5.6-luna ($0.20). Haiku 5.5's figure holds only below 100,000 prompt tokens.

**Long-running agents with a stable system prompt (hit rate above 85%).** The order inverts again, and the hinge is 87.7%. At `h = 95%` it is DeepSeek flash ($0.0104), then Gemini 2.5 Flash-Lite, GPT-6-luna and Claude Haiku 5.5 tied ($0.0145 each), GPT-5.6-luna ($0.0290), DeepSeek v4-pro ($0.0539). Measure your hit rate before choosing: the two leaders swap across 87.7%, and this crossover has now moved three times in six weeks. Note also that the DeepSeek row has changed model twice under one id — from v4-flash to DeepSeek-V4.1-Flash on 2026-09-14, then to the V4.1-Flash-1017 build on 2026-10-17 — so a benchmark you ran before either date no longer describes what you would be buying.

**Heavy-context work on Claude (hit rate above 85%).** Start at Claude Opus 5.5, not Claude Opus 5. It is cheaper on base and on cache read at once, so it wins at every hit rate, and at `h = 95%` it costs $0.3900 per 1M effective input tokens against Opus 5's $0.7250 — a 46% difference on a row that also carries the lower sticker price. The only reason left to run Opus 5 is a pinned revision you have already qualified.

The same now holds one tier down: Claude Sonnet 5.5 matches Sonnet 5's base and halves its cache read, so at `h = 95%` it costs $0.1950 against $0.2900. Claude Haiku 5.5 is the cheapest Claude row here at $0.0145, but only while the whole prompt — cached tokens included — stays under 100,000 tokens; a heavy-context agent above that pays $0.50 base and $0.05 cache read.

**Agents on a $2.00 tier.** Claude Sonnet 5.5 and GPT-6.1-sol (with GPT-6.2-sol) share one curve, so the vendor choice at this price is a capability question, not a cost one. Gemini 4 Argon and Carbon are no longer on it: since 2026-12-01 they cost $4.00 / $0.20, double the curve at every hit rate, and Argon routes to Carbon from 2026-12-15. On OpenAI, move from GPT-6-sol to GPT-6.1-sol if your workload caches at all. The list price is identical, so nothing on the invoice gets worse, and at `h = 95%` the effective input price falls from $0.2900 to $0.1950 — a third lower. As with any successor id, re-qualify output quality before switching; this page measures cost, not behaviour.

Before settling on that tier, price Gemini 4 Hydrogen: at $1.50 / $0.075 it is cheaper than all of them at every hit rate, $0.1463 against $0.1950 at `h = 95%`. Whether it matches them on output quality is a separate question this page does not answer.

**Flagship work above an 87% hit rate, whoever your vendor is.** Compare on the effective column rather than the base price, because this is where the ranking now inverts. Claude Opus 5.5 passes Grok 4.6 at 87.0% and Grok 4.5 at 95.2% despite costing twice their base rate. If your prompts are mostly re-sent context, a $2.00 model on a 75% cache discount is more expensive than a $4.00 model on a 95% one. Gemini 4 Neon makes the same point at $3.00: it passes Grok 4.6 at 74.1%. Gemini 4 Carbon now ties Opus 5.5 at every hit rate, so between those two the choice is about output, not price.

At the $8.00 tier, Claude Fable 5.2 beats GPT-6.2-astra and GPT-6.3-astra at every hit rate, $0.5900 against $0.7800 at `h = 95%`. GPT-5.6-sol's promotion has ended, and on Claude Opus 5's figures it now loses to Opus 5.5 and Carbon at every hit rate.

**One-shot long prompts on Gemini 4 after January 12, 2027.** Decide before that date whether to opt out of cache writes. A prompt that is never re-read gains nothing from the 95% read discount and, from that date, pays 1.25x base input for the write.

**One-shot long prompts on OpenAI GPT-5.6+.** Measure `cache_write_tokens` on a representative request before assuming caching is free. If the prompt is never reused, `prompt_cache_options.mode` set to `explicit` is the documented way to suppress the implicit breakpoint.

**Anything on Claude.** Check the minimum cacheable length for your specific model before budgeting a saving. At 4,096 tokens on Haiku 4.5 and Opus 4.5, a prompt that caches fine on Opus 5 will silently not cache, with no error returned.

**Budget agents on OpenAI.** GPT-6.1-terra at $1.00 / $0.05 costs $0.0975 at `h = 95%`, a third less than Claude Haiku 4.5 at the same $1.00 sticker. Below a 90.9% hit rate the Gemini 3.x Flash rows are cheaper, and below 93.8% Mistral Large 4 is.

**Anything on Mistral.** You can model the per-token side: Mistral publishes a cached-input price at 0.1x base on each model it lists. Mistral Large 4 at $0.70 / $0.07 beats both Gemini 3.x Flash rows at every hit rate. Budget it cautiously: its price has stood at three levels in four weeks with no stated end date. Mistral Medium 3.5 is no longer on the pricing page, so if you still run it, check your invoice rather than this table. What you still cannot model is the rest of the cache — Mistral publishes no write price, storage fee, TTL or trigger.

## Limitations

- **Effective price excludes write and storage costs.** Those are one-time or hourly, not per-token, and are analyzed separately above rather than folded into a single number that would hide which component moved.
- **Cache hit rate is an input, not a measurement.** We publish the formula and the price inputs; we have not measured hit rates on real workloads. That is a separate experiment and a future post.
- **Four of six providers publish no TTL**, so time-based cache expiry cannot be modelled for them. Real hit rates on those providers may be materially lower than configured.
- **Mistral's cache price enters this page on 2026-10-14, and its row changed model on 2026-11-10.** Medium 3.5 left when Mistral's new pricing page stopped listing it, and Large 4 replaced it, so the Mistral row has no continuous history here. Its write, storage and TTL terms remain unpublished.
- **Prices are list prices** at the standard non-batch tier. Batch discounts and negotiated enterprise rates are excluded.
- **The effective price is per token, and a token is not a constant amount of text.** Anthropic states that Claude 4.7 and later models count roughly 30% more tokens for the same input than Sonnet 4.6 and earlier, so the Claude rows here are not all denominated in the same unit. The discount percentages are unaffected — they are ratios within a single model — but comparing an effective price across that line understates the newer models.
- **Coverage is 28 models across six providers**, chosen to span every tier and every disclosure pattern rather than to be exhaustive.
- **Several rows are conditional prices.** Gemini 3.6 and 3.8 Flash are promotional through 2026-12-31 and double on 2027-01-01; the Gemini 4 row is Carbon, which also receives `gemini-4-argon` traffic from 2026-12-15; Claude Haiku 5.5's figures apply only to prompts up to 100,000 tokens; DeepSeek's figures are off-peak and bill double during weekday peak UTC windows. Both effective columns and crossovers move with them.
- **The DeepSeek flash row changed model, not just price, on 2026-09-14, and changed model again at an unchanged price on 2026-10-17.** Its figures are comparable to the previous v4-flash row as a line item on an invoice, but not as a measurement of the same product. Week-over-week deltas on that row should be read as a substitution, and a flat week on it does not mean the same model.

## Update Cadence and Changelog

This page is refreshed **weekly** from the same snapshot series that backs our pricing table, and every change lands below as a dated entry. Caching mechanics — write fees, TTLs, minimum lengths — are re-read from provider documentation monthly, since they change far more slowly than prices.

| Date | Change |
|---|---|
| 2026-12-14 | **Two rows repriced upward on dated schedules, one row left, and the crossover set held at thirty-two pairs with five of them changed.** Collected Monday 2026-12-14; this entry also carries the changes first observed on 2026-12-07, which this page did not collect. **GPT-5.6-sol** $4.00 / $0.40 → $5.00 / $0.50 (90%) as its promotion ended on 2026-11-30, giving $2.7500 / $1.4000 / $0.7250 at h = 50% / 80% / 95%, Claude Opus 5's figures. **Gemini 4 Argon and Carbon** $2.00 / $0.10 → $4.00 / $0.20 (95%) as scheduled on 2026-12-01, giving $2.1000 / $0.9600 / $0.3900, Claude Opus 5.5's figures; the row now shows **Gemini 4 Carbon**, because Google routes `gemini-4-argon` to `gemini-4-carbon` from 2026-12-15. Removed: **Gemini 2.5 Flash**, gone from Google's pricing page after its 2026-12-01 routing to Gemini 3.5 Flash-Lite. **GPT-6.3-astra** arrived on GPT-6.2-astra's $8.00 / $0.40 and is carried in the snapshot without a row. The table goes from 29 models to 28. Every other base and cache-read price holds. Crossovers, recomputed exhaustively over all 28 rows: moved — GPT-5.6-sol × Claude Fable 5.2 95.2% → 90.9% and GPT-5.6-sol × Claude Fable 5.1 97.6% → 95.2%; left — Grok 4.6 × GPT-5.6-sol (95.2%), Grok 4.3 × Gemini 4 Argon (88.2%) and Gemini 2.5 Flash × DeepSeek v4-pro (97.8%); new — Grok 4.6 × Gemini 4 Carbon at 87.0%, Grok 4.5 × Gemini 4 Carbon at 95.2% and GPT-5.6-sol × GPT-6.2-astra at 96.8%. The lowest (66.7%), second-lowest (74.1%) and the budget hinge (87.7%) are unchanged. Newly recorded caching term: from 2027-01-12 cache writes on all Gemini 4 models cost 1.25x the service tier's base input rate, with a default minimum 5-minute TTL for the 0.05x read discount and an advance opt-out, read from Google's pricing page on 2026-12-14 and 2026-12-17. Every changed row was re-read on the live pages on 2026-12-17. Other caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-12-07 | **Not collected.** This page skipped its weekly refresh; the changes that week (GPT-5.6-sol's promotion ending, Gemini 4 Argon and Carbon doubling, Gemini 2.5 Flash leaving) are folded into the 2026-12-14 entry above. From 2026-12-01 until this edition, the GPT-5.6-sol, Gemini 4 Argon and Gemini 2.5 Flash rows here showed prices that no longer applied. The miss is recorded rather than backfilled. |
| 2026-11-30 | **Not collected.** This page skipped its weekly refresh. No base or cache-read price on any of its 29 rows moved that week, so no figure in the 2026-11-23 table was wrong while the gap stood. The miss is recorded rather than backfilled. |
| 2026-11-23 | **Two rows arrived, and the crossover set went from twenty-three pairs to thirty-two.** Collected Monday 2026-11-23. Added: **GPT-6.2-astra** at $8.00 / $0.40 (95%), giving $4.2000 / $1.9200 / $0.7800 at h = 50% / 80% / 95%; **Gemini 4 Neon** at $3.00 / $0.15 (95%), giving $1.5750 / $0.7200 / $0.2925. **GPT-6.2-sol** arrived on GPT-6.1-sol's $2.00 / $0.10 and is carried in the snapshot without a row. The table goes from 27 models to 29. Every other base and cache-read price holds. Crossovers, recomputed exhaustively, nine new: **Grok 4.6 × Gemini 4 Neon at 74.1%**, now second-lowest; Grok 4.5 × Neon at 87.0%; Claude Sonnet 5, GPT-6-sol and GPT-5.6-terra × Neon at 95.2%; Grok 4.3 × Neon at 97.2%; GPT-6.2-astra × Claude Fable 5.1 at 93.0%; Claude Opus 5 × GPT-6.2-astra at 96.8%; Grok 4.6 × GPT-6.2-astra at 98.4%. The lowest, Grok 4.3 × Gemini 4 Hydrogen at 66.7%, is unchanged. Google's caching page lists a 4,096-token minimum for Gemini 4 Neon; other caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-11-17 | **One row arrived, and the lowest crossover fell from 87.0% to 66.7%.** Collected Tuesday 2026-11-17, one day after the Monday 2026-11-16 slot. Added: **Gemini 4 Hydrogen** at $1.50 / $0.075 (95%), giving $0.7875 / $0.3600 / $0.1463 at h = 50% / 80% / 95%. **Gemini 4 Carbon** arrived on Gemini 4 Argon's $2.00 / $0.10 to the cent and is carried in the snapshot without a row. The table goes from 26 models to 27. Every other base and cache-read price holds. Crossovers, recomputed exhaustively, go from twenty-one pairs to twenty-three: **Grok 4.3 × Gemini 4 Hydrogen at 66.7%**, now the lowest on the page, and Claude Haiku 4.5 × Gemini 4 Hydrogen at 95.2%. Hydrogen has no crossover with any $2.00 row, which it beats on both figures, or with GPT-6.1-terra, which beats it on both. Google's caching page, re-read for the Gemini 4 rows, lists a 4,096-token implicit-caching minimum and no explicit caching for Gemini 4 models; other caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-11-10 | **Three rows arrived, one left, and the crossover set went from eighteen pairs to twenty-one.** Collected Tuesday 2026-11-10; the 2026-11-02 and 2026-11-09 collections were missed and are left as gaps. Added: **Claude Fable 5.2** at $8.00 / $0.20 (97.5%), giving $4.1000 / $1.7600 / $0.5900 at h = 50% / 80% / 95%; **GPT-6.1-terra** at $1.00 / $0.05 (95%), giving $0.5250 / $0.2400 / $0.0975; **Mistral Large 4** at $0.70 / $0.07 (90%), giving $0.3850 / $0.1960 / $0.1015. Removed: **Mistral Medium 3.5**, absent from Mistral's new pricing page (mistral.ai/pricing/api now redirects to docs.mistral.ai/inference/pricing). The table goes from 24 models to 26. Every other base and cache-read price holds. Crossovers, recomputed exhaustively: four left with Medium 3.5, including the **83.3% Grok 4.3 × Mistral Medium 3.5** that was the lowest on the page, so the lowest is again **Grok 4.6 × Claude Opus 5.5 at 87.0%**. Seven are new: Claude Opus 5 × Fable 5.2 at 90.9%; Gemini 3.8 Flash and 3.6 Flash × GPT-6.1-terra at 90.9%; Mistral Large 4 × GPT-6.1-terra at 93.8%; Grok 4.6 × Fable 5.2 and GPT-5.6-sol × Fable 5.2 at 95.2%; Grok 4.5 × Fable 5.2 at 98.4%. No crossover exists between Fable 5.2 and Fable 5.1, GPT-6.1-terra and Claude Haiku 4.5 or Grok 4.3, or Mistral Large 4 and the Gemini 3.x Flash rows, because in each pair one row is cheaper on both figures. Gemini 2.5 Flash is deprecated with routing to Gemini 3.5 Flash-Lite from 2026-12-01; its figures are unchanged. Caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-10-26 | **Not collected.** This page skipped its weekly refresh. No base or cache-read price on any of its 24 rows moved that week, so no figure in the 2026-10-19 table was wrong while the gap stood. The one price change in the series that week, Mistral Large 4's sale ending, was on a model this page did not carry. The miss is recorded rather than backfilled. |
| 2026-10-19 | **No change to any figure; one row changed model.** Every base and cache-read price behind this table holds the value collected on 2026-10-14, so all four effective-price columns, every discount figure and the eighteen crossovers are unchanged because every input to the arithmetic is identical. The table stays at 24 models. On 2026-10-17 DeepSeek replaced the build behind `deepseek-flash` with **DeepSeek-V4.1-Flash-1017**, stating that pricing is unchanged, so the DeepSeek flash row keeps its $0.0104 at h = 95% and its 87.7% crossover against Flash-Lite, GPT-6-luna and Claude Haiku 5.5 while describing a different model. Collected Monday 2026-10-19, five days after the Wednesday 2026-10-14 collection. Caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-10-14 | **An existing row's cache read was halved, Mistral became computable, and the crossover set went from eleven pairs to eighteen.** Collected Wednesday 2026-10-14; the Monday 2026-10-12 slot was missed and is left as a gap. **Claude Sonnet 5.5's cache read fell from $0.20 to $0.10** (0.05x), giving it a row of its own at $1.0500 / $0.4800 / $0.1950 for h = 50% / 80% / 95% — the first base or cache-read change on an existing row here since 2026-08-24. Added: **Gemini 4 Argon** at $2.00 / $0.10, Google's first row below 0.1x, introductory through 2026-11-30; **Claude Haiku 5.5** at $0.10 / $0.01 for prompts up to 100,000 tokens ($0.50 / $0.05 above). Removed: **Gemini 3.7 Flash**, deprecated 2026-10-08 and routed by Google to Gemini 3.8 Flash. **Mistral Medium 3.5** is filled for the first time at $0.15 cache read (90%), from a per-model column this series had not captured before; that is a newly recorded price, not a changed one. The table goes from 22 models to 24. New crossovers, recomputed exhaustively: **Grok 4.3 × Mistral Medium 3.5 at 83.3%**, now the lowest on the page; Grok 4.3 × Claude Sonnet 5.5 and × Gemini 4 Argon at 88.2%; Mistral Medium 3.5 × GPT-6.1-sol, × Claude Sonnet 5.5 and × Gemini 4 Argon at 90.9%; and Claude Haiku 5.5 × DeepSeek flash at 87.7%. Claude Sonnet 5.5 now dominates Claude Sonnet 5 with no crossover, as GPT-6.1-sol dominates GPT-6-sol. Caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-10-05 | **One row arrived at an unchanged list price, and OpenAI left the flat 90%.** Every base and cache-read price already in this table holds the value collected on 2026-09-28, so no existing effective-price column, discount figure or crossover changed. The table goes from 21 models to 22. Added: **GPT-6.1-sol** at $2.00 base / $0.10 cache read — GPT-6-sol's list price with the cache read halved, a 95% discount on a 0.05x multiplier and the first OpenAI row off 0.1x — with effective prices of $1.0500 at h = 50%, $0.4800 at h = 80% and $0.1950 at h = 95%. **Claude Sonnet 5.5** also arrived, on Claude Sonnet 5's base and cache read to the cent, and is carried in the snapshot without a row here. The crossover set goes from ten pairs to eleven, recomputed exhaustively. New: **Grok 4.3 × GPT-6.1-sol at 88.2%**. GPT-6.1-sol has no crossover with the five other $2.00-base rows (GPT-6-sol, GPT-5.6-terra, Claude Sonnet 5, Grok 4.6, Grok 4.5) because it ties them at 0% and is cheaper at every hit rate above it. DeepSeek's page now states that its peak windows apply on weekdays only, with weekends and Chinese public holidays off-peak in full; recorded for the first time this week, with no effect on the off-peak figures used here. Caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-09-28 | **Three rows arrived, and the flagship band produced its first crossover inside the agent band.** Every base and cache-read price already in this table holds the value collected on 2026-09-21, so no existing effective-price column and no existing discount figure changed. The table goes from 18 models to 21. Added: **Claude Opus 5.5** at $4.00 base / $0.20 cache read — a 95% discount on a 0.05x multiplier, Anthropic's third multiplier alongside Fable 5.1's 0.025x and the 0.1x the rest of the line carries — with effective prices of $2.1000 at h = 50%, $0.9600 at h = 80% and $0.3900 at h = 95%. Added: **GPT-6-sol** at $2.00 / $0.20 and **GPT-6-luna** at $0.10 / $0.01, which land exactly on GPT-5.6-terra's and Gemini 2.5 Flash-Lite's figures, so each adds a row without adding a distinct curve. **Grok 4.7** also arrived, on Grok 4.6's base and cache read to the cent, and is carried in the snapshot without a row here. The crossover set goes from seven pairs to ten. New: **Grok 4.6 × Claude Opus 5.5 at 87.0%**, the lowest crossover on this page and the first flagship pair inside the range long-running agents operate in; **Grok 4.5 × Claude Opus 5.5 at 95.2%**; and **GPT-6-luna × DeepSeek flash at 87.7%**, inherited from Flash-Lite's identical figures. Claude Opus 5.5 has no crossover with Claude Opus 5, because it is cheaper on base and on cache read simultaneously — the first row this page has recorded as dominated inside a single vendor's catalogue. Caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-09-21 | **No change, and this time nothing arrived either.** Every base and cache-read price behind this table holds the value collected on 2026-09-14, so all four effective-price columns, all eighteen discount figures and the full crossover set are unchanged — not re-derived to the same answer, but unchanged because every input to the arithmetic is identical. The table stays at 18 models. Flash-Lite × DeepSeek remains at 87.7% and Claude Opus 5 × Claude Fable 5.1 at 95.2%. One caveat was added to the Limitations section rather than the table: Anthropic's tokenizer split means the Claude rows are not all denominated in the same unit of text, which leaves the discount percentages intact (they are ratios inside one model) but makes effective prices understate Claude 4.7-and-later rows against Sonnet 4.6 and earlier. Caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-09-14 | **Both ends of the table left the 90% consensus, and a crossover returned to the agent band.** DeepSeek retired v4-flash and now serves that name from `deepseek-flash` (build DeepSeek-V4.1-Flash) at $0.15 base / $0.003 cache read, a 98% discount — the row is a substitution, not a repricing, and its figures describe a different model than last week's. Effective prices on it fall to $0.0765 at h = 50%, $0.0324 at h = 80%, $0.0104 at h = 95%, which takes back the `h = 95%` lead from Gemini 2.5 Flash-Lite. **Flash-Lite × DeepSeek moved from 97.6% to 87.7%**, back inside the range where long-running agents operate, and **GPT-5.6-luna × DeepSeek (60.6%) vanished** because the new row beats luna on base and cache read at once. Added two rows missed in the 2026-09-07 collection, which this page skipped: **Claude Fable 5.1** ($10.00 / $0.25, a 97.5% discount — the first Anthropic row not on the flat 0.1x multiplier) and **Gemini 3.8 Flash** ($0.75 / $0.075), taking the table from 16 models to 18. Fable 5.1 opens four crossovers at the top of the price list, including **Claude Opus 5 × Claude Fable 5.1 at 95.2%**, where a $10.00 model becomes cheaper per effective input token than a $5.00 one. **Correction:** the 2026-08-24 entry stated that no crossover moved; Grok 4.6 × GPT-5.6-sol in fact fell from exactly 100% to 95.2% on that cut and was missed for three weeks. Crossovers are now computed exhaustively across all pairs rather than by inspecting expected movers. Caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-09-07 | **Not collected.** This page skipped its weekly refresh; the two models that arrived that week (Claude Fable 5.1, Gemini 3.8 Flash) were folded into the 2026-09-14 entry instead. No base or cache-read price moved at any of the six providers during that week, so no effective-price column in the 2026-09-01 table was wrong while the gap stood — but the table was two rows short of complete, and Fable 5.1's 97.5% discount was the largest single change to the discount picture since this page began. The miss is recorded rather than backfilled. |
| 2026-09-01 | **No change.** Every base and cache-read rate behind this table holds the value recorded on 2026-08-24, so all four effective-price columns and all sixteen discount figures are unchanged. This is the first collection in the series with no price move at any of the six providers. Collected Tuesday 2026-09-01; the 2026-08-31 Monday slot was missed and left as a gap rather than backfilled. The 2027-01-01 doubling on both Gemini Flash rows still stands and will move every Google Flash figure here when it lands. |
| 2026-08-24 | **GPT-5.6-sol cut to $4.00 base / $0.40 cache read** (from $5.00 / $0.50), lowering every effective column on that row by 20% — $2.2000 at h = 50%, $1.1200 at h = 80%, $0.5800 at h = 95%. The discount stays 90%, because OpenAI cut base and cache read by the same proportion, so the row moves down without changing shape. **No crossover moved**: sol sits in the flagship band where nothing it could cross is priced, and the three surviving crossovers are all between budget models. The `h = 95%` leader is still Gemini 2.5 Flash-Lite. OpenAI marks the new rate promotional through at least 2026-11-21, so this row now carries an expiry the others do not. No other price changed; the table stays at 16 models. Caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-08-17 | **The 83–85% crossover band disappeared.** DeepSeek raised v4-flash to $0.22 base / $0.007 cache read (from $0.14 / $0.0028) and v4-pro to $0.66 / $0.022 (from $0.435 / $0.003625), taking its discount from 98–99% to 96.7–96.8%. Google halved Gemini 3.6 Flash to $0.75 / $0.075. Of the five crossovers, three vanished — Grok 4.3 × Gemini 3.6 Flash (Gemini now wins on both axes) and both DeepSeek v4-pro pairs (pushed past a 100% hit rate) — and the surviving Flash-Lite × v4-flash moved from 84.7% to 97.6%. One is new: GPT-5.6-luna × DeepSeek v4-flash at 60.6%. The `h = 95%` leader changed hands from DeepSeek v4-flash to Gemini 2.5 Flash-Lite. Added Gemini 3.7 Flash and Grok 4.6; the table is now 16 models. Caching mechanics were not re-read and are unchanged from 2026-08-03. |
| 2026-08-03 | OpenAI cut GPT-5.6-luna to $0.20 base / $0.02 cache read (−80%) and GPT-5.6-terra to $2.00 / $0.20 (−20%). Both keep a 90% discount, so every effective column scaled without changing the discount picture. One crossover changed hands: Grok 4.5 x GPT-5.6-terra (90.9%) is gone and GPT-5.6-luna x DeepSeek v4-pro (93.5%) is new. The three crossovers inside the 83–85% band are untouched. Also corrected the crossover section, which described three pairs as the total when three was the count inside the band. |
| 2026-07-28 | Initial edition. 14 models, six providers. Records xAI's Grok 4.5 cache read moving $0.50 to $0.30 and OpenAI's 1.25x write charge on the GPT-5.6 family. |

## FAQ: LLM Cache Pricing 2026

### How much does prompt caching actually save in 2026?

The cached-read discount converged on 90% at OpenAI, Google, and most of Anthropic's line, and that consensus has been coming apart since September. Anthropic now runs three multipliers: 97.5% on Claude Fable 5.1, Fable 5.2 (since November 10) and their Mythos twins, 95% on Claude Opus 5.5 and, since October 14, Sonnet 5.5, and 90% on everything else in its line. OpenAI joined on October 5 with 95% on GPT-6.1-sol, and extended it to GPT-6.1-terra by November 10 and to GPT-6.2-astra and GPT-6.2-sol on November 23, and Google on October 14 with 95% on Gemini 4 Argon, extended to Gemini 4 Carbon and Hydrogen on November 17 and Gemini 4 Neon on November 23, both keeping 90% on their other rows. DeepSeek discounts 98% on `deepseek-flash`, Mistral 90% across its line, and xAI 75–85%.

That discount applies only to the cached share of a prompt, so your realized saving is roughly the hit rate times the discount. A 50% hit rate against a 90% discount is a 45% cut to input cost, not 90%.

### Do you pay to write to the cache?

At Anthropic, always: 1.25x base input for the 5-minute cache, 2x for the 1-hour. OpenAI introduced the same 1.25x charge with the GPT-5.6 family, having charged nothing on earlier models. Google levies no write fee today but bills storage at $1.00–$4.50 per 1M cached tokens per hour. That changes on January 12, 2027 for the Gemini 4 line: its pricing page states that cache writes on all Gemini 4 models will then cost 1.25x the service tier's base input rate, and that they can be opted out of in advance. xAI, DeepSeek, and Mistral publish no write price.

### Which LLM API is cheapest for a cache-heavy agent?

It depends on your hit rate again, which it did not four weeks ago. Gemini 2.5 Flash-Lite is cheapest from 0% through 87.7% — tied there by GPT-6-luna since September 28 and by Claude Haiku 5.5 since October 14, all on identical base and cache-read prices — and above 87.7% DeepSeek flash takes over, reaching $0.0104 per 1M effective input tokens at a 95% hit rate against the $0.0145 those three share. That crossover has now moved three times in six weeks — 84.7%, then 97.6% after DeepSeek's August 17 rise, then 87.7% once it retired v4-flash for a cheaper model on September 14 — so inherit no answer here without measuring your own hit rate first.

### Can a more expensive model be cheaper for a cache-heavy agent?

Yes, and since September 28, 2026 it happens at a hit rate agents actually reach. Claude Opus 5.5 costs $4.00 per 1M input tokens against Grok 4.6's $2.00, but discounts a cache read 95% where xAI discounts 75%. Above an 87.0% hit rate the $4.00 model is the cheaper one per effective input token.

Every earlier crossover of this kind sat at 95% or higher, which is a rate few workloads hold. This one does not require anything unusual, which is why the flagship comparison can no longer be done on base prices alone.

### Is a newer model at the same list price ever cheaper for cached work?

Yes, and there are now two such pairs. GPT-6.1-sol, from October 5, 2026, carries GPT-6-sol's $2.00 per 1M input tokens but bills a cache read at $0.10 instead of $0.20. Claude Sonnet 5.5 reached the same position against Claude Sonnet 5 on October 14, when its cache read was halved. At a 0% hit rate each pair costs exactly the same; at any higher hit rate the newer model is cheaper, reaching $0.1950 per 1M effective input tokens at 95% against $0.2900.

A list-price comparison shows no difference between the two rows at all. The saving appears only once you weight the cache-read column by your own hit rate, which is the calculation this page exists to do.

### Is prompt caching automatic or do I have to enable it?

OpenAI, Google, DeepSeek, and xAI cache automatically; Anthropic requires an explicit `cache_control` field. That difference now costs money: because GPT-5.6 caches automatically above 1,024 tokens and bills writes at 1.25x, a long prompt you never reuse may be billed above base rate unless you set `prompt_cache_options.mode` to `explicit`.

### Why can't I compare cache prices straight from provider pricing pages?

No two providers publish the same fields. Anthropic gives multipliers, DeepSeek an absolute cache-hit price, xAI and Mistral one cached-input column each, and Google a per-hour storage rate on top of a cache-read price. Mistral's per-model column entered this page only on October 14; before that, a headline −90% was all this series had recorded. Four of six publish no TTL. Normalizing those into one unit is the reason this page exists.

## Related Resources

- [LLM API Pricing 2026: Full Comparison Table (Weekly)](/posts/llm-api-pricing-2026/) — the base prices these effective rates are computed from
- [Best LLM 2026: Capability and Limits Compared](/posts/best-llm-2026/) — what you get for the token, once you know what the token costs
- [Best LLM Subscription 2026: What You Really Pay For](/posts/llm-subscription-guide-2026/) — the same hidden-cost problem on the consumer side of the bill
