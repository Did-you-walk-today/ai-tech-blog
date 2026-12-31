---
layout: page
title: "AI Crawler Observatory"
description: "First-party measurement of the AI agents that read jsonhouse.com: which crawlers arrive, which forge their identity, and whether llms.txt and structured data are actually consumed."
icon: fas fa-satellite-dish
order: 7
published: true
---

<p>Every other page on this site reports what someone else published. This one reports what we measured ourselves — a Cloudflare Worker in front of the origin records every AI crawler, answer-engine fetch, and machine-endpoint read, and those logs become the datasets below.</p>

<p>The questions this section exists to answer: does anything actually read <code>llms.txt</code>, does publishing machine-readable JSON get it consumed, how much traffic do AI answers send back, and how often does a request wearing a crawler's name turn out not to be that crawler.</p>

{% include hub-post-list.html category="ai-crawler-observatory" %}

## How the measurements were made

The Worker records three kinds of request: known AI crawler user agents, visits referred by AI answer surfaces, and any read of `/data/`, `/api/`, or `/llms.txt`. Ordinary human page views are not recorded, and raw IP addresses are never stored.

Both posts use the same 20-day window, 2026-07-25 to 2026-08-13. Cloudflare's verified-bot signal was recorded only from 2026-08-09, so the figures on verified identity rest on a four-day part of that window. This is a full count of one small site, not a sample of the web.

## How the posts differ

- [AI Crawler Traffic 2026](/posts/ai-crawler-traffic-2026/) is the measurement itself: which agents came, how often, how much of the traffic was forged, and whether `llms.txt` was read.
- [AI Agent Payments 2026](/posts/ai-agent-payments-crawl-toll-2026/) puts a price on that same traffic. The request counts are measured, but the per-request prices are our own assumptions, not Cloudflare quotes. It also lists what Cloudflare had and had not shipped as of 2026-08-17.
