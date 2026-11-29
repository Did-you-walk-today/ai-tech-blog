#!/usr/bin/env python3
"""Same text, different token counts: measure how many tokens each provider's tokenizer uses for one fixed corpus.

Plan: _plans/2026-11-29-tokenizer-measurement-plan.md (M1-M5 approved 2026-11-29). Manual, attended runs only.

  python3 .claude/hooks/tokenizer_probe.py build    # corpus from our own texts (NFC, LF, sha256). No network.
  python3 .claude/hooks/tokenizer_probe.py plan     # requests and cost estimate. No network. (default)
  python3 .claude/hooks/tokenizer_probe.py selftest # checks normalization and overhead math. No network.
  python3 .claude/hooks/tokenizer_probe.py measure --provider anthropic|openai|google [--one] [--models a,b] [--cap 3]
  python3 .claude/hooks/tokenizer_probe.py report   # summary.json from cached results. No network.

measure is the only command that touches the network. Keys come from ANTHROPIC_API_KEY, OPENAI_API_KEY and
GOOGLE_API_KEY (or GEMINI_API_KEY) and are never printed or written. Every answer is cached in results.jsonl, so a
rerun never pays twice. A 400/403/404 on a model is recorded and that model is skipped. Stdlib only.
"""
import argparse, glob, hashlib, json, os, re, sys, time, unicodedata, urllib.error, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "_plans", "tokenizer-corpus")   # gitignored until the corpus is published with the post
RESULTS = os.path.join(OUT, "results.jsonl")
PROVIDERS = ("anthropic", "openai", "google")              # API measurement (main table); DeepSeek/Mistral are offline (M4)
BILLING_UNKNOWN = ("openai", "google")                     # docs state no price for their count endpoints (2026-11-29)
PROBE_A = "a"                                              # format overhead: count("a") - 1 (an empty text is refused)


def normalize(text):
    """NFC, LF line ends, no trailing spaces on lines, one final newline removed."""
    text = unicodedata.normalize("NFC", text.replace("\r\n", "\n").replace("\r", "\n"))
    return "\n".join(line.rstrip() for line in text.split("\n")).strip("\n")


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def body(md):
    """Markdown without front matter."""
    return re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)


def prose(md):
    """Paragraph text only: no code fences, tables, images, HTML comments or liquid tags."""
    md = re.sub(r"```.*?```", "", md, flags=re.S)
    md = re.sub(r"<!--.*?-->|\{%.*?%\}", "", md, flags=re.S)
    keep = [l for l in md.split("\n") if not l.lstrip().startswith(("|", "![", ">"))]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(keep))


def sections(md, titles):
    """The given headings (prefix match) with their text, in the order asked for."""
    parts = re.split(r"(?m)^(#{2,3} .*)$", md)
    out = []
    for t in titles:
        for i in range(1, len(parts), 2):
            if parts[i].lstrip("# ").startswith(t):
                out.append(parts[i] + "\n" + parts[i + 1])
                break
        else:
            raise SystemExit(f"heading not found: {t}")
    return "\n\n".join(out)


def cut(text, limit, sep="\n\n"):
    """At most `limit` characters, ending on a separator boundary."""
    if len(text) <= limit:
        return text
    i = text[: limit + len(sep)].rfind(sep)  # a separator that starts at or before the limit
    return text[:i] if i > 0 else text[:limit]


def corpus():
    """Our own texts only (M1). T2 pairs Korean and English sections on the same subjects: parallel, not translations."""
    post = body(read("_posts/2026-11-23-llm-price-changes-2026.md"))
    data = json.loads(read("_data/2026-11-23-llm-price-changes-2026.json"))
    pricing = body(read("_posts/2026-07-17-llm-api-pricing-2026.md"))
    mixed = body(read("_posts/2026-08-29-claude-code-plugins-mcp-2026.md"))
    fence = mixed.find("```")
    texts = {
        "T1_en_prose": cut(prose(post), 4000),
        "T2_ko_policy": cut(prose(sections(read("DATA_POLICY.md"), ["1. 이용 조건", "2. 라이선스", "4. 우리가 지키는 것", "5. 프라이버시", "6. 서술 규칙"])), 2500),
        "T2_en_policy": cut(prose(sections(read("data-policy.md"), ["Attribution is required", "No licence is declared", "What we commit to", "Privacy rules", "How we write"])), 2500),
        "T3_code": cut(read(".claude/hooks/link_graph.py"), 4000, "\n"),
        "T4_json": cut(json.dumps({k: data[k] for k in ("key_facts", "faq_summary", "attribution")}, indent=2, ensure_ascii=False), 4000, "\n"),
        "T5_md_table": cut("\n".join(l for l in pricing.split("\n") if l.startswith("|")), 2000, "\n"),
        "T6_mixed": cut(mixed[max(0, fence - 1500):], 3000),
    }
    return {k: normalize(v) for k, v in texts.items()}


def manifest():
    with open(os.path.join(OUT, "manifest.json"), encoding="utf-8") as f:
        return json.load(f)


def cmd_build(_):
    os.makedirs(OUT, exist_ok=True)
    texts = corpus()
    texts["P_a"] = PROBE_A
    texts["P_T1x2"] = texts["T1_en_prose"] + "\n" + texts["T1_en_prose"]  # cross-check of the overhead
    entries = []
    for tid, t in texts.items():
        with open(os.path.join(OUT, f"{tid}.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(t)
        entries.append({"id": tid, "chars": len(t), "utf8_bytes": len(t.encode("utf-8")), "sha256": hashlib.sha256(t.encode("utf-8")).hexdigest()})
    with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "normalization": "NFC, LF", "texts": entries}, f, indent=2)
    for e in entries:
        print(f"{e['id']:14} {e['chars']:6} chars {e['utf8_bytes']:6} bytes  {e['sha256'][:12]}")


def snapshot():
    path = sorted(glob.glob(os.path.join(ROOT, "_data", "pricing_history", "*.json")))[-1]
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    return d.get("snapshot_date", os.path.basename(path)[:10]), d["models"]


def models_for(provider, only=None):
    _, models = snapshot()
    ms = [m for m in models if m["provider"] == provider]
    return [m for m in ms if not only or m["model"] in only]


def cmd_plan(_):
    date, _ = snapshot()
    texts = manifest()["texts"]
    chars = sum(t["chars"] for t in texts)
    print(f"snapshot {date}, {len(texts)} texts, {chars} chars per model")
    total = 0.0
    for p in PROVIDERS:
        ms = models_for(p)
        est = sum(chars / 4 / 1e6 * m["input_per_1m"] for m in ms) if p in BILLING_UNKNOWN else 0.0
        total += est
        print(f"{p:10} {len(ms):3} models  {len(ms) * len(texts):4} requests  est. ${est:.2f}{'  (billing not stated: run --one first)' if p in BILLING_UNKNOWN else '  (free per docs)'}")
    print(f"estimated ceiling if counted as input: ${total:.2f}")


# ---- network (measure only) ----

def key_for(provider):
    names = {"anthropic": ["ANTHROPIC_API_KEY"], "openai": ["OPENAI_API_KEY"], "google": ["GOOGLE_API_KEY", "GEMINI_API_KEY"]}[provider]
    for n in names:
        if os.environ.get(n):
            return os.environ[n]
    raise SystemExit(f"set {' or '.join(names)} in this terminal first")


def request(provider, model, text, key):
    if provider == "anthropic":
        url, headers = "https://api.anthropic.com/v1/messages/count_tokens", {"x-api-key": key, "anthropic-version": "2023-06-01"}
        payload, pick = {"model": model, "messages": [{"role": "user", "content": text}]}, lambda r: r["input_tokens"]
    elif provider == "openai":
        url, headers = "https://api.openai.com/v1/responses/input_tokens", {"authorization": f"Bearer {key}"}
        payload, pick = {"model": model, "input": text}, lambda r: r["input_tokens"]
    else:  # key in a header, never in the URL
        url, headers = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:countTokens", {"x-goog-api-key": key}
        payload, pick = {"contents": [{"parts": [{"text": text}]}]}, lambda r: r["totalTokens"]
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={**headers, "content-type": "application/json"}, method="POST")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as res:
                return {"tokens": pick(json.load(res))}
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            return {"error": e.code, "detail": e.read()[:200].decode("utf-8", "replace")}
    return {"error": 429}


def cached():
    if not os.path.exists(RESULTS):
        return {}
    with open(RESULTS, encoding="utf-8") as f:
        rows = [json.loads(l) for l in f if l.strip()]
    return {(r["provider"], r["model"], r["sha256"]): r for r in rows}


def cmd_measure(a):
    key = key_for(a.provider)
    texts = manifest()["texts"]
    seen = cached()
    ms = models_for(a.provider, a.models.split(",") if a.models else None)
    if a.one:  # billing check: one tiny request on the cheapest model
        ms, texts = [min(ms, key=lambda m: m["input_per_1m"])], [t for t in texts if t["id"] == "P_a"]
    spent = 0.0
    with open(RESULTS, "a", encoding="utf-8", newline="\n") as out:
        for m in ms:
            for t in texts:
                k = (a.provider, m["model"], t["sha256"])
                if k in seen:
                    if "error" in seen[k]:
                        break
                    continue
                cost = t["chars"] / 4 / 1e6 * m["input_per_1m"] if a.provider in BILLING_UNKNOWN else 0.0
                if spent + cost > a.cap:
                    print(f"stopping: estimated ${spent + cost:.2f} would pass the ${a.cap} cap")
                    return
                with open(os.path.join(OUT, f"{t['id']}.txt"), encoding="utf-8") as f:
                    res = request(a.provider, m["model"], f.read(), key)
                spent += cost
                row = {"provider": a.provider, "model": m["model"], "text": t["id"], "sha256": t["sha256"],
                       "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), **res}
                out.write(json.dumps(row) + "\n")
                out.flush()
                print(f"{m['model']:30} {t['id']:14} {res.get('tokens', res.get('error'))}")
                if "error" in res:  # access-limited, retired or unsupported: record and move on (M-fix 3)
                    break
                time.sleep(0.3)


def overheads(counts):
    """Format overhead two ways: count('a') - 1, and 2*count(T1) - count(T1 + '\\n' + T1) + 1 (assumes '\\n' is 1 token)."""
    o_a = counts["P_a"] - 1 if "P_a" in counts else None
    o_dbl = 2 * counts["T1_en_prose"] - counts["P_T1x2"] + 1 if {"T1_en_prose", "P_T1x2"} <= counts.keys() else None
    return o_a, o_dbl


def cmd_report(_):
    date, models = snapshot()
    price = {(m["provider"], m["model"]): m["input_per_1m"] for m in models}
    texts = {t["id"]: t for t in manifest()["texts"]}
    by_model = {}
    for r in cached().values():
        by_model.setdefault((r["provider"], r["model"]), {})[r["text"]] = r
    rows = []
    for (p, model), rs in sorted(by_model.items()):
        counts = {t: r["tokens"] for t, r in rs.items() if "tokens" in r}
        o_a, o_dbl = overheads(counts)
        row = {"provider": p, "model": model, "overhead_a": o_a, "overhead_doubling": o_dbl,
               "overhead_disagree": o_a is not None and o_dbl is not None and abs(o_a - o_dbl) > 2,
               "errors": {t: r["error"] for t, r in rs.items() if "error" in r}, "texts": {}}
        for tid, n in counts.items():
            if tid.startswith("P_") or o_a is None:
                continue
            tok, t = n - o_a, texts[tid]
            row["texts"][tid] = {"tokens": tok, "per_1k_chars": round(tok / t["chars"] * 1000, 1), "per_1k_bytes": round(tok / t["utf8_bytes"] * 1000, 1),
                                 "usd_per_1m_chars": round(tok / t["chars"] * price.get((p, model), 0), 4)}
        rows.append(row)
    with open(os.path.join(OUT, "summary.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"snapshot_date": date, "models": rows}, f, indent=2)
    print(f"{len(rows)} models -> {os.path.join(OUT, 'summary.json')}")


def cmd_selftest(_):
    assert normalize("a\r\nb \r\n") == "a\nb"
    assert normalize("한") == "한"  # decomposed Hangul composes under NFC
    assert cut("aa\n\nbb\n\ncc", 7) == "aa\n\nbb"
    # count = overhead + tokens; overhead 7, "a" is 1 token, T1 is 100 tokens, "\n" 1 token
    assert overheads({"P_a": 8, "T1_en_prose": 107, "P_T1x2": 208}) == (7, 7)
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    for n in ("build", "plan", "report", "selftest"):
        sub.add_parser(n)
    m = sub.add_parser("measure")
    m.add_argument("--provider", required=True, choices=PROVIDERS)
    m.add_argument("--models")
    m.add_argument("--one", action="store_true", help="one tiny request on the cheapest model, to check billing")
    m.add_argument("--cap", type=float, default=3.0, help="stop before the estimated spend passes this (USD)")
    a = ap.parse_args()
    {"build": cmd_build, "plan": cmd_plan, "report": cmd_report, "selftest": cmd_selftest, "measure": cmd_measure}.get(a.cmd or "plan")(a)
