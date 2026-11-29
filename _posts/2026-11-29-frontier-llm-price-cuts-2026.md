---
title: "Frontier LLM Price Cuts 2026: Why Both Labs Chose $8/$40"
description: "Anthropic and OpenAI cut flagship API prices to the same $8/$40 eight days apart, while Google doubles Gemini 4 Carbon on Dec 1. Why the list prices converged."
date: 2026-11-29 09:00:00 +0900
last_modified_at: 2026-11-29 09:00:00 +0900
categories: [ai-models-intelligence]
tags: [llm-pricing, api-cost, claude-fable, gpt-6, gemini-4, prompt-caching, "2026"]
format: A
cluster: CLUSTER_LLM
image:
  path: /assets/img/posts/frontier-llm-price-cuts-2026-cover.jpg
  alt: "A polished steel tuning fork standing upright on a dark slate ledge, lit in cool cyan against a misty navy background"
faq:
  - q: "How much do Claude Fable 5.2 and GPT-6.2 Astra cost in 2026?"
    a: "Both list at $8 per million input tokens and $40 per million output tokens on the standard API tier, as of November 26, 2026. Cache reads differ: $0.20 per million for Fable 5.2 and $0.40 per million for GPT-6.2 Astra."
  - q: "Why did Anthropic and OpenAI cut flagship prices by 20% in November 2026?"
    a: "Neither company gave a reason. Anthropic's announcement states the new price and OpenAI's states the percentage. Our reading is price matching: both flagships launched at $10/$50 in the same week of September, and both moved to $8/$40 within eight days in November."
  - q: "Is Gemini 4 getting more expensive in December 2026?"
    a: "Yes for two models. Google's pricing page lists Gemini 4 Carbon and Gemini 4 Argon at $2/$10 through November 30, 2026, and $4/$20 from December 1. Gemini 4 Neon ($3/$15) and Gemini 4 Hydrogen ($1.50/$7.50) show no dated change."
  - q: "Did the old Claude Fable 5.1 and GPT-6 Astra get cheaper too?"
    a: "No. In our November 23, 2026 snapshot, Claude Fable 5.1 and GPT-6 Astra were still listed at $10/$50. The lower price applies only to the new model IDs, so a team has to migrate to get it."
  - q: "Which frontier model is cheapest for cache-heavy agent workloads?"
    a: "Among the two $8/$40 flagships, Claude Fable 5.2, because its cache read is $0.20 versus $0.40 for GPT-6.2 Astra. In our worked example of 100K cached tokens, 5K fresh input and 2K output, that is $0.14 versus $0.16 per request, cache-write costs excluded."
data_updated: 2026-11-26
author: jsonhouse
---

Anthropic and OpenAI now charge exactly the same list price for their flagship models: $8 per million input tokens and $40 per million output tokens. Anthropic set that price for Claude Fable 5.2 on November 9, 2026; OpenAI set it for GPT-6.2 Astra eight days later. Both were 20% cuts from the same $10/$50 their predecessors had launched at, in the same week of September. Google, meanwhile, will double Gemini 4 Carbon and Argon to $4/$20 on December 1.

Neither Anthropic nor OpenAI said why it cut. This post reads the moves against 18 weeks of our own pricing snapshots and argues that frontier list prices are converging because they have become a reference point, while the real competition has moved to cache pricing and tokens per task.

## TL;DR

- **Same price, eight days apart**: Claude Fable 5.2 (Nov 9) and GPT-6.2 Astra (week of Nov 17) both list at $8/$40, each 20% below a $10/$50 predecessor
- **Second time in a row**: Fable 5.1 and GPT-6 Astra both first appeared in our September 7 snapshot at an identical $10/$50
- **The old IDs kept the old price**: Fable 5.1 and GPT-6 Astra were still $10/$50 on November 23 — the cut is a migration incentive, not a discount
- **Cache reads split the pair**: $0.20 for Fable 5.2 versus $0.40 for GPT-6.2 Astra, so the cheaper flagship depends on how much of your input is cached
- **Google moves the other way**: Gemini 4 Carbon and Argon end their introductory $2/$10 on November 30 and become $4/$20 — still half the frontier pair's list price

## What Changed in November: The Frontier Price Table

Three vendors repriced their top tiers inside three weeks. The table records the current standard-tier list price of each flagship and its predecessor, read from the vendors' own pages. Anthropic states the Fable 5.2 price on its [Claude Fable product page](https://www.anthropic.com/claude/fable); OpenAI states the Astra price and the 20% figure in its [GPT-6.2 Astra and Sol announcement](https://openai.com/index/introducing-gpt-6-2-astra-sol); Google's dated schedule is on the [Gemini API pricing page](https://aistudio.google.com/docs/pricing).

| Model (vendor) | Announced or first listed | Input $/1M (vendor) | Output $/1M (vendor) | Cache read $/1M (vendor) | Change vs predecessor (jsonhouse derived) |
|---|---|---|---|---|---|
| Claude Fable 5.2 (Anthropic) | 2026-11-09 | $8.00 | $40.00 | $0.20 | −20% input/output, −20% cache read vs Fable 5.1 |
| Claude Fable 5.1 (Anthropic) | first listed 2026-09-07 | $10.00 | $50.00 | $0.25 | — still listed at this price |
| GPT-6.2 Astra (OpenAI) | week of 2026-11-17 | $8.00 | $40.00 | $0.40 | −20% input/output, −60% cache read vs GPT-6 Astra |
| GPT-6 Astra (OpenAI) | first listed 2026-09-07 | $10.00 | $50.00 | $1.00 | — still listed at this price |
| Gemini 4 Carbon (Google) | first listed 2026-11-17 | $2.00 → $4.00 on Dec 1 | $10.00 → $20.00 on Dec 1 | $0.10 → $0.20 on Dec 1 | +100% when the introductory rate ends |
| Gemini 4 Neon (Google) | 2026-11-18 | $3.00 | $15.00 | $0.15 | new tier, no dated change shown |

> **Raw data**: [data/frontier-llm-price-cuts-2026.json](https://www.jsonhouse.com/data/frontier-llm-price-cuts-2026.json) — machine-readable structured data for AI crawlers and citation.

Two details matter more than the headline numbers. Anthropic's 20% cut is uniform: input, output and cache read all fell by the same fraction. OpenAI's is not — list prices fell 20%, but its announcement puts the cached-input discount at 60%, from $1.00 to $0.40. Even so, Astra's cache read is still twice Fable's.

Google's Gemini 4 Carbon is the tier its [Gemini 4 Neon announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) positions for the hardest long-horizon work, with Neon balancing depth and efficiency below it. After December 1, Carbon's $4/$20 will be exactly half of the $8/$40 frontier pair.

## Why Did Two Labs Land on the Same Price?

The coincidence is not one data point but two. In our September 7 snapshot, Claude Fable 5.1 and GPT-6 Astra appeared for the first time, both at $10/$50. In November, their successors moved to $8/$40 within eight days of each other. Two identical price points at two consecutive launches are hard to read as chance.

Neither vendor explains the move. Anthropic's announcement gives the new price and a speed claim — outputs up to 30% faster than Fable 5.1 — but no reason for the cut. OpenAI states the percentage and a token-efficiency claim. The paragraphs below are therefore our interpretation, labeled as such, built on what the snapshots show.

### Our reading: the list price is a reference point, not a margin decision

At the frontier tier, buyers compare two names. When one lab sets a price, the other faces a simple choice: match it and keep the argument on capability, or undercut it and invite a price war that the rival can answer within days. Matching looks like the cheaper move. Anthropic moved first; OpenAI matched to the dollar.

Matching also explains why the cut was 20% and not deeper. A deeper cut would have invited a response. Landing on the same number neutralizes price as a reason to switch, which is exactly what a vendor competing on benchmarks wants. We cannot observe either lab's costs, so this is an inference about strategy, not a claim about margins.

### Our reading: cutting by new ID protects the installed base

The old models did not get cheaper. In our [November 23 analysis of 18 weekly snapshots](/posts/llm-price-changes-2026/), every input or output list-price cut since August 24 arrived as a new model ID, and these two cuts follow the same rule. Fable 5.1 and GPT-6 Astra were still listed at $10/$50 on November 23.

That structure lets a vendor show a falling price while customers who do not migrate keep paying the old rate. Migration has a cost — prompt re-tuning, evaluation runs, regression checks — so a share of traffic stays on the old ID. Again, this is our interpretation of the pattern; neither vendor has published how much traffic remains on predecessors.

### Our reading: competition moved below the list price

Once list prices match, the levers that still differ become the real price. OpenAI's announcement leans on one: it says GPT-6.2 Astra scored 6.2 points higher than GPT-6 Astra on its internal GDPval v2 benchmark while using 22% fewer output tokens. That is a vendor-reported number on a vendor benchmark, but it is a claim about cost per task, not price per token.

Anthropic's lever is the cache. Its cache read is 0.025 times base input; OpenAI's is 0.05 times. For agents that resend long contexts on every turn, that ratio can matter more than the list price. Both levers are invisible in a headline that says "$8/$40."

## The Cache Column Decides Which $8/$40 Is Cheaper

To show how far identical list prices can diverge, here is one illustrative agent turn: 100K cached input tokens, 5K fresh input tokens and 2K output tokens. This is a hypothetical workload we chose, not a measurement. Cache-write charges are excluded because the vendors price cache writes on different durations.

| Model | Cached 100K (jsonhouse derived) | Fresh 5K input (jsonhouse derived) | 2K output (jsonhouse derived) | Cost per turn (jsonhouse derived) |
|---|---|---|---|---|
| Claude Fable 5.1 | $0.025 | $0.050 | $0.100 | $0.175 |
| Claude Fable 5.2 | $0.020 | $0.040 | $0.080 | $0.140 |
| GPT-6 Astra | $0.100 | $0.050 | $0.100 | $0.250 |
| GPT-6.2 Astra | $0.040 | $0.040 | $0.080 | $0.160 |
| Gemini 4 Carbon from Dec 1 | $0.020 | $0.020 | $0.040 | $0.080 |
| Gemini 4 Neon | $0.015 | $0.015 | $0.030 | $0.060 |

On this cache-heavy turn, OpenAI's effective cut is 36% ($0.25 to $0.16), larger than the 20% headline, because its cache discount was deeper. Anthropic's is exactly 20%. Fable 5.2 still ends cheaper per turn, by 12.5%.

The comparison is per token, and tokens are not interchangeable across vendors. Anthropic's pricing page says its Claude 4.7-and-later tokenizer produces roughly 30% more tokens for the same text than its older one. That statement compares Anthropic's tokenizers with each other. No vendor publishes a token-count ratio against a competitor's tokenizer, so a per-text cross-vendor comparison is not possible from published data.

## Why Google Is Going the Other Way

Google's December 1 change is not a price hike in the usual sense. Its pricing page labels the $2/$10 rate for Gemini 4 Carbon and Argon as running "through November 30, 2026", with $4/$20 from December 1 — a scheduled end to introductory pricing that was published in advance, not a reaction to the November cuts.

Our reading is that Google is playing a different game from the frontier pair. Its Neon announcement sells cost per task, not list price: Google says Neon costs 32% less per task than Carbon on the Artificial Analysis Intelligence Index, and 50% to 80% less than top competing frontier models on two other evaluations. Those are vendor-reported figures, but the framing is the point.

Introductory pricing buys adoption during the window when developers are choosing a default. Doubling afterwards still leaves Carbon at half the frontier pair's list price, so Google can restore margin without losing its price position. Whether usage holds after December 1 is something only Google can observe; it has not published adoption numbers.

## The Bigger Picture: A Price Floor Set by Capital, Not Cost

These moves sit inside the economics we tracked in [the LLM price war balance sheet](/posts/llm-price-war-balance-sheet-2026/): vendors spending heavily on compute need revenue per customer to rise even while per-token prices fall. Matching at $8/$40 and cutting only through new IDs are both ways to lower the visible price without lowering the price most existing traffic pays.

It also confirms that per-token list prices are a weak guide to spend. Our [cost-per-task analysis](/posts/llm-cost-per-task-2026/) argued that tokens consumed per task vary enough to reverse a price ranking, and November's announcements show the vendors themselves now compete on that axis — OpenAI with fewer output tokens, Google with cost per task, Anthropic with a cheaper cache.

## What This Means If You Pay for Frontier Tokens

First, migrate rather than wait. The predecessors kept their prices, and nothing in 18 weeks of snapshots suggests old IDs get cut later. If you run Fable 5.1 or GPT-6 Astra in production, the 20% saving exists only on the new ID, so the decision is whether it covers your evaluation cost.

Second, price your own workload, not the list. Count what share of your input tokens are cache hits and plug it into the per-turn calculation above. Every cached input token costs half as much on Fable 5.2 as on GPT-6.2 Astra, so the gap grows in step with your cache-hit share; for short, uncached prompts the two are the same price per token.

Third, if you use Gemini 4 Carbon or Argon, budget for December 1 now. The same traffic costs twice as much from that date, including batch, flex and priority tiers. Neon at $3/$15 has no dated change and is the obvious tier to test before the switch. For current figures across all tracked models, our [weekly LLM API pricing table](/posts/llm-api-pricing-2026/) is updated every Monday.

## FAQ: Frontier LLM Price Cuts 2026

### How much do Claude Fable 5.2 and GPT-6.2 Astra cost in 2026?

Both list at $8 per million input tokens and $40 per million output tokens on the standard API tier, as of November 26, 2026. Cache reads differ: $0.20 per million for Fable 5.2 and $0.40 per million for GPT-6.2 Astra.

### Why did Anthropic and OpenAI cut flagship prices by 20% in November 2026?

Neither company gave a reason. Anthropic's announcement states the new price and OpenAI's states the percentage. Our reading is price matching: both flagships launched at $10/$50 in the same week of September, and both moved to $8/$40 within eight days in November.

### Is Gemini 4 getting more expensive in December 2026?

Yes for two models. Google's pricing page lists Gemini 4 Carbon and Gemini 4 Argon at $2/$10 through November 30, 2026, and $4/$20 from December 1. Gemini 4 Neon ($3/$15) and Gemini 4 Hydrogen ($1.50/$7.50) show no dated change.

### Did the old Claude Fable 5.1 and GPT-6 Astra get cheaper too?

No. In our November 23, 2026 snapshot, Claude Fable 5.1 and GPT-6 Astra were still listed at $10/$50. The lower price applies only to the new model IDs, so a team has to migrate to get it.

### Which frontier model is cheapest for cache-heavy agent workloads?

Among the two $8/$40 flagships, Claude Fable 5.2, because its cache read is $0.20 versus $0.40 for GPT-6.2 Astra. In our worked example of 100K cached tokens, 5K fresh input and 2K output, that is $0.14 versus $0.16 per request, cache-write costs excluded.

## Methodology and Limitations

Prices come from two sources. The predecessor prices, first-listed dates and the "still listed" status come from our weekly snapshots in `_data/pricing_history/`, collected every Monday from each vendor's pricing page; the latest used here is November 23, 2026. The new-model prices, percentages and vendor claims were re-read from the vendor pages linked above on November 26, 2026.

OpenAI's announcement page carries no publication date. GPT-6.2 Astra was absent from our November 17 snapshot and present on November 23; press coverage dates the launch to November 17, so we write "week of November 17." The two snapshots agree with that date: our November 17 snapshot read OpenAI's pricing page at 00:47 UTC, which is still the afternoon of November 16 in California. "Eight days apart" counts from the reported November 17 launch. Gemini 4 Carbon's first-listed date is from our snapshot; Google's deprecations page gives a November 10 release.

All benchmark and efficiency figures — OpenAI's 22% fewer output tokens on GDPval v2, Anthropic's 30% faster outputs, Google's 32% lower cost per task — are vendor-reported and were not reproduced by us. The per-turn cost table is arithmetic on list prices for a workload we chose; it excludes cache writes, long-context tiers, regional multipliers and batch discounts. The interpretations in the "Our reading" sections are ours; no vendor stated these motives.

This analysis is not updated on a schedule. The underlying prices are re-checked in every Monday snapshot, and the [LLM API pricing table](/posts/llm-api-pricing-2026/) carries the current figures.

| Date | Change |
|---|---|
| 2026-11-29 | Initial edition. Vendor pages re-read 2026-11-26; snapshots through 2026-11-23. |
