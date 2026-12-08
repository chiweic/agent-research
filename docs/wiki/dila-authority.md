---
name: 佛學規範資料庫 — Buddhist Studies Authority Database Project
url: https://authority.dila.edu.tw/
operator: 法鼓文理學院 (DILA) 圖書資訊館
tier_proposed: reference   # not evidence of what anyone said — see source_inventory §5 (reference category undecided)
holding: none
rights: "Time Authority: CC BY-SA 2.5 Taiwan; others — to check per database"
access: [web, api, bulk-download]
formats: [SQL, CSV, KML]
citation_scheme: "authority IDs (person / place / time / catalogue)"
last_verified: 2026-12-08
---

# 佛學規範資料庫 (DILA authority databases)

## What it is

> 本專案目的為整合本組已完成與進行中之各專案的人物與地點資料，並建立歷史對照年表，以利日後
> 數位佛學專案之資源共享與未來可能之跨專案搜尋應用 `[site 2026-12-08]`

Project director 釋惠敏; co-directors 杜正民, Marcus Bingenheimer (馬德偉), 洪振洲
`[site 2026-12-08]`.

## Contents

`[site 2026-12-08]`:

| database | content |
|---|---|
| 時間規範 Time | Chinese/Japanese/Korean ↔ Western calendar; China 220 BCE–today, Korea 56 BCE–1910, Japan 593–today |
| 人名規範 Person | personal names from Buddhist sources |
| 地名規範 Place | place names with latitude/longitude; KML output |
| 佛經目錄規範 Catalogue | Buddhist Tripitaka catalogues |

## How a passage is cited

By authority ID — useful as **identifiers** for people, places, dates and texts in our
evidence (e.g. normalising 「宏智正覺」 vs 「天童正覺」 to one person).

## Access

Web query, **Web Services API**, and an **Open Content** download (SQL + CSV, also on
SourceForge) `[site 2026-12-08]`.

## Rights

Time Authority: 「licensed under a Creative Commons Attribution-Share Alike 2.5 Taiwan
License」 `[site 2026-12-08]`. Other databases — not checked.

## Relevance to our missions

Not evidence of what anyone said, but the **glue** for tracing: who is a quoted master,
when a talk was dated, which catalogue a sutra belongs to. A "reference" category, not a
tier (decision open: `../source_inventory.md` §5).

## Relations

- Same team as [CBETA Online](cbeta.md) and [法鼓全集2020](faguquanji-2020.md) (洪振洲).
- [佛教藏經目錄數位資料庫](cbeta-jinglu.md) — a sibling catalogue project.
- Used by DILAbot.

## Open questions

1. Licence of the Person, Place and Catalogue databases.
2. Does 聖嚴法師's own corpus link to Person IDs anywhere (e.g. in the 全集 TEI)?

## Visit log
| date | what was read | what changed |
|---|---|---|
| 2026-12-08 | home, open content (time) | page created |
