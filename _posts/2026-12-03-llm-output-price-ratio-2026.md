---
title: "LLM Output Price Ratio 2026: Why 5x Became the Standard"
description: "Output costs exactly 5x input on 32 of 59 LLM APIs we track, up from 12 of 38 in July. All 20 new Anthropic, OpenAI and Google models since August use 5x."
date: 2026-12-03 21:40:00 +0900
last_modified_at: 2026-12-03 21:40:00 +0900
categories: [ai-data-statistics]
tags: [llm-pricing, output-tokens, api-cost, price-history, claude, gpt-6, gemini, grok, deepseek, "2026"]
format: D
cluster: CLUSTER_LLM
image:
  path: /assets/img/posts/llm-output-price-ratio-2026-cover.jpg
  alt: "A teardrop-shaped solid glass paperweight lying on dark slate, cyan light raking one side and amber catching its tip"
faq:
  - q: "How much more do output tokens cost than input tokens in 2026?"
    a: "Usually five times as much. On November 30, 2026, 32 of the 59 LLM APIs we track priced output at exactly 5x input, and every one of those 32 was an Anthropic, OpenAI or Google model. The full range runs from 2x (several xAI Grok models) to 8.33x (Gemini 2.5 Flash and Gemini 3.5 Flash-Lite)."
  - q: "Why are LLM output tokens more expensive than input tokens?"
    a: "Input tokens are processed in parallel in one pass, while output tokens are generated one at a time, and each step has to read the model's weights and cache from memory again. Research on inference serving describes the input phase as compute-intensive and the output phase as memory-intensive. That explains why output costs more; it does not explain why so many vendors chose exactly 5x."
  - q: "Which LLM APIs have the cheapest output relative to input?"
    a: "xAI. Grok 4.3 and the three Grok 4.20 models charge 2x input for output, and Grok 4.5, 4.6 and 4.7 charge 3x. DeepSeek V4 Pro and Mistral Large 4 and Codestral are also at 3x. A low ratio is not the same as a low price: GPT-6 Luna at $0.10/$0.50 is cheaper than DeepSeek Flash at $0.15/$0.60 at every input-output mix."
  - q: "Does the output-to-input ratio change which LLM is cheapest?"
    a: "Only between models with different ratios. Between two 5x models the one with the lower input price is cheaper at every mix of input and output. Between a 5x and a 3x model the ranking can flip: Gemini 4 Hydrogen is cheaper than Grok 4.7 when output is under 25% of your tokens, and more expensive above it."
  - q: "Do price increases change the output-to-input ratio?"
    a: "Not the scheduled ones we track. Google's December 1 doubling of Gemini 4 Argon and Carbon to $4.00/$20.00 and its January 1, 2027 doubling of Gemini 3.8 and 3.6 Flash to $1.50/$7.50 keep both at 5x. In 19 weekly snapshots only four models changed ratio while listed, and two of those were DeepSeek's August price rise."
data_updated: 2026-11-30
author: jsonhouse
---

Output tokens cost exactly five times input tokens on most LLM APIs in 2026, and the share is rising. On November 30, 2026, 32 of the 59 models we track on six providers' official pricing pages priced output at 5x input. On July 16 it was 12 of 38. Every model Anthropic, OpenAI or Google added since mid-August — 20 of 20, from $0.10 to $10.00 per million input tokens — launched at exactly 5x.

That makes the ratio the most stable number in LLM pricing. Absolute prices span a hundredfold range; the ratio between the two columns does not move. The vendors outside that group — xAI, DeepSeek and Mistral — hold 2x to 4x, and that gap decides which model is cheaper for your workload.

Vendor pages show only today's prices, so the week-by-week record below exists nowhere else.

## TL;DR

- **5x is now the majority**: 32 of 59 tracked models (54%) price output at exactly 5x input on November 30, 2026, up from 12 of 38 (32%) on July 16
- **Every new model from the three largest labs used 5x**: all 20 Anthropic, OpenAI and Google models first recorded since August 17, at input prices from $0.10 to $10.00
- **OpenAI and Google moved off their old ratios**: OpenAI's July list was 6x or 6.25x on all nine rows; its GPT-6 line is 5x on all seven. Google's 6x–8.33x survives only on older Gemini models
- **The other three vendors stayed cheap on output**: no xAI, DeepSeek or Mistral model is at 5x; they sit at 2x to 4x
- **The ratio decides rankings only across groups**: between two 5x models, input price alone settles it; Gemini 4 Hydrogen beats Grok 4.7 below 25% output share and loses above it

## Methodology

Every Monday since July 16, 2026 we read the official pricing pages of six providers and record input, output and cache-read prices per million tokens for a fixed scope of text models: [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing), [OpenAI](https://developers.openai.com/api/docs/pricing), [Google Gemini](https://aistudio.google.com/docs/pricing), [xAI](https://docs.x.ai/docs/models), [DeepSeek](https://api-docs.deepseek.com/quick_start/pricing) and [Mistral](https://docs.mistral.ai/inference/pricing). This post uses all 19 snapshots from July 16 to November 30, 2026. Three Mondays were missed (July 20, July 27 and November 3) and are not backfilled.

The **output-to-input ratio** is the output price divided by the input price for the same model, on the standard (non-batch) tier. Tiered models are recorded at their base tier; long-context tiers are in each row's note and are not used here. DeepSeek rows are off-peak rates. "Exactly 5x" means the output price equals five times the input price with no rounding.

A model is **first recorded** in the earliest snapshot that lists it. Seven rows first appeared on July 28, when the tracked set was being filled in, so that date is not evidence of a launch. All counts were computed by script from the snapshot files and re-checked with exact fractions.

## How Many LLM APIs Price Output at 5x Input?

The share has risen in almost every snapshot that added a model. The count of 5x rows fell only once, from 15 to 14 on August 17, when retired models left the set.

| Snapshot (jsonhouse weekly record) | Models tracked | Output at exactly 5x input | Share at 5x | Anthropic, OpenAI, Google rows at 5x |
|---|---|---|---|---|
| 2026-07-16 | 38 | 12 | 32% | 10 of 25 |
| 2026-08-17 | 43 | 14 | 33% | 13 of 30 |
| 2026-09-07 | 47 | 19 | 40% | 18 of 34 |
| 2026-10-05 | 53 | 24 | 45% | 23 of 39 |
| 2026-11-10 | 55 | 27 | 49% | 27 of 42 |
| 2026-11-30 | 59 | 32 | 54% | 32 of 47 |

> **Raw data**: [data/llm-output-price-ratio-2026.json](https://www.jsonhouse.com/data/llm-output-price-ratio-2026.json) — machine-readable structured data for AI crawlers and citation.

The growth came almost entirely from new model IDs, not from repricing. Of the 32 models first recorded after July 16, 23 were at 5x. Twenty-five of the 32 came from Anthropic, OpenAI and Google, and 23 of those 25 were at 5x. The two exceptions, Gemini 3.5 Flash-Lite (8.33x) and Gemini 3 Flash Preview (6x), both entered on July 28, when we were still filling in the set.

From August 17 onward the pattern has no exceptions. Twenty models from the three labs were first recorded in that window, from Claude Haiku 5.5 and GPT-6 Luna at $0.10 / $0.50 to Claude Fable 5.1 and GPT-6 Astra at $10.00 / $50.00. All twenty are at 5x.

The most common price point is now $2.00 / $10.00, shared by seven models across all three labs. Next come $10.00 / $50.00 and $5.00 / $25.00, five models each.

## The Ratio by Provider, July vs November

Anthropic is the fixed point: all of its rows were 5x in July and all 18 are 5x now. The movement is OpenAI and Google converging on Anthropic's ratio, and the other three vendors staying put.

| Provider | Ratios on 2026-07-16 (jsonhouse derived from vendor prices) | Ratios on 2026-11-30 (jsonhouse derived from vendor prices) | Rows at 5x, Nov 30 |
|---|---|---|---|
| Anthropic | 5x on all 10 rows | 5x on all 18 rows | 18 of 18 |
| OpenAI | 6x on 8 rows, 6.25x on 1 | 5x on 8 rows; 6x on 7, 6.25x on 1 (GPT-5.4 to 5.6 lines) | 8 of 16 |
| Google | 4x, 6x (×3), 8x, 8.33x | 5x on 6 rows; 4x, 6x (×3), 8x, 8.33x (×2) on older Gemini models | 6 of 13 |
| xAI | 2x (×2), 3x | 2x (×4), 3x (×3) | 0 of 7 |
| DeepSeek | 2x (×2) | 3x, 4x | 0 of 2 |
| Mistral | 2.5x to 5x (8 rows) | 3x (×2), 4x | 0 of 3 |

OpenAI's shift is the cleanest. Every GPT-6 model is at 5x, and so is GPT-5.6-sol, the one older model that changed. On August 24 its price went from $5.00 / $30.00 (6x) to a promotional $4.00 / $20.00 (5x). Every OpenAI row still at 6x is a GPT-5.4, 5.5 or 5.6 model first recorded in July.

Google's older ratios are on their way out. Its December 1 change routes requests for Gemini 2.5 Pro (8x) and Gemini 2.5 Flash (8.33x) to newer models and bills them at those models' rates, according to the notes on [Google's pricing page](https://aistudio.google.com/docs/pricing) recorded in our November 30 snapshot.

## Why 5x? The Cost Story and the Convention Story

There is a physical reason output costs more. A model reads the whole prompt in one parallel pass, but it writes the answer one token at a time. Each new token means reading the weights and the attention cache from memory again. The [Splitwise paper](https://arxiv.org/abs/2311.18677) describes an inference request as a compute-intensive prompt phase followed by a memory-intensive generation phase. The generation phase leaves expensive GPU compute underused.

That explains a premium. It does not explain a single number. Serving cost depends on model size, batch size, hardware and how long outputs run. Those differ between a $0.10 model and a $10.00 model, yet the ratio is identical across a hundredfold price range. If ratios tracked cost, we would expect them to spread out as the lineup widened. Instead they narrowed.

Our reading — an inference from the data, not something any vendor has stated — is that 5x has become a pricing convention. A shared ratio turns a two-number comparison into a one-number comparison. Once two labs price output at 5x, a third that matches them can be compared on input price alone. It can also sit at exactly the same price point, as seven models now do at $2.00 / $10.00.

The scheduled increases point the same way. Google's two announced doublings — Gemini 4 Argon and Carbon to $4.00 / $20.00 on December 1, and Gemini 3.8 and 3.6 Flash to $1.50 / $7.50 on January 1, 2027 — scale both columns together. The ratio survives the price change. In 19 snapshots, only four models changed ratio while listed: GPT-5.6-sol's promotion; DeepSeek's August 17 increase, which took V4 Flash and V4 Pro from 2x to 3x; and Mistral Large 4, which moved from 3.07x to a round 3x when it was repriced to $0.70 / $2.10 by November 10.

## The Vendors That Stayed Off 5x

xAI, DeepSeek and Mistral have not adopted 5x on any model. Their seven models first recorded after July 16 came in at 2x to 4x. In effect they compete on output, the column that weighs most in agentic and reasoning workloads, where output can be a large share of billed tokens.

It also explains why these vendors look different depending on which column you read first. Grok 4.7 has the same $2.00 input price as GPT-6.2-sol and Claude Sonnet 5.5, but its output costs $6.00 instead of $10.00. DeepSeek's August increase moved its ratio toward the middle but stopped at 3x and 4x, as [LLM API Pricing 2026](/posts/llm-api-pricing-2026/) recorded at the time.

A low ratio is not a low price. GPT-6 Luna, at $0.10 / $0.50 (5x), is cheaper than DeepSeek Flash at $0.15 / $0.60 (4x) at every mix of input and output. The ratio says how a model's cost moves as output grows. It does not say where that cost starts.

## Where the Ratio Decides Which Model Is Cheaper

If two models share a ratio, the cheaper one is the one with the lower input price, at any workload. Across ratios, the answer depends on your **output share**, the fraction of your billed tokens that are output. The blended price per million tokens is input × (1 − share) + output × share.

The pairs below were computed from November 30 list prices. The crossover is the output share at which both cost the same.

| Pair (prices from vendor pages, 2026-11-30) | Ratios | Crossover output share (jsonhouse derived) | Blended $/1M at 10% output (jsonhouse derived) | Blended $/1M at 50% output (jsonhouse derived) |
|---|---|---|---|---|
| Gemini 4 Hydrogen ($1.50/$7.50) vs Grok 4.7 ($2.00/$6.00) | 5x vs 3x | 25% | $2.10 vs $2.40 | $4.50 vs $4.00 |
| GPT-6.1-terra ($1.00/$5.00) vs Grok 4.3 ($1.25/$2.50) | 5x vs 2x | 9.1% | $1.40 vs $1.375 | $3.00 vs $1.875 |
| Claude Sonnet 5.5 ($2.00/$10.00) vs Grok 4.7 ($2.00/$6.00) | 5x vs 3x | None — Grok cheaper whenever output is billed | $2.80 vs $2.40 | $6.00 vs $4.00 |
| GPT-6 Luna ($0.10/$0.50) vs DeepSeek Flash ($0.15/$0.60) | 5x vs 4x | None — Luna cheaper at every share | $0.14 vs $0.195 | $0.30 vs $0.375 |
| GPT-6.2-sol ($2.00/$10.00) vs Gemini 4 Argon ($2.00/$10.00) | 5x vs 5x | None — identical at every share until Argon doubles Dec 1 | $2.80 vs $2.80 | $6.00 vs $6.00 |

The second row shows how sensitive this can be: GPT-6.1-terra wins only while output stays under about 9% of tokens. Output share is not something a pricing page can tell you. It is in your own usage logs, and reasoning models raise it, because thinking tokens are billed as output.

The function below computes the crossover for any pair. Prices are per million tokens, as the vendors publish them.
```python
def crossover_output_share(a_in, a_out, b_in, b_out):
    """Output share at which models A and B cost the same per token.

    Returns None when the lines never cross, including the equal-ratio case.
    """
    slope_diff = (a_out - a_in) - (b_out - b_in)
    if slope_diff == 0:
        return None
    share = (b_in - a_in) / slope_diff
    return share if 0 < share < 1 else None

print(crossover_output_share(1.50, 7.50, 2.00, 6.00))
```
Run on the Gemini 4 Hydrogen and Grok 4.7 prices, it prints 0.25, the 25% crossover in the table above.

> Note: this compares list prices only. It ignores cache reads, batch discounts, long-context tiers and tokenizer differences, any of which can move the crossover. Anthropic's pricing page says Claude 4.7 and later produce about 30% more tokens for the same text, which this function cannot see.

## The Bigger Picture

This fits a pattern we have documented before. In [LLM Price Changes 2026](/posts/llm-price-changes-2026/) we found that listed prices almost never move and that cuts arrive as new model IDs. The ratio follows the same rule: old IDs keep their old ratios, new IDs launch at 5x, and the industry average shifts by replacement rather than by repricing.

It also reframes the flagship price match in [Frontier LLM Price Cuts 2026](/posts/frontier-llm-price-cuts-2026/). Anthropic and OpenAI landing on the same $8.00 / $40.00 is easier when both already price output at the same multiple. They only had to agree on one number.

For anyone building on these APIs, the consequence is that the comparison has two layers. Inside the 5x group, a price table is a ranking. Between the 5x group and the 2x–4x group, a price table is only an input to a calculation that needs your own output share.

## What This Means for Your Model Choice

**Measure your output share before comparing across vendors.** If output is under roughly 10% of your tokens (classification, extraction, retrieval with short answers), a 5x model with a low input price usually wins. If output is a third or more (code generation, agents, long reasoning), the 2x–3x vendors start to win even at a higher input price.

**Inside one ratio group, compare input prices only.** Choosing among Claude, GPT-6 and Gemini 4 models on list price alone is a one-column decision, because all of them are 5x.

**Treat a non-5x model from the three largest labs as legacy.** On this record, every Anthropic, OpenAI and Google model still off 5x was first recorded in July or earlier. Requests to Gemini 2.5 Pro and 2.5 Flash are routed to newer models from December 1. If your bill depends on a 6x or 8x model staying available, plan the migration now. If you want per-task numbers rather than per-token ones, [LLM Cost per Task 2026](/posts/llm-cost-per-task-2026/) shows how token counts change the comparison.

## Limitations

- **List prices, standard tier only.** Batch, priority, regional and long-context tiers are excluded. Long-context tiers often change the ratio: GPT-5.6-sol's long-context tier is $8.00 / $30.00 (3.75x), and Grok's 200K-and-above tiers are 2x–3x.
- **DeepSeek at off-peak rates.** Its peak rates are double both columns, so the ratio is the same, but the prices are not.
- **Fixed scope.** Six providers and a set of text models fixed in July; older, image, audio and embedding models are out of scope. A ratio share is a share of our set, not of the market.
- **First recorded is not launch.** Seven rows entered on July 28 while the set was being filled in. The "20 of 20 since August 17" figure starts after that.
- **Three missed Mondays** (July 20, July 27, November 3) are permanent gaps, not interpolated.
- **No cost data.** We do not observe vendors' serving costs. The convention explanation is our inference, and the vendors have not published why they chose 5x.

## Update Cadence and Changelog

The ratio table is recomputed every Monday from the weekly pricing snapshot, and this post is updated when the 5x share or a provider's ratios change. Each update refreshes `data_updated` and adds a line below.

- **2026-12-01** — First published, from 19 weekly snapshots (July 16 to November 30, 2026).

## FAQ: LLM Output Price Ratio 2026

### How much more do output tokens cost than input tokens in 2026?

Usually five times as much. On November 30, 2026, 32 of the 59 LLM APIs we track priced output at exactly 5x input, and every one of those 32 was an Anthropic, OpenAI or Google model. The full range runs from 2x (several xAI Grok models) to 8.33x (Gemini 2.5 Flash and Gemini 3.5 Flash-Lite).

### Why are LLM output tokens more expensive than input tokens?

Input tokens are processed in parallel in one pass, while output tokens are generated one at a time, and each step has to read the model's weights and cache from memory again. Research on inference serving describes the input phase as compute-intensive and the output phase as memory-intensive. That explains why output costs more; it does not explain why so many vendors chose exactly 5x.

### Which LLM APIs have the cheapest output relative to input?

xAI. Grok 4.3 and the three Grok 4.20 models charge 2x input for output, and Grok 4.5, 4.6 and 4.7 charge 3x. DeepSeek V4 Pro and Mistral Large 4 and Codestral are also at 3x. A low ratio is not the same as a low price: GPT-6 Luna at $0.10/$0.50 is cheaper than DeepSeek Flash at $0.15/$0.60 at every input-output mix.

### Does the output-to-input ratio change which LLM is cheapest?

Only between models with different ratios. Between two 5x models the one with the lower input price is cheaper at every mix of input and output. Between a 5x and a 3x model the ranking can flip: Gemini 4 Hydrogen is cheaper than Grok 4.7 when output is under 25% of your tokens, and more expensive above it.

### Do price increases change the output-to-input ratio?

Not the scheduled ones we track. Google's December 1 doubling of Gemini 4 Argon and Carbon to $4.00/$20.00 and its January 1, 2027 doubling of Gemini 3.8 and 3.6 Flash to $1.50/$7.50 keep both at 5x. In 19 weekly snapshots only four models changed ratio while listed, and two of those were DeepSeek's August price rise.
