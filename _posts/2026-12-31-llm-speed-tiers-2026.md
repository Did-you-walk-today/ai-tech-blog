---
title: "LLM Speed Tiers 2026: Why One Model Now Has Six Prices"
description: "GPT-6.2 Sol has six API prices set only by speed: $1 to $6 per 1M input today, $12 from March. Batch, Flex, Fast and Priority tiers compared across 4 LLM APIs."
date: 2026-12-31 10:00:00 +0900
last_modified_at: 2026-12-31 10:00:00 +0900
categories: [ai-models-intelligence]
tags: [llm-pricing, api-cost, service-tier, batch-api, fast-mode, gpt-6, claude, gemini, deepseek, "2026"]
format: A
cluster: CLUSTER_LLM
image:
  path: /assets/img/posts/llm-speed-tiers-2026-cover.jpg
  alt: "A thick block of clear optical glass standing on end on dark slate, a cyan light beam passing through it at an angle"
faq:
  - q: "How much does LLM API speed cost in 2026?"
    a: "On the four APIs we checked on December 30, 2026, the slowest tier costs half of standard and the fastest costs 1.8 to six times standard. OpenAI's Ultrafast is 6x standard on GPT-6 Astra and GPT-6.1 Sol, and 3x on GPT-6.2 models through February 28, 2027, then 6x."
  - q: "What is the cheapest way to run a GPT-6.2 model?"
    a: "The Batch API, at 50% of standard with a 24-hour completion window. GPT-6.2 models and the newer GPT-6.3 Astra do not support Flex processing. OpenAI's new background completion windows cost 40% below standard for an 8-hour window and 30% below for a 2-hour window."
  - q: "Is OpenAI Flex processing being retired?"
    a: "OpenAI says it is winding down the Flex beta. Flex is unavailable on GPT-6.3 Astra, GPT-6.2 Astra and GPT-6.2 Sol and will not be added to future models, and OpenAI will publish a retirement date once it is confirmed. As of December 30, 2026, no date was published."
  - q: "Does Claude have a fast mode and what does it cost?"
    a: "Yes. Anthropic's fast mode gives up to 2.5x higher output tokens per second at twice the standard price: $16/$80 per million tokens on Claude Fable 5.2, $8/$40 on Claude Opus 5.5, and $8/$40 on Claude Opus 5.6 (Google Cloud only). It cannot be combined with the Batch API."
  - q: "What is Gemini Priority inference?"
    a: "A Gemini API tier for low-latency, non-sheddable traffic. Google's pricing page lists it at 1.8x standard on the text models we checked, such as $7.20/$36 for Gemini 4 Carbon. Requests over the Priority limit are downgraded to standard and billed at the standard rate."
data_updated: 2026-12-30
author: jsonhouse
---

One LLM model can now carry six different prices, and the only thing that separates them is how long you are willing to wait. OpenAI's GPT-6.2 Sol costs $1.00 per million input tokens through the Batch API, $2.00 on standard, $4.00 in Fast mode and $6.00 in Ultrafast, rising to $12.00 on March 1, 2027. The model, the prompt and the answer are the same. Anthropic, Google and DeepSeek sell the same trade on smaller ladders.

On December 4, OpenAI gave organization admins an API switch to [choose which optional service tiers projects can use](https://developers.openai.com/api/docs/changelog). That is a control a company only needs once a tier choice can multiply a bill. This post lays out every speed tier on the four price lists we read on December 10 and re-checked on December 30, 2026, and argues why providers now price time as aggressively as tokens.

## TL;DR

- **A 12x spread on one model**: GPT-6.2 Sol runs from 0.5x standard (Batch) to 6x (Ultrafast list price from March 1, 2027). Its price gap to GPT-6.2 Astra is 4x
- **The bottom rung converged at 50%**: OpenAI, Anthropic and Google all price batch at half of standard; DeepSeek's off-peak rate is half its peak rate
- **The top rung did not**: Fast is 2x on OpenAI's GPT-6 family (2.5x on GPT-5.5 at $12.50/$75) and 2x at Anthropic, Priority is 1.8x at Google, and OpenAI's Ultrafast is 6x, discounted to 3x on GPT-6.2 until February 28, 2027
- **OpenAI narrowed the cheap end**: new models drop Flex (50% off, best effort) for background windows at 30% or 40% off with a completion target
- **Standard is one rung of up to six**: every list-price table, ours included, records only that rung

## The Speed Ladder: Every Tier on Four Price Lists

Each row comes from the provider's own pricing page or tier guide, read on December 10 and re-checked on December 30, 2026. The multiplier column is our arithmetic on the provider's prices for the models named; a provider that states the percentage itself is noted.

| Tier (provider) | Provider | Turnaround or speed (provider) | Price vs standard (jsonhouse derived unless noted) | When capacity runs out (provider) |
|---|---|---|---|---|
| Batch API | OpenAI | Completes within 24 hours | 0.5x (OpenAI states 50%) | Queued; separate queued-token limit |
| Background, `8h` window | OpenAI | 8-hour completion target | 0.6x (OpenAI states 40% below) | Shares the Batch/Background rate limit |
| Background, `2h` window | OpenAI | 2-hour completion target | 0.7x (OpenAI states 30% below) | Shares the Batch/Background rate limit |
| Flex (older models only) | OpenAI | Slower responses | 0.5x (priced at Batch rates) | HTTP `429` (`flex_unavailable`), not charged |
| Fast | OpenAI | Varies by model (no fixed multiple published in current guide) | 2x on GPT-6 family; 2.5x on GPT-5.5 ($12.50/$75) | Traffic spikes may downgrade some requests to standard (`service_tier: "default"`), billed at standard |
| Ultrafast | OpenAI | Speed multiple not published for current models | 6x; 3x on GPT-6.2 through Feb 28, 2027 | Separate Ultrafast rate limits |
| Message Batches | Anthropic | Most within 1 hour; expire after 24 hours | 0.5x (Anthropic states 50%) | Requests can expire unprocessed |
| Fast mode | Anthropic | Up to 2.5x higher output tokens per second | 2x | `429` (with `retry-after`) or `529` when limits or capacity are exceeded |
| Batch | Google | 24-hour target | 0.5x (Google states 50%) | Turnaround varies with load |
| Flex | Google | 1 to 15 minute target | 0.5x (Google states 50%) | `503` or `429`; no automatic upgrade on Flex-supported models (unsupported models may run as standard) |
| Priority | Google | Seconds | 1.8x on every text model we checked | Downgraded to standard, billed at standard |
| Peak vs off-peak hours | DeepSeek | Same speed; price set by clock | Peak = 2x off-peak (DeepSeek states off-peak is half) | Not a tier you choose |

> **Raw data**: [data/llm-speed-tiers-2026.json](https://www.jsonhouse.com/data/llm-speed-tiers-2026.json) — machine-readable structured data for AI crawlers and citation.

> **API**: [agents.jsonhouse.com](https://agents.jsonhouse.com/) — the same snapshot as a cost calculator and weekly change alerts, over REST or MCP.

The OpenAI rows come from its [pricing page](https://developers.openai.com/api/docs/pricing), the [background mode guide](https://developers.openai.com/api/docs/guides/background) and the [Flex](https://developers.openai.com/api/docs/guides/flex-processing), [Fast](https://developers.openai.com/api/docs/guides/fast-mode) and [Ultrafast](https://developers.openai.com/api/docs/guides/ultrafast-mode) guides. Anthropic's come from its [pricing page](https://platform.claude.com/docs/en/about-claude/pricing), [fast mode guide](https://platform.claude.com/docs/en/build-with-claude/fast-mode) and [batch processing guide](https://platform.claude.com/docs/en/build-with-claude/batch-processing).

Google's rows come from the [Gemini pricing page](https://ai.google.dev/gemini-api/docs/pricing) and its [Flex](https://ai.google.dev/gemini-api/docs/flex-inference) and [Priority](https://ai.google.dev/gemini-api/docs/priority-inference) guides. Google's own guides describe Priority as "75-100% more than Standard"; the pricing page lists 1.8x on all nine text models we read. DeepSeek's row is from its [pricing page](https://api-docs.deepseek.com/quick_start/pricing).

## Six Prices for GPT-6.2 Sol

The ladder is easiest to see on a single model. GPT-6.2 Sol is OpenAI's everyday coding and agent model, released November 17, 2026, and with GPT-6.2 Astra it is one of two models we found sold on six rungs at once. OpenAI's newer flagship, GPT-6.3 Astra (released December 11, 2026), carries five rungs — Batch, 8h and 2h background windows, Standard and Fast — because it omits Flex and is not listed in Ultrafast. Rates below are short-context (up to 272K input tokens), uncached.

| Rung | Input per 1M (OpenAI unless noted) | Output per 1M (OpenAI unless noted) | 10M input + 2M output job (jsonhouse derived) |
|---|---|---|---|
| Batch API | $1.00 | $5.00 | $20 |
| Background `8h` | $1.20 (jsonhouse derived from "40% below") | $6.00 (jsonhouse derived) | $24 |
| Background `2h` | $1.40 (jsonhouse derived from "30% below") | $7.00 (jsonhouse derived) | $28 |
| Standard | $2.00 | $10.00 | $40 |
| Fast | $4.00 | $20.00 | $80 |
| Ultrafast, through Feb 28, 2027 | $6.00 | $30.00 | $120 |
| Ultrafast, from Mar 1, 2027 | $12.00 | $60.00 | $240 |

The same job costs between $20 and $240 depending on one parameter. For comparison, GPT-6.2 Astra (and GPT-6.3 Astra), OpenAI's larger model, lists at $8.00/$40.00 on standard, four times Sol. Between those two models, moving from the slowest rung to the fastest moves a bill further than stepping up a model — though across OpenAI's full catalog, GPT-6 Luna ($0.10/$0.50) to Astra is still an 80x gap.

The example job is ours, not OpenAI's, and it excludes cached input, cache writes and the long-context tier. It also assumes the job qualifies for each rung: background windows require `service_tier` set to `default` (Standard processing), and Ultrafast is subject to its own rate limits.

## Why Providers Started Pricing Time

None of the four providers explains why its tiers are priced where they are. What follows is our reading of their own documents, and it is labeled as interpretation.

Start with how inference hardware earns money. A GPU serving many requests at once produces more tokens per hour, but each request waits longer for its share. Serving one request fast means serving fewer requests on the same chip. That trade-off is general to LLM serving, not something any provider publishes figures for, but the tiers read as its price list: slow rungs sell throughput, fast rungs buy a larger share of a chip.

The second force is that demand is lumpy. Google's Flex guide says outright that Flex "utilizes off-peak, 'sheddable' compute capacity." DeepSeek prices the clock directly: 01:00 to 04:00 and 06:00 to 10:00 UTC on weekdays excluding Chinese public holidays are peak — in a normal week without a holiday, 35 of the 168 hours, about 21%. Off-peak rates first appeared in [our weekly pricing snapshots](/posts/llm-api-pricing-2026/) on August 17, 2026. A provider that has to buy chips for the peak has idle chips in the valley, and a discount is how it sells them.

The fast end is the opposite problem. Our [analysis of Anthropic's S-1 filing](/posts/anthropic-compute-commitments-2026/) found $900.9 billion in compute commitments, much of it for capacity not yet built. When fast capacity is scarce, price is how a provider rations it. A 6x Ultrafast rate, separate rate limits for every fast tier, and an admin switch to decide which projects may use them all fit rationing better than they fit a race to the bottom.

The launch discount follows a playbook we have tracked before. GPT-6.2's Ultrafast costs 3x through February 28, 2027 and 6x from March 1, the same list multiple GPT-6 Astra and GPT-6.1 Sol already carry. In [our 18-snapshot study of price changes](/posts/llm-price-changes-2026/), the scheduled increases on listed models all came as dated introductory rates reaching their end date. This is the same move applied to a tier instead of a model.

## OpenAI Narrowed the Cheap End

The November 17 change deserves its own section, because it moved in the direction few readers expected. Flex charged Batch rates, 50% below standard, for synchronous requests that could fail when capacity ran out, and failed requests were free. On GPT-6.2 Astra, GPT-6.2 Sol and the newer GPT-6.3 Astra, Flex does not exist. The replacement, background completion windows, charges 40% below standard for eight hours and 30% below for two.

By our arithmetic, the slowest non-Batch option on a new OpenAI model — the asynchronous 8-hour background window — now costs 20% more than Flex did relative to standard, and the 2-hour window 40% more. What the customer gets back is a completion target instead of best effort, and follow-up requests that keep the discount. Batch, with its 24-hour window, stays at 50%.

Our reading is that OpenAI is trading discount depth for predictability, and moving discounted work into one queue it can schedule. The background guide says `2h` and `8h` requests share the Batch/Background rate limit with Batch jobs. Google went the other way: it keeps Flex at 50% with a 1-to-15-minute target and states it will not automatically upgrade a Flex request to standard on Flex-supported models (unsupported models may be served as standard).

## The Bigger Picture

The pattern matches one we documented in [our analysis of output-to-input price ratios](/posts/llm-output-price-ratio-2026/): once a convention forms, providers converge on it. Batch at 50% is now that kind of convention across OpenAI, Anthropic and Google, and Fast at 2x is shared by OpenAI's GPT-6 family and Anthropic (OpenAI charges 2.5x on GPT-5.5). The fastest rung is where no convention exists yet, and that is where the multiples are largest.

It also changes what a price comparison measures. Our own weekly snapshot records the standard rung, as nearly every published comparison does. On GPT-6.2 Sol that is one price in six. Two teams running the same model whose standard price is $2 per million input can see bills that differ sixfold today and twelvefold from March 1, 2027, and no list-price table will show why.

For agents, the split is practical. A coding agent a developer is watching wants the fast end; an overnight evaluation run or a document backfill wants the slow end. In our reading, providers are pricing that split directly, which makes latency a budget line rather than a performance metric.

## What This Means for Your API Bill

1. **Tag every workload with a deadline.** Anything that can wait 24 hours belongs on Batch at 50% off on all three Western APIs. On new OpenAI models, work that can wait two or eight hours belongs in a background window.

2. **Do not mix background and standard traffic on one cached prompt.** OpenAI's guide states that standard requests cannot reuse prompt-cache entries created by `2h` or `8h` background requests, even for an identical prompt. Splitting traffic can cost you the cache discount.

3. **Budget GPT-6.2 Ultrafast at 6x, not 3x.** The 3x rate ends February 28, 2027 (Pacific time). Anything you build on the promotional rate doubles in cost on March 1.

4. **Monitor which tier actually served you.** Google downgrades Priority overflow to standard and bills it as standard; it reports the tier in the `x-gemini-service-tier` response header. Anthropic reports `usage.speed`, and OpenAI returns `service_tier` in the response object.

5. **Plan for Flex to end.** OpenAI has not published a retirement date for Flex on older models. Code that relies on it should already have a path to Batch or a background window.

6. **Schedule DeepSeek work by the clock.** Peak hours cost double, so batchable DeepSeek jobs should run outside 01:00–04:00 and 06:00–10:00 UTC on weekdays (Chinese public holidays are off-peak all day).

## Methodology

We read each provider's pricing page and tier documentation on December 10, 2026, and re-checked them on December 30, 2026, as raw Markdown or HTML fetched directly, not through a summary. Prices are US dollars per million tokens on each provider's first-party API, global processing, short context and uncached input unless noted. Multipliers are our division of a tier price by the same model's standard price.

The standard rates match our [weekly pricing snapshot](/posts/llm-api-pricing-2026/) of December 28, 2026 for every model named here. That snapshot does not record speed tiers as rows, so every tier price in this post comes from the December 10 reading and the December 30 re-check.

## Limitations

We did not measure speed. Every turnaround and speed claim in the tables is the provider's own wording, and Anthropic's "up to 2.5x higher output tokens per second" describes a ceiling, not a typical result. OpenAI's current Fast mode guide states that speed varies by model rather than publishing a fixed multiple; its "up to 2.5x faster" claim came from July 30 and August 5, 2026 changelog entries for GPT-5.6, so we do not apply it to GPT-6 models. Likewise, Ultrafast's "up to 14x faster" appeared in an August 13, 2026 GPT-5.6 Sol preview announcement and is not applied to newer models.

We covered four providers. xAI and Mistral were not included in this reading, and cloud resellers such as Bedrock, Vertex AI and Azure set their own tier prices. Regional processing uplifts (10% at OpenAI for models released on or after March 5, 2026, and 10% for Anthropic's `inference_geo: "us"` on Claude 4.6 and later models) stack on top of eligible tiers and are excluded from the multipliers. Claude Opus 5.6's fast mode ($8/$40) is available only on Google Cloud (Anthropic-managed and Google-managed), not on Anthropic's first-party API. Google's 1.8x Priority figure covers the nine text models we read, not image, audio or live models.

## Update Cadence and Changelog

This post is checked against provider pages when a tier's price or availability changes, and at least before March 1, 2027, when GPT-6.2 Ultrafast moves to its list price.

- **2026-12-31**: Published with tier prices read on December 10, 2026 and re-checked on December 30, 2026 against the December 28 snapshot.

## FAQ: LLM Speed Tiers 2026

### How much does LLM API speed cost in 2026?

On the four APIs we checked on December 30, 2026, the slowest tier costs half of standard and the fastest costs 1.8 to six times standard. OpenAI's Ultrafast is 6x standard on GPT-6 Astra and GPT-6.1 Sol, and 3x on GPT-6.2 models through February 28, 2027, then 6x.

### What is the cheapest way to run a GPT-6.2 model?

The Batch API, at 50% of standard with a 24-hour completion window. GPT-6.2 models and the newer GPT-6.3 Astra do not support Flex processing. OpenAI's new background completion windows cost 40% below standard for an 8-hour window and 30% below for a 2-hour window.

### Is OpenAI Flex processing being retired?

OpenAI says it is winding down the Flex beta. Flex is unavailable on GPT-6.3 Astra, GPT-6.2 Astra and GPT-6.2 Sol and will not be added to future models, and OpenAI will publish a retirement date once it is confirmed. As of December 30, 2026, no date was published.

### Does Claude have a fast mode and what does it cost?

Yes. Anthropic's fast mode gives up to 2.5x higher output tokens per second at twice the standard price: $16/$80 per million tokens on Claude Fable 5.2, $8/$40 on Claude Opus 5.5, and $8/$40 on Claude Opus 5.6 (Google Cloud only). It cannot be combined with the Batch API.

### What is Gemini Priority inference?

A Gemini API tier for low-latency, non-sheddable traffic. Google's pricing page lists it at 1.8x standard on the text models we checked, such as $7.20/$36 for Gemini 4 Carbon. Requests over the Priority limit are downgraded to standard and billed at the standard rate.
