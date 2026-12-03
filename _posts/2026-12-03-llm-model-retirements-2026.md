---
title: "LLM Model Retirements 2026: Error, Reroute or Silent Swap"
description: "Claude Sonnet 4.5 now returns a 404, Gemini 2.5 Pro quietly runs on 3.8 Flash, and gpt-5 and o3 shut down Dec 11. Why LLM APIs retire models in different ways."
date: 2026-12-03 21:45:00 +0900
last_modified_at: 2026-12-03 21:45:00 +0900
categories: [ai-models-intelligence]
tags: [model-deprecation, model-retirement, llm-api, claude, gpt-5, gemini, deepseek, "2026"]
format: A
cluster: CLUSTER_LLM
image:
  path: /assets/img/posts/llm-model-retirements-2026-cover.jpg
  alt: "A heavy cut-glass decanter stopper lying on its side on dark slate, cyan light raking its facets and amber at one edge"
faq:
  - q: "What happens when you call a retired Claude model?"
    a: "Anthropic's model deprecations page says requests to retired models fail, and on the Claude API the Messages API returns a 404 not_found_error. Claude Sonnet 4.5 was retired on Anthropic-operated platforms on November 30, 2026, with Claude Sonnet 5.5 named as the replacement. Amazon Bedrock still serves it as a deprecated model."
  - q: "Is Gemini 2.5 Pro still available in December 2026?"
    a: "The model ID still answers, but not with Gemini 2.5 Pro. Since December 1, 2026, Google routes API requests for gemini-2.5-pro to gemini-3.8-flash and bills them at Gemini 3.8 Flash rates. Requests for gemini-2.5-flash route to gemini-3.5-flash-lite at its rates."
  - q: "When do gpt-5 and o3 stop working?"
    a: "OpenAI's deprecations page lists December 11, 2026 as the shutdown date for gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-pro, o3 and o3-pro, including their dated snapshots. The notice went out on June 11, 2026. Recommended replacements are gpt-6.2-sol, gpt-6.1-terra and gpt-6-luna depending on the model."
  - q: "Will rerouted Gemini 2.5 Pro calls cost more?"
    a: "In December they cost less: Gemini 3.8 Flash lists at $0.75/$3.75 per million tokens against $1.25/$10.00 for 2.5 Pro. On January 1, 2027, 3.8 Flash moves to $1.50/$7.50, so input becomes 20% dearer and output stays 25% cheaper. By our arithmetic, a workload with more than 10 input tokens per output token pays more than it did on 2.5 Pro."
  - q: "How much notice do LLM providers give before retiring a model?"
    a: "Stated policies differ. OpenAI commits to at least 6 months for generally available models and 3 months for specialized variants. Anthropic commits to at least 60 days for publicly released models. Google's deprecations page calls its dates the earliest possible and states no minimum; the Gemini 2.5 Pro notice ran 29 days."
data_updated: 2026-12-03
author: jsonhouse
---

Twelve days in late 2026 show every way an LLM API can end a model. On November 30, Anthropic retired Claude Sonnet 4.5, and calls to it now return a 404 error. On December 1, Google stopped serving Gemini 2.5 Pro and Flash but kept their model IDs alive, routing the traffic to newer models and billing at the newer rates. On December 11, OpenAI shuts down gpt-5, its mini, nano and pro variants, o3 and o3-pro. DeepSeek, meanwhile, swaps the model behind an unchanged ID without any end date at all.

The same event, a model leaving, reaches your code as an error, as nothing, or as a different model on the same bill. This post sets the four methods side by side from each provider's own deprecation page, works out what Google's reroute does to a Gemini 2.5 Pro bill before and after January 1, and argues why the methods differ.

## TL;DR

- **Four methods**: hard retirement with an error (Anthropic, xAI), dated shutdown after long notice (OpenAI), silent reroute billed at the new model's rate (Google), and a new model under the same ID (DeepSeek)
- **Notice ranges from 0 to 183 days**: OpenAI gave 183 days for gpt-5 and o3, Anthropic 61 for Sonnet 4.5, Google 29 for Gemini 2.5 Pro and 14 for Gemini 4 Argon; DeepSeek's October swap took effect the day it was announced
- **Google's reroute is a two-step price change**: Gemini 2.5 Pro calls cost less in December, then input rises 20% above the old 2.5 Pro rate on January 1, 2027, when Gemini 3.8 Flash doubles
- **The break-even is 10 to 1**: by our arithmetic, a rerouted 2.5 Pro workload sending more than 10 input tokens per output token pays more from January than it did on 2.5 Pro
- **Deadline now**: gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-pro, o3 and o3-pro stop accepting requests on December 11, 2026

## Who Retired What: November 30 to December 15

Every row below comes from the provider's own deprecation page or changelog, read on December 3, 2026. The notice column is our arithmetic on the provider's dates: days from the deprecation notice to the end date.

| Model ID (provider) | Notice date (provider) | End date (provider) | Notice in days (jsonhouse derived) | What a request gets after the end date (provider) | Replacement (provider) |
|---|---|---|---|---|---|
| claude-sonnet-4-5 (Anthropic) | 2026-09-30 | 2026-11-30 | 61 | 404 `not_found_error` | claude-sonnet-5-5 |
| grok-build-0.1 (xAI) | Not determined | 2026-11-19 | Not determined | No longer served on the API | Not named |
| gemini-2.5-pro (Google) | 2026-11-02 | 2026-12-01 | 29 | Routed to gemini-3.8-flash, billed at its rates | gemini-3.8-flash |
| gemini-2.5-flash (Google) | 2026-11-02 | 2026-12-01 | 29 | Routed to gemini-3.5-flash-lite, billed at its rates | gemini-3.5-flash-lite |
| gemini-omni-1.1-flash (Google) | 2026-11-05 | 2026-12-03 | 28 | Routed to gemini-omni-1.2-flash, billed at its rates | gemini-omni-1.2-flash |
| gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-pro, o3, o3-pro (OpenAI) | 2026-06-11 | 2026-12-11 | 183 | No longer accepted through the standard API | gpt-6.2-sol, gpt-6.1-terra or gpt-6-luna |
| gemini-4-argon (Google) | 2026-12-01 | 2026-12-15 | 14 | Routed to gemini-4-carbon, billed at its rates | gemini-4-carbon |

> **Raw data**: [data/llm-model-retirements-2026.json](https://www.jsonhouse.com/data/llm-model-retirements-2026.json) — machine-readable structured data for AI crawlers and citation.

Anthropic's [model deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations) now marks Sonnet 4.5 as retired and names the error a caller receives. OpenAI's [deprecations page](https://developers.openai.com/api/docs/deprecations) lists the six December 11 entries, each with its dated snapshot, and maps gpt-5-mini to gpt-6.1-terra and gpt-5-nano to gpt-6-luna. Google's [Gemini deprecations page](https://aistudio.google.com/docs/deprecations) records the routing, and its [changelog](https://aistudio.google.com/docs/changelog) for November 2 adds the billing line.

Two rows need a caveat. xAI's [release notes](https://docs.grok.com/docs/release-notes) give the end-of-life date for grok-build-0.1 but we could not find when the notice was first published, so the notice column says so. OpenAI does not state the error code a shut-down model returns, only that the model no longer accepts requests.

## Four Ways to End a Model

The table above lists events. This one lists methods, because the method decides what your monitoring sees. It is built from the same pages plus DeepSeek's [API updates page](https://api-docs.deepseek.com/updates) and [pricing page](https://api-docs.deepseek.com/quick_start/pricing).

| Method (jsonhouse classification) | Provider | Stated minimum notice (provider) | What your code sees | What your bill sees |
|---|---|---|---|---|
| Hard retirement | Anthropic | At least 60 days for publicly released models | A 404 error on every call | Nothing — calls stop |
| Hard retirement | xAI | Not published | The model is no longer served | Nothing — calls stop |
| Dated shutdown | OpenAI | At least 6 months for GA models, 3 months for specialized variants, possibly about 2 weeks for previews | Requests rejected after the date | Nothing — calls stop |
| Reroute | Google | Not published; table dates are "the earliest possible" | Normal responses from a different model | The replacement model's rates |
| Same ID, new model | DeepSeek | Not published | Normal responses from a different model | Unchanged in the October swap |

The DeepSeek row describes `deepseek-flash`. On October 17, 2026, DeepSeek upgraded it to DeepSeek-V4.1-Flash-1017 and told developers to keep using the same ID, with pricing unchanged. Its pricing page adds that the legacy IDs `deepseek-v4-flash` and `deepseek-v4-flash-vision-exp` are still accepted, though the models behind them were retired, and are now served by V4.1-Flash-1017 at the Flash price.

The first three methods break loudly. The last two do not break at all, which is the point of them and also the risk.

## What Google's Reroute Does to a Gemini 2.5 Pro Bill

Rerouting looks like a free upgrade, and in December it is a price cut. Gemini 2.5 Pro listed at $1.25 per million input tokens and $10.00 per million output in our [November 30 pricing snapshot](/posts/llm-api-pricing-2026/). Google's [pricing page](https://aistudio.google.com/docs/pricing) lists Gemini 3.8 Flash at an introductory $0.75/$3.75 through December 31, then $1.50/$7.50 from January 1, 2027.

| Rate per 1M tokens, standard context | Gemini 2.5 Pro until Nov 30 (Google, via our Nov 30 snapshot) | Gemini 3.8 Flash in December (Google) | Gemini 3.8 Flash from Jan 1, 2027 (Google) | Change vs 2.5 Pro from Jan 1 (jsonhouse derived) |
|---|---|---|---|---|
| Input | $1.25 | $0.75 | $1.50 | +20% |
| Output | $10.00 | $3.75 | $7.50 | −25% |
| Cached input | $0.125 | $0.075 | $0.15 | +20% |

The January column is where the reroute stops being neutral. Input costs $0.25 more per million than on 2.5 Pro and output $2.50 less, so the two cancel at exactly 10 input tokens per output token. That ratio is our arithmetic, not a Google figure, and it ignores 2.5 Pro's separate tier above 200K tokens, which we did not compare.

A worked case shows the shape. Ten million input tokens and one million output tokens a month cost $22.50 on 2.5 Pro, $11.25 in December on the reroute, and $22.50 again from January. Retrieval and long-document workloads routinely run above 10 to 1, so they end up paying more than before without changing a line of code.

The Gemini 2.5 Flash reroute is different in kind. Gemini 3.5 Flash-Lite lists at the same $0.30/$2.50 that 2.5 Flash did, with no dated change shown. Nothing changes on the bill. What changes is the model: Flash-Lite is the smaller tier of the new generation, and Google's November 2 changelog lists breaking changes to migrate for, including thinking settings and removed sampling parameters.

## Why the Methods Differ

Start with what a model ID promises. For Anthropic, OpenAI and xAI, an ID names one model, and a dated ID never changes; xAI's [models page](https://docs.grok.com/docs/models) states plainly that date-suffixed names will not be updated. Under that contract a provider cannot swap the model behind the name, so the only honest end is an error. The error is the cost of keeping the promise.

Google and DeepSeek treat the ID as a route, not a model. That keeps every integration working on the day of the change, which protects the provider's traffic: a customer whose code never breaks never has a reason to shop around during a forced migration. Our reading is that this is the main commercial attraction of rerouting. Neither company states it.

The second force is capacity. Every retired model frees hardware for new ones, and the pages hint that this, not support cost, drives the timing. Google's changelog of September 18 limited Gemini 2.5 access to users who had already used the models, citing capacity for legacy workflows. OpenAI's deprecations page says some developers may be able to buy dedicated capacity to keep a shut-down model. Both read as treating an old model as a claim on chips.

Rerouting also moves risk to the customer. Under a hard retirement, the provider absorbs the friction of telling every customer, and the customer chooses when and to what to migrate. Under a reroute, the provider chooses the replacement and the date, and the customer discovers the behavior change in production. Evaluation suites, prompt tuning and output parsers built against 2.5 Pro now run against a different model whether the team has tested it or not.

Notice length follows the customer base, in our inference. OpenAI's six-month floor is the longest stated policy and fits a platform with a large enterprise installed base that cannot requalify a model in weeks. Anthropic's 60 days is a third of that. Google's 29 days for Gemini 2.5 Pro, and 14 for Argon, are short enough that they only work because nothing breaks: a reroute needs less notice than a shutdown because the customer is not forced to act.

The billing rule is the least visible part. "Billed at the replacement's rates" converts a model decision into a pricing decision the customer never accepted. In December that favors the customer; from January, for input-heavy work, it favors Google. The two-step schedule was published on the pricing page, but nobody reading the deprecation notice in November would see that the replacement doubles a month later.

## What Our Snapshots Show About Model Turnover

Our weekly pricing snapshots record which model IDs appear on each provider's pricing page. Across 19 files from July 16 to November 30, 2026, 70 distinct model IDs appeared. Thirty-two arrived after the first file, and 11 left. Arrivals outnumber departures roughly three to one, so the set a team has to track keeps growing.

Departures from a pricing page lag the deprecation page, and sometimes lead it. Our November 30 file still listed Claude Sonnet 4.5, collected in the early UTC hours of its scheduled retirement day, and Anthropic's pricing page marks retired models but not deprecated ones. grok-build-0.1 reached end of life on November 19 yet was still on xAI's page in our November 23 file. The deprecation page, not the pricing page, is the source to watch.

This adds a third step to a pattern we documented earlier. In [our 18-snapshot study of LLM price changes](/posts/llm-price-changes-2026/), list prices almost never moved on an existing ID; cuts arrived as new IDs. In [the frontier price-cut analysis](/posts/frontier-llm-price-cuts-2026/), the old flagships kept their old price while new IDs got the cut. Retirement closes the loop: the old ID is ended, by error or by reroute, and the migration the cheaper price was meant to encourage stops being optional.

## What to Do Before December 11

The practical response depends on which method you face. Five steps cover all four.

1. **Search your code and config for the December 11 IDs now.** That means `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `gpt-5-pro`, `o3` and `o3-pro`, plus their dated snapshots. Six months of notice still ends in a failed request on the day.

2. **Log the serving model on every response.** A reroute or same-ID swap is invisible unless you record what actually answered. Google's deprecation pages do not say whether the response reports the replacement's name, so check what your SDK returns before relying on it.

3. **Re-run your evaluations on rerouted IDs.** If you called gemini-2.5-pro or gemini-2.5-flash after December 1, your production traffic is already on 3.8 Flash or 3.5 Flash-Lite. Treat that as an unreviewed model change.

4. **Recompute January budgets for rerouted Gemini traffic.** Measure your input-to-output token ratio. Above 10 to 1, the rerouted 2.5 Pro workload costs more from January 1, 2027 than it did on 2.5 Pro.

5. **Watch deprecation pages, not just pricing pages.** Our [agents.jsonhouse.com](https://agents.jsonhouse.com/) alerts report weekly model and price changes from the same snapshots, up to seven days late; the providers' pages above are the real-time source.

If you run Claude through a cloud partner, check that platform's own dates. Anthropic's page says Sonnet 4.5 is still available on Amazon Bedrock as a deprecated model, because partner platforms set their own schedules.

## Limitations

The provider pages were read once, on December 3, 2026, through a fetch tool. OpenAI's and Google's pages were long enough that the tail of each was read as a summary rather than verbatim; every date and price in the tables above came from the verbatim portion, except the absence of standalone Gemini 2.5 entries on Google's pricing page, which rests on the summary and is not used in a table.

We did not call any retired or rerouted model to observe its behavior. The error code, routing and billing are as the providers state them. The 10-to-1 break-even covers standard context only, excludes cache writes and storage, and assumes Google bills a rerouted call exactly as a direct 3.8 Flash call, which its changelog says but we did not measure.

The turnover counts are based on pricing-page rows, not on the deprecation pages. A departure can be a rename, such as DeepSeek's move from `deepseek-v4-flash` to `deepseek-flash`, and our snapshot schedule has one gap, between October 26 and November 10.

## FAQ: LLM Model Retirements 2026

### What happens when you call a retired Claude model?

Anthropic's model deprecations page says requests to retired models fail, and on the Claude API the Messages API returns a 404 `not_found_error`. Claude Sonnet 4.5 was retired on Anthropic-operated platforms on November 30, 2026, with Claude Sonnet 5.5 named as the replacement. Amazon Bedrock still serves it as a deprecated model.

### Is Gemini 2.5 Pro still available in December 2026?

The model ID still answers, but not with Gemini 2.5 Pro. Since December 1, 2026, Google routes API requests for `gemini-2.5-pro` to `gemini-3.8-flash` and bills them at Gemini 3.8 Flash rates. Requests for `gemini-2.5-flash` route to `gemini-3.5-flash-lite` at its rates.

### When do gpt-5 and o3 stop working?

OpenAI's deprecations page lists December 11, 2026 as the shutdown date for gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-pro, o3 and o3-pro, including their dated snapshots. The notice went out on June 11, 2026. Recommended replacements are gpt-6.2-sol, gpt-6.1-terra and gpt-6-luna depending on the model.

### Will rerouted Gemini 2.5 Pro calls cost more?

In December they cost less: Gemini 3.8 Flash lists at $0.75/$3.75 per million tokens against $1.25/$10.00 for 2.5 Pro. On January 1, 2027, 3.8 Flash moves to $1.50/$7.50, so input becomes 20% dearer and output stays 25% cheaper. By our arithmetic, a workload with more than 10 input tokens per output token pays more than it did on 2.5 Pro.

### How much notice do LLM providers give before retiring a model?

Stated policies differ. OpenAI commits to at least 6 months for generally available models and 3 months for specialized variants. Anthropic commits to at least 60 days for publicly released models. Google's deprecations page calls its dates the earliest possible and states no minimum; the Gemini 2.5 Pro notice ran 29 days.
