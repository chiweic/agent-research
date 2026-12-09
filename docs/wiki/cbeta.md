---
name: CBETA 電子佛典集成
url: https://cbeta.org/
operator: 財團法人佛教電子佛典基金會 (CBETA Foundation) — since 2023-08-07, succeeding 中華電子佛典協會
tier_proposed: B
holding: none        # agent-demo runs a `cbeta` MCP (:8768) — its source release not recorded
rights: "本資料庫之使用限定於個人或團體非營利性用途 … 未特別說明處皆採用「Creative Commons 姓名標示-非商業性-相同方式分享 4.0 國際授權條款」釋出 — EXCEPT 類別 B (see Rights)"
access: [web, desktop-app, ebook, bulk-download, github]
formats: [TEI-XML P5]   # github.com/cbeta-org/xml-p5
citation_scheme: "canon line numbers, e.g. T1578, 271c22 (text 1578, page 271, register c, line 22) — format guide at cbeta.org/text-format-guide, not yet read"
last_verified: 2026-12-08
---

# CBETA 電子佛典集成

## What it is

> 「CBETA 電子佛典集成」是本會多年致力數位化佛教文獻的成果，收錄《大正新脩大藏經》、
> 《卍續藏》、《嘉興藏》等重要漢譯佛典，以及近代新增文獻與經錄。`[site 2026-12-08]`

Run since 2023-08-07 by **財團法人佛教電子佛典基金會**, which took over all work and
rights of 中華電子佛典協會 `[site 2026-12-08]`. Current data release **2026.R3**
`[site 2026-12-08]`. **CBETA Online is developed and maintained by 法鼓文理學院**
`[site 2026-12-08]`.

## Contents

From the copyright page, by licence class `[site 2026-12-08]`:

**類別 A — open under CC BY-NC-SA 4.0:**
- 《大正新脩大藏經》 vols 1–85 · 《卍新纂續藏經》 vols 1–90
- 歷代藏經補輯: 《嘉興大藏經》 1–40, 《房山石經》, 《趙城金藏》, 《永樂北藏》 …
- 國家圖書館善本佛典 · 《漢譯南傳大藏經》 (元亨寺) 1–70
- 近代新編: 《藏外佛教文獻》, 《正史佛教資料類編》, 《北朝佛教石刻拓片百品》,
  《大藏經補編》 1–36, 《中國佛寺史志彙刊》, 《中國佛寺志叢刊》

**類別 B — NOT under the CC licence:**

| collection | copyright holder |
|---|---|
| 《印順法師佛學著作集》 (`Y`) | 印順文教基金會 |
| 《太虛大師全書》 (`TX`) | 印順文教基金會 |
| 《呂澂佛學著作集》 (`LC`) | 呂應中等 |
| 《演培法師全集》 (`YP`) | 演培法師全集出版委員會 |

Also: a revision database (校訂考證資料庫), gaiji database, catalogue database,
a "to be included" list, and a CBETA 諮詢委員會 (since 2024-08) reviewing new modern
collections `[site 2026-12-08]`. Counts (texts, characters) are on the home page but
rendered by script — not captured.

## How a passage is cited

Canon line numbers (e.g. DILAbot cites "T1578, 271c22–272c10") `[2nd-hand: dilabot]`.
CBETA publishes a text format guide (`/text-format-guide`) — **not yet read**.

This is the locator agent-demo's `cbeta` index lacks (chunks have `book_title`, no
`work`/`juan`).

## Access

`[site 2026-12-08]`: CBETA Online (web, by DILA) · CBReader desktop (Windows, Mac) ·
e-books · USB edition · **open data on GitHub** (`github.com/cbeta-org`, incl.
`xml-p5`). 「資料庫及閱藏系統完全可免費下載」.

## Rights

`[site 2026-12-08]`, 版權宣告, quoted:

> 本資料庫之使用限定於個人或團體非營利性用途。
> 將本資料庫以網路、光碟或其它媒體再傳播、節錄引用及再加工發行時，以不改變實質內容為原則，並需於成品附上本說明及版本資訊…
> 除下方「二、底本來源與授權分類」中特別註明不適用之文獻外，本資料庫未特別說明處皆採用「Creative Commons 姓名標示-非商業性-相同方式分享 4.0 國際授權條款」釋出。
> 若您有超出本站 CC 授權範圍之外的利用需求（如商業利用或改作），請逕洽各著作權人或原出版單位

**Consequences**
- 類別 A: usable non-commercially with attribution, share-alike, and the version info
  attached. Whether the research site counts as non-commercial should be confirmed.
- **類別 B: the modern masters (印順, 太虛, 呂澂, 演培) need permission from their own
  copyright holders.** This **corrects** an earlier note (inventory, `../sources.md`)
  that 印順's collection "comes with CBETA under CBETA's terms". It does not.
  For 印順 and 太虛 the holder is **印順文教基金會**.

## Relevance to our missions

Tier B, the landing point for every scripture link in tracing, and — with permission —
the source for 印順/太虛/呂澂/演培 voices.

## Relations

- CBETA Online built by **法鼓文理學院** — the same team behind [法鼓全集2020](faguquanji-2020.md).
- Indexed by DILAbot.
- agent-demo `cbeta` MCP: release unknown; locator re-ingest needed. The GitHub XML
  (P5) carries the line numbers — the natural re-ingest source.

## Open questions

1. Which release (e.g. 2026.R3) and which license class does agent-demo's index cover?
2. Is the research site "non-commercial" for CC BY-NC-SA purposes?
3. Permission route for 類別 B — 印順文教基金會 first?
4. Read the text format guide (exact linehead format).

## Visit log
| date | what was read | what changed |
|---|---|---|
| 2026-12-08 | (blocked: cbeta.org not allowlisted) | page created from second-hand sources |
| 2026-12-08 | home page, 版權宣告, downloads | operator, release, access, **rights by class** — corrects 印順 assumption |
| 2026-12-09 | github.com/cbeta-org/cbeta_gaiji | 403 through this network; gaiji details remain 2nd-hand (DILAbot: ~32,000 characters) |
