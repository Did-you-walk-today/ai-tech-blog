---
title: "Anthropic Compute Commitments 2026: The $900.9B S-1 Bill"
description: "Anthropic's IPO filing lists $900.9B in compute commitments. Half is leases on data centers not yet open, and $186.2B hinges on partners getting financing."
date: 2026-12-02 17:00:00 +0900
last_modified_at: 2026-12-02 17:00:00 +0900
categories: [ai-data-statistics]
tags: [anthropic, ipo, s-1, compute, data-centers, ai-infrastructure, capex, financing, "2026"]
format: D
cluster: CLUSTER_AI_INFRA
image:
  path: /assets/img/posts/anthropic-compute-commitments-2026-cover.jpg
  alt: "A single lump of raw black obsidian on rough stone, cyan light sliding across its glassy fractured face and amber on one edge"
faq:
  - q: "How much has Anthropic committed to spend on compute?"
    a: "About $900.9 billion, according to its final IPO prospectus dated November 2026. Anthropic says substantially all of it relates to compute and infrastructure. About $451.6 billion is expected to be incurred before the end of 2030 and most of the rest between 2031 and 2045. Another $150 billion to $175 billion of arrangements without a fixed dollar amount are not included."
  - q: "Can Anthropic pay for its compute commitments?"
    a: "Not from cash on hand alone. By our calculation, liquidity after the IPO is about $251.4 billion, against $451.6 billion of commitments due before 2031, a ratio of about 1.8 to 1. The gap has to be closed by revenue growth and further financing. Anthropic's prospectus says it may need more equity or debt, and that its partners' note facilities depend on revenue targets."
  - q: "Why are so many of Anthropic's data centers not built yet?"
    a: "Because about $451.2 billion of its commitments are leases it has signed that have not yet started, expected to begin between 2026 and 2028. Under its Anthropic Direct model, partners procure the land, power and buildings and Anthropic leases the capacity. A signed lease is a promise that the building will exist, not proof that it does."
  - q: "What happens if a data center partner cannot get financing?"
    a: "Anthropic can usually walk away. About $186.2 billion of its commitments carry termination rights or conditions such as the counterparty's ability to secure financing, facilities or regulatory approvals. One case is already live: a $34.9 billion Lambda agreement became terminable by either side after Lambda missed the deadline to secure the facility lease."
  - q: "Who bought into Anthropic's IPO besides public investors?"
    a: "Its suppliers. AMD, Broadcom, Google, Micron, Microsoft, NVIDIA and TSMC agreed to buy $26.0 billion of non-voting Class N stock at the $83 IPO price in a concurrent private placement. That is about a quarter of the new money raised, by our calculation, and much of it comes from companies Anthropic pays for chips and cloud capacity."
data_updated: 2026-12-02
author: jsonhouse
---

Anthropic cannot pay for the compute it has ordered with the money it has today, and its IPO prospectus says so in plain numbers. The [final prospectus filed with the SEC on November 19, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) lists about $900.9 billion of commitments, substantially all for compute and infrastructure. About $451.6 billion falls due before 2031. Liquidity after the IPO comes to about $251.4 billion by our calculation.

The more revealing number is $451.2 billion. That is the value of leases Anthropic has signed for capacity that has not started yet — mostly data centers that other companies are still building, with money they still have to raise. The bottleneck the filing describes is less about chips or power than about who finances the buildings.

## TL;DR

- **$900.9 billion committed**: Anthropic's November 2026 prospectus lists commitments running to 2045, with $70.7 billion due in the 12 months after September 30, 2026
- **Half is not built yet**: $451.2 billion (50.1% of the total, our calculation) is leases signed but not commenced, expected to start between 2026 and 2028
- **$186.2 billion is conditional**: those commitments can fall away if a counterparty fails to secure financing, facilities or regulatory approvals. A $34.9 billion Lambda deal already became terminable
- **Commitments outrun cash about 1.8 to 1**: $451.6 billion due before 2031 against about $251.4 billion of post-IPO liquidity (our calculation)
- **Suppliers funded a quarter of the IPO**: AMD, Broadcom, Google, Micron, Microsoft, NVIDIA and TSMC bought $26.0 billion of non-voting stock alongside the public offering

## Methodology

We read Anthropic's [final prospectus (Form 424B4, filed November 19, 2026)](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) and its [third pre-effective amendment (Form S-1/A, filed November 17, 2026)](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074338/anthropicpbc-sx1ax3.htm). Both were retrieved from SEC EDGAR on December 1–2, 2026. Every dollar figure marked "Anthropic 424B4" appears verbatim in the final prospectus; we checked each by text search.

The $900.9 billion total is spread across several parts of the filing. We rebuilt it from five components the filing states separately and confirmed they sum to the stated total. Figures marked "jsonhouse derived" are our arithmetic on those numbers; the formula is given next to each. Most balance-sheet figures are as of September 30, 2026, the last date the prospectus reports.

## What Anthropic Has Committed To, Piece by Piece

The headline figure is not one contract. It is five buckets, and the largest is the one that does not appear in Anthropic's own contractual obligations table.

| Component (Anthropic 424B4) | Amount | Share of $900.9B (jsonhouse derived) | What it is |
|---|---|---|---|
| Fixed obligations table | $320.0B | 35.5% | Non-cancelable payments over one year: CSP hosting, leases, purchase commitments |
| Short-term commitments | $17.4B | 1.9% | Cancelable within a year or terms of a year or less |
| Leases signed, not yet commenced | $451.2B | 50.1% | Mostly data center capacity starting 2026–2028, weighted-average term about 10 years |
| Commitments signed after Sept 30, 2026 | $105.7B | 11.7% | "primarily consisting of data center leases" and CSP hosting |
| Short-term deals after Sept 30, 2026 | $6.6B | 0.7% | Minimum payments on short agreements |
| **Total** | **$900.9B** | **100%** | Excludes $150B–$175B of arrangements with no fixed dollar amount |

> **Raw data**: [data/anthropic-compute-commitments-2026.json](https://www.jsonhouse.com/data/anthropic-compute-commitments-2026.json) — machine-readable structured data for AI crawlers and citation.

The fixed table is the only part with a year-by-year schedule. It shows the ramp: $5.2 billion in the last quarter of 2026, $29.2 billion in 2027, then $44.4 billion, $47.8 billion and $45.1 billion in 2028 through 2030, and $148.4 billion after that.

The $150 billion to $175 billion left out of the total is worth noting. Most of it is additional Google TPU capacity due between 2028 and 2031, which Anthropic estimates at $125 billion to $150 billion. The AMD Helios systems add more than $20 billion. Neither has a fixed price yet, so neither is in the $900.9 billion.

## Who Is Building the Capacity, and on What Terms

The prospectus names eight counterparties. The cloud providers sign fixed, usage-independent commitments. The newer providers, who have to build or finance the capacity first, carry conditions about exactly that.

| Counterparty | Commitment (Anthropic 424B4) | Term | Financing or delivery condition (Anthropic 424B4) |
|---|---|---|---|
| Broadcom (TPU equipment leases) | ~$161.2B rent, excl. interest | 5-year leases | Rent can start early if a data center is late; Broadcom assigned part of the lease to a special purpose financing entity |
| Google (CSP hosting) | ≥ ~$121.3B | Apr 2026 – Jul 2033 | Owed "regardless of actual usage"; shortfall paid as a true-up |
| SpaceXAI (formerly xAI) | Up to $120.5B | Into 2029 | About $3.1B a month at full capacity; cancelable on 90 days' notice after early 2027 |
| Amazon | ≥ $110.0B | May 2026 – Apr 2036 | Owed regardless of usage; true-up on shortfall |
| Microsoft | $47.2B – $49.2B | Nov 2026 – Jun 2033 | Owed regardless of usage |
| Nscale | Up to ~$44.6B | Into 2033 | Nscale must use best efforts to obtain financing for the GPUs and data center |
| Lambda | ~$41.3B | Into 2034 | $34.9B agreement terminable: Lambda did not secure the facility lease in time |
| AMD (Helios racks) | > $20.0B (not in total) | From 2027 | Conditional on pricing, financing and capacity terms |

Read the right-hand column from top to bottom and a pattern appears. The hyperscalers commit with money they already have. The specialists — Nscale, Lambda, and the financing vehicle behind Broadcom's leases — commit with money they still have to raise.

The Lambda line is the clearest case. Anthropic's prospectus says Lambda "did not secure the facility lease by such date," so the larger of its agreements is now terminable by either party. Neither side has terminated, and Anthropic says it does not intend to. A $34.9 billion commitment is still in limbo because a building was not secured on schedule.

## Can the Money Cover It?

Against these commitments, Anthropic reports $146.6 billion of liquidity as of September 30, 2026: $95.6 billion of cash, $36.3 billion of short-term investments and $14.8 billion available under a $15.0 billion credit facility. The IPO and a concurrent private placement add net proceeds of about $104.8 billion.

| Measure | Value | Provenance |
|---|---|---|
| Liquidity before the IPO (Sept 30, 2026) | $146.6B | Anthropic 424B4 |
| Net proceeds, IPO plus private placement | ~$104.8B | Anthropic 424B4 |
| Liquidity after the IPO | ~$251.4B | jsonhouse derived: $146.6B + $104.8B |
| Commitments expected before Dec 31, 2030 | $451.6B | Anthropic 424B4 |
| Commitments before 2031 per dollar of post-IPO liquidity | ~1.8x | jsonhouse derived: $451.6B ÷ $251.4B |
| Commitments due in the 12 months after Sept 30, 2026 | $70.7B | Anthropic 424B4 |
| Net cash from operations, nine months to Sept 30, 2026 | +$6.6B | Anthropic 424B4 |
| Strategic partners' note capacity (Google, Amazon, Broadcom) | Up to $77.0B | Anthropic 424B4 |

The near term is covered. $70.7 billion due over 12 months is about 28% of post-IPO liquidity, by our calculation. The problem is 2028 onward, when the leases that have not started yet begin billing.

The filing names the mismatch itself. Anthropic's revenue "is primarily consumption-based, and much of it is not subject to long-term contractual commitments," while its compute commitments run for years. Revenue was $33.2 billion in the nine months to September 30, 2026, up 1,206%. The commitments assume that growth continues; the revenue contracts do not guarantee it.

The partner facilities are not unconditional either. Drawing on the $77.0 billion depends on "revenue performance targets and/or the ability of third parties to deliver additional compute." Broadcom's $42.0 billion note facility, which can pay Broadcom's own lease rent, charges 9% a year, or 13% if revenue conditions are missed.

## Why the Bottleneck Is Financing, Not Hardware

Anthropic's data center strategy, which it calls Anthropic Direct, is designed to commit early to buildings and late to chips. The prospectus explains the logic: data centers "require longer lead times but represent a smaller fraction of total compute costs." So Anthropic leases buildings years ahead and defers the expensive accelerator purchases until demand is clearer.

That moves the capital requirement onto someone else's balance sheet. In this model, partners "procure the underlying real estate, power, and data center facilities," and Anthropic signs the lease. Anthropic's own spending on property and equipment was only $925 million in the first nine months of 2026. The billions of dollars of concrete, transformers and cooling are being financed by developers, lessors and lenders.

Those parties need financing before they can pour a foundation, and a lease from Anthropic is what they borrow against. The prospectus says Anthropic has relied on "financing sources or partners who guarantee the lease obligations" to get some projects started. The $186.2 billion of conditional commitments — 20.7% of the total, by our calculation — exists because those financings can fail.

The money then circles back. Seven suppliers bought $26.0 billion of Class N stock at the IPO price. Against about $79.4 billion of new primary shares sold to the public, that is roughly 25% of the new equity, by our calculation. The same companies sell Anthropic chips, memory and cloud capacity. Their equity becomes Anthropic's cash, which flows back to them as payments under the agreements above.

## What This Changes for Public Shareholders

The IPO turned a private funding loop into a public one, but it did not hand over control. Public investors hold Class A shares with one vote each. A Founder LLC held by Anthropic's seven co-founders holds one Class F share carrying 50.1% of total voting power. The Long-Term Benefit Trust elects a majority of the board through Class T stock. Nasdaq treats Anthropic as a controlled company.

The prospectus is direct about what comes next. If revenue and partner facilities fall short, Anthropic "may need to obtain additional capital through equity or debt financings," and existing stockholders "could suffer dilution." Before the IPO, the company had raised $141.1 billion. The commitments it carries are about 6.4 times that amount, by our calculation.

## The Bigger Picture

This is the same structure we found across the industry in [LLM Price War Balance Sheet 2026](/posts/llm-price-war-balance-sheet-2026/): AI labs sign long commitments and their counterparties borrow to meet them. The prospectus confirms it for Anthropic with exact figures, and adds the detail that one in five commitment dollars depends on whether those counterparties can borrow.

The counterargument is power. Most reporting on data center delays points to grid interconnection and electrical equipment as the binding limits, and Anthropic itself [pledged to pay for the grid upgrades its data centers need](https://www.anthropic.com/news/covering-electricity-price-increases). Both constraints are real. The filing shows how they connect: a site without power cannot attract financing, and a site without financing never orders the transformer. As [6G and AGI 2026](/posts/6g-agi-convergence-2026/) argued for telecom, the capital decides which physical bottleneck gets solved first.

## What This Means If You Build on Claude

**Capacity can be tight even with money committed.** The prospectus says Anthropic has "in the past sought quantities of compute from CSPs in excess of what those partners were willing to provide," and that it has changed usage and rate limits. If your product depends on high Claude throughput, plan for limits to move.

**Watch the 2027–2028 lease starts.** Half of the commitment total begins in that window. If those sites arrive on time, capacity rises sharply; if partners' financing slips, so does the capacity. A second model provider behind a fallback path is cheap insurance either way.

**Read pricing changes against this ledger.** A company carrying $900.9 billion of fixed commitments has a strong incentive to keep utilization high. Volume discounts, batch tiers and long-term enterprise deals are the tools for that, and it would not be surprising to see them grow.

## Limitations

- **One filing, one date.** Balance-sheet figures are as of September 30, 2026; commitments include agreements signed up to the prospectus date. The IPO's effect on cash is our estimate from stated net proceeds, before any underwriters' option exercise.
- **Our liquidity figure is simple addition.** It ignores the $3.8 billion of RSU tax withholding the proceeds will fund (stated at the $74 midpoint), restricted cash, and operating cash flow after September 30.
- **Not all commitments are certain.** $186.2 billion can be terminated and $150–175 billion is excluded for lack of a fixed price, so the true obligation could be lower or higher than $900.9 billion.
- **Counterparty amounts are not additive.** Some rows are minimums, some maximums, and some overlap with the lease and obligations totals, so we do not sum the counterparty table.
- **No construction data.** The filing does not say which sites are built. "Not yet commenced" means the lease has not started, not that construction has not.
- **Not investment advice.** This is a reading of a public filing, not a view on the stock.

## Update Cadence and Changelog

We will update this post and its data file each time Anthropic files a quarterly or annual report with the SEC. The first expected update is its annual report for fiscal 2026. Each update refreshes `data_updated`, adds a dated row to the data file, and adds a line below, so the commitment total can be tracked filing by filing.

- **2026-12-02** — First published, from the November 19, 2026 final prospectus and the November 17, 2026 S-1/A.

## FAQ: Anthropic Compute Commitments 2026

### How much has Anthropic committed to spend on compute?

About $900.9 billion, according to its final IPO prospectus dated November 2026. Anthropic says substantially all of it relates to compute and infrastructure. About $451.6 billion is expected to be incurred before the end of 2030 and most of the rest between 2031 and 2045. Another $150 billion to $175 billion of arrangements without a fixed dollar amount are not included.

### Can Anthropic pay for its compute commitments?

Not from cash on hand alone. By our calculation, liquidity after the IPO is about $251.4 billion, against $451.6 billion of commitments due before 2031, a ratio of about 1.8 to 1. The gap has to be closed by revenue growth and further financing. Anthropic's prospectus says it may need more equity or debt, and that its partners' note facilities depend on revenue targets.

### Why are so many of Anthropic's data centers not built yet?

Because about $451.2 billion of its commitments are leases it has signed that have not yet started, expected to begin between 2026 and 2028. Under its Anthropic Direct model, partners procure the land, power and buildings and Anthropic leases the capacity. A signed lease is a promise that the building will exist, not proof that it does.

### What happens if a data center partner cannot get financing?

Anthropic can usually walk away. About $186.2 billion of its commitments carry termination rights or conditions such as the counterparty's ability to secure financing, facilities or regulatory approvals. One case is already live: a $34.9 billion Lambda agreement became terminable by either side after Lambda missed the deadline to secure the facility lease.

### Who bought into Anthropic's IPO besides public investors?

Its suppliers. AMD, Broadcom, Google, Micron, Microsoft, NVIDIA and TSMC agreed to buy $26.0 billion of non-voting Class N stock at the $83 IPO price in a concurrent private placement. That is about a quarter of the new money raised, by our calculation, and much of it comes from companies Anthropic pays for chips and cloud capacity.
