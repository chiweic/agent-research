---
name: CBETA 電子佛典集成
url: https://cbetaonline.dila.edu.tw/
operator: 中華電子佛典協會 (CBETA)
tier_proposed: B
holding: none        # agent-demo runs a `cbeta` MCP (:8768) — its index's source/version not recorded
rights: ""           # to find — believed non-commercial, unverified
access: [web]
formats: [TEI-XML]   # 2nd-hand
citation_scheme: "canon + volume + text no. + page/register/line, e.g. T08n0235_p0749a01 — NOT yet verified at the site"
last_verified:       # NOT visited yet: www.cbeta.org redirects to cbeta.org, which is not on the network allowlist
---

# CBETA 電子佛典集成

**Not yet verified at the source.** `www.cbeta.org` redirects to `cbeta.org`, which is not
on this environment's allowlist; add it in the next batch.

## What it is

The main digital collection of the Chinese Buddhist canon, run by 中華電子佛典協會.
`[2nd-hand: dilabot.dila.edu.tw/tools]` `[2nd-hand: web search 2026-12-08]`

## Contents

`[2nd-hand: dilabot.dila.edu.tw/tools]` unless marked:
- Full canon text, readable by text number + 卷 + line numbers.
- **Modern collections inside CBETA:** 太虛大師全書 (`TX`), 呂澂佛學著作集 (`LC`),
  **印順法師佛學著作集 (`Y`)**, 演培法師全集 (`YP`).
- 校訂考證資料庫: ~51,000 revision records since late 2010.
- Gaiji (rare characters): ~32,000 (github.com/cbeta-org/cbeta_gaiji).
- 卍新纂續藏經 and supplementary canons (嘉興藏, 房山石經, 趙城金藏, 永樂北藏)
  `[2nd-hand: web search 2026-12-08]`.
- CBETA Online links 高麗藏 page images since 2024.R2 `[2nd-hand: archive2.cbeta.org/node/6503]`.

## How a passage is cited

Canon line numbers (DILAbot cites e.g. "T1578, 271c22–272c10" — canon T, text 1578, page
271, register c, line 22) `[2nd-hand: dilabot.dila.edu.tw/tools]`. The full linehead
format is to verify.

This is exactly what agent-demo's `cbeta` index lacks: its chunks carry `book_title`
but no `work`/`juan`, so no canonical locator (`../sources.md`).

## Access

CBETA Online (web reader + search); a GitHub organisation (`cbeta-org`). Bulk XML
download and API — to verify.

## Rights

**To find, quoted from CBETA's own site.**

## Relevance to our missions

Tier B, full text, authoritative for the canon's own voice and — via `Y`, `TX`, `LC`, `YP` —
for those modern masters' voices. The landing point for every scripture link in tracing.

## Relations

- Read by DILAbot from DILAbot's own index.
- Contains 印順's collection — may make a separate "yinshun" acquisition unnecessary.
- agent-demo `cbeta` MCP (:8768): source data and version unknown; locator re-ingest needed.

## Open questions

1. Licence terms (verbatim).
2. Bulk download / API: format, version, update cadence.
3. Exact linehead format.
4. Which CBETA release agent-demo's index came from.

## Visit log
| date | what was read | what changed |
|---|---|---|
| 2026-12-08 | (blocked: cbeta.org not allowlisted) | page created from second-hand sources |
