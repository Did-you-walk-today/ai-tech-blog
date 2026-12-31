---
title: "LLM Long-Context Pricing 2026: Who Charges Past 200K"
description: "23 of 60 LLM APIs we track charge more once a prompt passes 100K, 200K or 272K tokens. Thresholds, multipliers and the cost of one 300K-token request."
date: 2026-12-31 09:00:00 +0900
last_modified_at: 2026-12-31 09:00:00 +0900
categories: [ai-data-statistics]
tags: [llm-pricing, long-context, context-window, api-cost, price-history, claude, gpt-6, gemini, grok, "2026"]
format: D
cluster: CLUSTER_LLM
image:
  path: /assets/img/posts/llm-long-context-pricing-2026-cover.jpg
  alt: "A solid glass rod with a gentle bend resting on dark slate, glowing amber inside while cyan light falls across the stone"
faq:
  - q: "Which LLM APIs charge more for long prompts in 2026?"
    a: "OpenAI and xAI. On December 28, 2026, 15 of the 17 OpenAI models we track and all 7 xAI models listed a higher price tier for long prompts. Anthropic charges a long-prompt rate only on Claude Haiku 5.5, and Google only on the older Gemini 3.1 Pro Preview."
  - q: "At what prompt length does long-context pricing start?"
    a: "It depends on the vendor. OpenAI's long-context tier starts above 272K input tokens, xAI's at 200K and above, Google's Gemini 3.1 Pro Preview above 200K, and Claude Haiku 5.5 above 100,000 tokens. Anthropic's pricing page says its other Claude 4.6-and-later models include the full 1M window at standard pricing."
  - q: "How much more does a long-context request cost?"
    a: "OpenAI doubles input and cache-read prices and raises output 1.5x. xAI doubles all three. Claude Haiku 5.5 multiplies all of them by 5. For a request with 300K input and 10K output tokens, that makes GPT-6.2-sol $1.35 against $0.70 for Claude Sonnet 5.6, although both list at $2.00/$10.00."
  - q: "Does prompt caching avoid the long-context surcharge?"
    a: "No. Anthropic's pricing page says prompt length on Claude Haiku 5.5 counts cache reads and writes, and OpenAI's says its 272,000-token limit includes cached input. Past the threshold, OpenAI and xAI also bill cached tokens at a separate cache-read price that is twice the short-context one."
  - q: "Is Gemini long-context pricing tiered in 2026?"
    a: "Only on one older model. Gemini 3.1 Pro Preview costs $4.00/$18.00 above 200K tokens instead of $2.00/$12.00. Gemini Carbon, Neon, Hydrogen and Helium show no 200K split, and Gemini 2.5 Pro, which had one, was gone from the pricing page in our December 7, 2026 snapshot."
data_updated: 2026-12-28
author: jsonhouse
---

Long-context pricing in 2026 depends on whose API you call. On December 28, 2026, 23 of the 60 LLM API models we track on six providers' official pricing pages charge a higher rate once a prompt reaches a fixed length: past 272K input tokens at OpenAI, from 200K at xAI, past 100K on Claude Haiku 5.5. On July 16 it was 5 of 38.

The split is now by vendor, not by model size. Every OpenAI and xAI model added since July carries a long-context tier. Anthropic's other Claude 4.6-and-later models and Google's four newest models (Gemini Carbon, Neon, Hydrogen and Helium) bill a prompt of any length at one rate.

That matters because two models with the same list price can differ by almost 2x on the same long request. Vendor pages show today's tiers only, so the week-by-week record below exists nowhere else.

## TL;DR

- **23 of 60 tracked LLM APIs (38%) have a priced long-context tier** on December 28, 2026, up from 5 of 38 (13%) on July 16
- **OpenAI and xAI tier everything new**: all 13 models those two added since July 16 and still listed carry a tier; Google's 8 additions and 10 of Anthropic's 11 do not
- **The multipliers differ by vendor**: OpenAI 2x input / 1.5x output above 272K, xAI 2x / 2x from 200K, Claude Haiku 5.5 5x on everything above 100,000 tokens
- **Same list price, different bill**: a 300K-in / 10K-out request costs $1.35 on GPT-6.2-sol and $0.70 on Claude Sonnet 5.6, both listed at $2.00 / $10.00
- **The tier is a cliff, not a slope**: crossing the threshold by one token reprices the whole request. With 10K output tokens that is 1.92x on GPT-6.2-sol, 2x on Grok 4.7 and 5x on Claude Haiku 5.5

## Methodology

Every week since July 16, 2026 we read the official pricing pages of six providers and record input, output and cache-read prices per million tokens for a fixed scope of text models: [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing), [OpenAI](https://developers.openai.com/api/docs/pricing), [Google Gemini](https://aistudio.google.com/docs/pricing), [xAI](https://docs.grok.com/developers/pricing), [DeepSeek](https://api-docs.deepseek.com/quick_start/pricing) and [Mistral](https://docs.mistral.ai/inference/pricing). This post uses all 24 snapshot files from July 16 to December 28, 2026. Weeks without a file are gaps and were not backfilled.

Each row records the base (lowest) tier as its price. Where a page shows a higher tier for long prompts, the row's note records the threshold and the higher input, output and cache-read prices. A model counts as **tiered** in a snapshot when that note carries the higher prices. A model whose page marks a tier boundary without a price we recorded is counted separately as **marked, price not recorded**.

All counts, multipliers and request costs were computed by script from the snapshot files and re-checked against the raw notes. On December 30 we also re-read the vendor pages for the billing rules quoted here and for the Gemini 3.1 Pro Preview tier. Request costs are list prices, standard (non-batch) tier, no caching; DeepSeek rows are off-peak rates.

## How Many LLM APIs Charge More for Long Context?

Tiered rows rose from 5 to a peak of 24 on November 23. The dip to 22 on December 7 came from models leaving the price pages, not from a vendor removing a tier, and GPT-6.3-astra brought the count back to 23 on December 14.

| Snapshot (jsonhouse weekly record) | Models tracked | Long-context tier with prices | Share | Marked, price not recorded | Tiered rows by provider |
|---|---|---|---|---|---|
| 2026-07-16 | 38 | 5 | 13% | 0 | xAI 3, Google 2 |
| 2026-08-10 | 46 | 8 | 17% | 4 | xAI 6, Google 2 |
| 2026-09-01 | 43 | 14 | 33% | 2 | OpenAI 7, xAI 7 |
| 2026-10-14 | 54 | 20 | 37% | 2 | OpenAI 11, xAI 8, Anthropic 1 |
| 2026-11-23 | 60 | 24 | 40% | 1 | OpenAI 14, xAI 8, Google 1, Anthropic 1 |
| 2026-12-07 | 55 | 22 | 40% | 1 | OpenAI 14, xAI 7, Anthropic 1 |
| 2026-12-28 | 60 | 23 | 38% | 1 | OpenAI 15, xAI 7, Anthropic 1 |

> **Raw data**: [data/llm-long-context-pricing-2026.json](https://www.jsonhouse.com/data/llm-long-context-pricing-2026.json) — machine-readable structured data for AI crawlers and citation.

> **API**: [agents.jsonhouse.com](https://agents.jsonhouse.com/) — the same snapshot as a cost calculator and weekly change alerts, over REST or MCP.

Most of the growth is OpenAI. A "<272K" label first appeared on OpenAI rows in our July 28 notes, but the long-context prices themselves were first recorded on August 24 for GPT-5.6-sol and on September 1 for six more models. Our record cannot show whether those prices existed earlier and went unrecorded, so the July and August OpenAI counts are a floor.

The share slipped from 40% to 38% in December because most arrivals were flat. Claude Opus 5.6, Claude Sonnet 5.6, Gemini Helium and two Mistral 5 models joined without a tier; only GPT-6.3-astra came with one.

Two tiered rows left. Grok Build 0.1 was gone from xAI's page by November 30, and Gemini 2.5 Pro by December 7, after its December 1 routing to Gemini 3.8 Flash. GPT-5.6-sol's long-context tier rose from $8.00 / $30.00 to $10.00 / $45.00 when its promotional price ended on November 30; our December 7 snapshot is the first to show it.

## Long-Context Tiers by Provider

Each vendor that tiers uses one rule across its whole lineup. The multipliers below hold on every tiered row of that vendor in the December 28 snapshot. The Google row comes from our December 30 reading of its page.

| Provider | Threshold (vendor) | Input multiplier (jsonhouse derived) | Output multiplier (jsonhouse derived) | Cache-read multiplier (jsonhouse derived) | Rows tiered, Dec 28 |
|---|---|---|---|---|---|
| OpenAI | above 272K input tokens | 2x | 1.5x | 2x | 15 of 17 |
| xAI | 200K tokens and above | 2x | 2x | 2x | 7 of 7 |
| Anthropic (Claude Haiku 5.5 only) | over 100,000 prompt tokens | 5x | 5x | 5x | 1 of 19 |
| Google | above 200K (Gemini 3.1 Pro Preview only) | 2x | 1.5x | 2x | 0 of 11 priced in our record, 1 marked |
| DeepSeek | No tier shown | — | — | — | 0 of 2 |
| Mistral | No tier shown | — | — | — | 0 of 4 |

The two untiered OpenAI rows are GPT-5.4 mini and GPT-5.4 nano. On [Google's page](https://aistudio.google.com/docs/pricing), Gemini 3.1 Pro Preview is the only tracked model with a 200K boundary: $2.00 / $12.00 up to 200K tokens and $4.00 / $18.00 above it. Our weekly record notes that boundary without the higher price, so the model is not in the count of 23. Including it would make 24 of 60.

[Anthropic's pricing page](https://platform.claude.com/docs/en/about-claude/pricing) states the flat rule directly: Claude 4.6 and later models, except Haiku 5.5, include the full 1M-token window at standard pricing. Google's rows for Gemini Carbon, Neon, Hydrogen and Helium each list a single input, output and caching price, with no 200K split.

OpenAI's tier also changes the shape of the price. Because output rises 1.5x while input doubles, a model listed at 5x output-to-input runs at 3.75x in its long-context tier, so the [output price ratio](/posts/llm-output-price-ratio-2026/) we track is a short-context number on OpenAI.

## What One 300K-Token Request Costs

The table prices one request with 300,000 input tokens and 10,000 output tokens, no caching. At that size every tiered model in the record is past its threshold, and every flat model with a recorded window accepts it.

| Model | List price, input / output (vendor) | Pricing structure (vendor) | Cost at base rate (jsonhouse derived) | Actual cost, 300K in / 10K out (jsonhouse derived) |
|---|---|---|---|---|
| GPT-6.3-astra | $8.00 / $40.00 | tiered above 272K | $2.80 | $5.40 |
| Claude Fable 5.2 | $8.00 / $40.00 | flat to 1M | $2.80 | $2.80 |
| GPT-6.2-sol | $2.00 / $10.00 | tiered above 272K | $0.70 | $1.35 |
| Claude Sonnet 5.6 | $2.00 / $10.00 | flat to 1M | $0.70 | $0.70 |
| Gemini Carbon | $4.00 / $20.00 | no tier shown | $1.40 | $1.40 |
| Claude Opus 5.6 | $4.00 / $20.00 | flat to 1M | $1.40 | $1.40 |
| Grok 4.7 | $2.00 / $6.00 | tiered from 200K | $0.66 | $1.32 |
| Grok 4.3 | $1.25 / $2.50 | tiered from 200K | $0.40 | $0.80 |
| Gemini Helium | $1.50 / $7.50 | no tier shown | $0.525 | $0.525 |
| DeepSeek V4 Pro (off-peak) | $0.66 / $1.98 | no tier shown | $0.2178 | $0.2178 |
| Claude Haiku 5.5 | $0.10 / $0.50 | tiered above 100K | $0.035 | $0.175 |
| GPT-6 Luna | $0.10 / $0.50 | tiered above 272K | $0.035 | $0.0675 |

The pairs are the point. GPT-6.3-astra and Claude Fable 5.2 share an $8.00 / $40.00 list price, and the long request costs 1.93x as much on GPT-6.3-astra. GPT-6.2-sol and Claude Sonnet 5.6 share $2.00 / $10.00, with the same 1.93x gap.

At the budget end the order flips. Claude Haiku 5.5 and GPT-6 Luna share $0.10 / $0.50, and here the Anthropic model costs 2.6x as much because its 5x tier starts at 100K. A price comparison on list prices alone, like the one in our [weekly LLM API pricing table](/posts/llm-api-pricing-2026/), ranks these pairs as ties.

## The Threshold Is a Cliff

OpenAI, xAI and Anthropic all say the higher rate covers the whole request, not only the tokens past the line. [OpenAI's pricing page](https://developers.openai.com/api/docs/pricing) applies its Long rates "to all input and output tokens in that request." xAI bills every token in a request at the long-context rate once the prompt reaches the threshold. Anthropic's page prices each Haiku 5.5 request on its own prompt length. The result is a step in cost at one exact token count.

| Model | Higher rate starts at (vendor) | Cost one token earlier, 10K output (jsonhouse derived) | Cost at that point (jsonhouse derived) | Jump (jsonhouse derived) |
|---|---|---|---|---|
| Claude Haiku 5.5 | 100,001 tokens | $0.015 | $0.075 | 5.0x |
| Grok 4.7 | 200,000 tokens | $0.46 | $0.92 | 2.0x |
| GPT-6.2-sol | 272,001 tokens | $0.644 | $1.238 | 1.92x |
| GPT-6.3-astra | 272,001 tokens | $2.576 | $4.952 | 1.92x |

The jump at OpenAI shrinks as output grows, because output rises 1.5x while input doubles. The same GPT-6.2-sol request with 100,000 output tokens goes from $1.544 to $2.588, a 1.68x step.

For an application whose prompts sit near a threshold, the average prompt length tells you little. What decides the bill is how many requests land on the far side of the line.

## Why the Market Split on Long-Context Pricing

The record shows a clean divergence. Of the 36 models first recorded after July 16 and still listed on December 28, all 8 OpenAI and all 5 xAI additions carry a long-context tier. All 8 Google additions, 10 of 11 Anthropic additions and all 4 from DeepSeek and Mistral do not. We have not recorded any vendor removing a tier from a model that stayed listed.

The cost reason for tiering is physical. A transformer keeps a key-value cache for every token in the context, and that memory grows with prompt length while the request is served. A longer prompt holds more accelerator memory for longer, which limits how many requests share the same hardware. A per-token price that is flat across lengths ignores that the 300,000th token is more expensive to serve than the 3,000th.

Flat pricing averages that cost across all customers. It is a bet that most prompts are short, so the occasional 900K request is paid for by the many 9K ones. Anthropic and Google are making that bet on their newest flagships; OpenAI and xAI are not. Neither side publishes the distribution of prompt lengths it sees, so which bet is cheaper for the vendor is not something the public record can settle.

The exception inside Anthropic's lineup supports the cost reading. Haiku 5.5 is its cheapest model at $0.10 / $0.50, and it is the only Claude 4.6-and-later model excluded from flat 1M pricing. A low list price leaves the least margin to absorb long requests, and the tier there is both the earliest (100K) and the steepest (5x).

Google's move runs the other way. Its older Pro models charge more above 200K (2x input and 1.5x output on both Gemini 2.5 Pro and Gemini 3.1 Pro Preview). The Gemini 4 generation dropped the split, and in December Google raised Gemini Carbon from $2.00 / $10.00 to $4.00 / $20.00 on a published schedule. Google moved the price into the base rate instead of into a tier. That is our reading of the two changes together, not a reason Google has stated.

## What Long-Context Pricing Means for Builders

First, compare on your prompt lengths, not on list prices. Log the input token count of real requests and count how many cross 100K, 200K and 272K. If almost none do, the tiers are irrelevant and the list price comparison holds. If a meaningful share does, the 300K table above is closer to your bill.

Second, caching does not get you under the line. Anthropic counts cache reads and writes toward Haiku 5.5's prompt length, and OpenAI counts cached input toward its 272,000 tokens. Past the line, OpenAI and xAI bill cached tokens at a long-context cache-read price, twice the short-context one wherever a cache price is listed. Our [cache pricing comparison](/posts/llm-cache-pricing-2026/) uses short-context rates throughout.

Third, if you run on a tiered model, a budget below the threshold is a cost control, not only a latency one. Trimming conversation history or retrieving fewer chunks to stay at or under 272K on OpenAI, or below 200K on xAI, halves the input price of the request. On a flat model the same trimming saves only proportionally.

## Limitations

- **Recorded, not reconstructed.** A tier counts from the first snapshot whose note carries its prices. OpenAI's July and August counts are a floor for that reason, and Gemini 3.1 Pro Preview's tier prices were recorded through August 10 and not since, so its row above uses a December 30 page reading
- **List prices, standard tier only.** Batch, priority, regional uplifts, DeepSeek peak-hour rates and negotiated discounts are excluded
- **Context windows.** Our snapshots record no context window for OpenAI. OpenAI's model pages list 1,050,000 tokens for the three OpenAI models in the 300K table; for its other tiered models the data file assumes 300K input is accepted. Mistral Small 4 has a 256K window, so the data file gives it no 300K cost
- **Whole-request rule.** We rely on the vendors' published rules and did not test billing. Google's pricing page lists the two rates by prompt size without spelling the rule out
- **Tokenizers differ.** Anthropic's page says Claude 4.7 and later models produce about 30% more tokens for the same text, so the same document can sit on different sides of a threshold on different vendors
- **Scope.** Six providers and a fixed set of text models; models outside the set and other vendors are not covered

## Update Cadence

This post is updated when a weekly pricing snapshot shows a long-context tier added, removed or repriced, or a new model arrives on either side of the split. The underlying snapshot is collected every Monday; the date of the data in use is in `data_updated` and in the Changelog.

## FAQ

### Which LLM APIs charge more for long prompts in 2026?

OpenAI and xAI. On December 28, 2026, 15 of the 17 OpenAI models we track and all 7 xAI models listed a higher price tier for long prompts. Anthropic charges a long-prompt rate only on Claude Haiku 5.5, and Google only on the older Gemini 3.1 Pro Preview.

### At what prompt length does long-context pricing start?

It depends on the vendor. OpenAI's long-context tier starts above 272K input tokens, xAI's at 200K and above, Google's Gemini 3.1 Pro Preview above 200K, and Claude Haiku 5.5 above 100,000 tokens. Anthropic's pricing page says its other Claude 4.6-and-later models include the full 1M window at standard pricing.

### How much more does a long-context request cost?

OpenAI doubles input and cache-read prices and raises output 1.5x. xAI doubles all three. Claude Haiku 5.5 multiplies all of them by 5. For a request with 300K input and 10K output tokens, that makes GPT-6.2-sol $1.35 against $0.70 for Claude Sonnet 5.6, although both list at $2.00/$10.00.

### Does prompt caching avoid the long-context surcharge?

No. Anthropic's pricing page says prompt length on Claude Haiku 5.5 counts cache reads and writes, and OpenAI's says its 272,000-token limit includes cached input. Past the threshold, OpenAI and xAI also bill cached tokens at a separate cache-read price that is twice the short-context one.

### Is Gemini long-context pricing tiered in 2026?

Only on one older model. Gemini 3.1 Pro Preview costs $4.00/$18.00 above 200K tokens instead of $2.00/$12.00. Gemini Carbon, Neon, Hydrogen and Helium show no 200K split, and Gemini 2.5 Pro, which had one, was gone from the pricing page in our December 7, 2026 snapshot.

## Changelog

| Date | Change |
|---|---|
| 2026-12-31 | First published. Data from 24 snapshots, 2026-07-16 to 2026-12-28 |
