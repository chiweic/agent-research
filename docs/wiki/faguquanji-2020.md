---
name: 法鼓全集2020紀念版
url: https://ddc.shengyen.org/
operator: 法鼓文化 (edition) · 法鼓文理學院 (digital edition)
tier_proposed: A
form: original
holding: full_text   # via agent-demo's `ddc` MCP — edition of that index NOT verified
rights: "本網站上之所有內容僅可供個人使用，個人使用以外之其他用途，在未取得法鼓山文教基金會書面授權同意之前，完全禁止。"
access: [web, app]
formats: []          # XML-marked internally (credits below); no download seen
citation_scheme: "volume code NN-NN (輯-冊), e.g. 04-16; page display toggle 「顯示冊頁碼」"
last_verified: 2026-12-08
---

# 法鼓全集2020紀念版 — Complete Works of Master Sheng Yen, 2020 Memorial Edition

## What it is

The edition of record for tier A (owner, 2026-12-08). An online reading and search site
for the 2020 Memorial Edition. `[site 2026-12-08]`

Credits shown on the site `[site 2026-12-08]`:
- 專案負責人 釋果毅; 編輯執行 法鼓文化編輯部・李書儀
- 數位版製作 執行單位 **法鼓文理學院**; 專案主持人 洪振洲
- 介面設計 李志賢・謝承恩; 標記規範顧問 周邦信; XML 標記 鄭安邦・林佳慧
- contact sysfpj@dila.edu.tw

## Contents

Ten groups, volume codes `NN-NN` `[site 2026-12-08]`:

| 輯 | category | volumes |
|---|---|---|
| 1 | 教義論述類 | 01-01 … 01-06 (6) |
| 2 | 佛教史類 | 02-01 … 02-03 (3) |
| 3 | 文集類 | 03-01 … 03-11 (11) |
| 4 | 禪修類 | 04-01 … 04-18 (18) — incl. 04-16 教默照禪, 04-17 教話頭禪 |
| 5 | 佛教入門類 | 05-01 … 05-10, with 05-08-1 / 05-08-2 (11) — incl. 05-02 正信的佛教 |
| 6 | 自傳、遊記類 | 06-01 … 06-16 (16) |
| 7 | 經典釋義類 | 07-01 … 07-15 (15) — 心經, 金剛經, 維摩經, 無量壽經, 法華經 … |
| 8 | 生活佛法類 | 08-01 … 08-16, with 08-04-1 / 08-04-2 (17) |
| 9 | 理念願景類 | 09-01 … 09-12 (12) |
| — | 相關著作 | 聖嚴法師年譜 |

**109 volume entries in series 1–9** counted on the site, matching DILAbot's "109
volumes written by Master Sheng Yen himself" `[2nd-hand: dilabot.dila.edu.tw/tools]`.

- **07-13 is listed with no title** on the site `[site 2026-12-08]`.
- **聖嚴法師年譜 sits under 相關著作** and is not his writing. The site's search offers
  「搜尋全集(含年譜)」 — so a whole-collection search *includes* it by default.
  Its voice is not 聖嚴法師 (`../sources.md`).

Compare our own index: agent-demo's `ddc` MCP documents **"214 books / 4,071 chapters"**
for `faguquanji`. That does not match 109 volumes — the two may count different units
(works vs volumes), or our index may be another edition.

**Checked 2026-12-09 against the site's own table of contents** (`js/init_list.js` and
`js/m_json.js`, which the reader loads) `[site 2026-12-09]`:
- The 2020 edition has **3,971 chapter files** (`NN-NN-NNN`) in **107 volumes** of series
  01–09, plus 00 (front matter, 8 files) and 11 (相關著作, 92 files).
- Per series: 00: 8 · 01: 75 · 02: 44 · 03: 456 · 04: 682 · 05: 299 · 06: 852 · 07: 414 ·
  08: 644 · 09: 405 · 11: 92.
- **agent-demo's codes are 2020 codes.** The two codes its docs cite both resolve to 2020
  files with matching content: `07-11-033` →
  「《阿含經》中的七覺支修持及其功用」 (in 07-11《三十七道品講記》), and `08-10-078` →
  「接受同性戀兒子」. Its citations link to `ddc.shengyen.org/?doc=…&page=…`, the 2020
  reader.
- **The counts still differ:** 4,071 indexed chapters against 3,971, which is 100 more.
  214 "books" is almost exactly 2 × 107 volumes, which suggests a counting artefact, such
  as each volume listed twice or 書 counted separately from 冊. It does not suggest a
  different edition.

**Status: edition = 2020 (very likely). Counts unexplained.** Settling it needs the index
itself, on the host: compare the distinct `NN-NN-NNN` codes in `data/section_index.jsonl`
with the 3,971 above, and look at what `list_ddc_books` returns for one volume.

## The TEI markup (DILA wiki)

The 2020 edition is marked up in **TEI XML** by DILA; the manual is public:
「《法鼓全集 2020 紀念版》標記手冊」 on wiki.dila.edu.tw (rev. 2024-12-05), simplified from an
older 「法鼓全集 XML 標記手冊」 `[site wiki.dila.edu.tw 2026-12-08]`. From it:
- `teiHeader` records title, sub-title, publisher 法鼓文化, date 2020, and **series position**
  as `<biblScope unit="輯" n="5">` / `<biblScope unit="冊" n="8">`; combined volumes
  (e.g. 05-08 = two books) get one header per book.
- **`<byline>` records a talk's date and place**, e.g.
  「（一九六七年四月十七日講於臺北市甲辰學佛粥會）」 (05-04 學佛知津 p.53).
  That gives dating and spoken-vs-written **per piece** — exactly what tracing and the
  `form` label need.
- `<front>` holds epigraphs with their own `<byline>` — e.g. a quotation of 聖嚴法師 from a
  newspaper interview, and a note that 李登輝 quoted it — mixed voices inside one volume.

Search runs on **Elasticsearch behind a search API** `[2nd-hand: 館刊 73]`.

## How a passage is cited

Volume code (e.g. `04-16`) + the site's 冊頁碼 (a 「顯示冊頁碼」 reading setting exists)
`[site 2026-12-08]`. The exact page/paragraph locator format has not been inspected yet.

## Access

Web reader with full-text search (scope: one book, whole collection incl. 年譜, or a
custom selection); iOS and Android apps (`tw.edu.dila.fgqj`); a mobile guide PDF.
No API or bulk download seen `[site 2026-12-08]`. Also links to the older
**2005 網路版** (old.ddc.shengyen.org), a 著作年表 (shengyen.org/bio-booklist.php), and
**問問聖嚴師父** (ask.shengyen.org) `[site 2026-12-08]`.

## Rights

`[site 2026-12-08]`, 版權聲明, quoted:

> 一、本網站上所有內容（包括文字、圖片、音樂、動畫、檔案、設計），均受到中華民國著作權法及國際著作權法的保障，均屬法鼓山文教基金會所有。
> 二、本網站上之所有內容僅可供個人使用，個人使用以外之其他用途，在未取得法鼓山文教基金會書面授權同意之前，完全禁止。…
> 三、如希望轉載本網站內容，請洽詢法鼓文化，以取得適當授權。

**Consequence:** holding this text for the research site needs **written authorisation
from 法鼓山文教基金會**. Whether agent-demo's existing index already rests on such an
authorisation is not recorded — confirm before relying on it here.

## Relevance to our missions

The centre of everything: tier A, form `original`, edition of record.

## Relations

- Digital edition produced by **法鼓文理學院 (DILA)** — also indexed by DILAbot.
- Translated in part into English → [Dharma Drum Publications](dharma-drum-publications.md)
  (e.g. 05-02 正信的佛教 ↔ *Orthodox Chinese Buddhism*).
- Predecessor: 2005 網路版. Re-edition: shengyen.org freebooks (`wisbook` in agent-demo).

## Open questions

1. ~~Which edition~~ — 2020 codes confirmed (2026-12-09). Still open: why 4,071 chapters / 214 books vs 3,971 / 107. Run the check on the host.
2. Written authorisation from 法鼓山文教基金會 — exists already for agent-demo? needed anew?
3. Is the TEI XML available to DDM projects? It exists, with a public markup manual — the
   best possible tier-A source if it can be obtained (dated, placed, structured).
4. Why is 07-13 untitled?
5. Exact page/paragraph locator format.

## Visit log
| date | what was read | what changed |
|---|---|---|
| 2026-12-08 | home page: catalogue, credits, 版權聲明, links | page created |
| 2026-12-09 | js/init_list.js, js/m_json.js (the reader's TOC) | 3,971 chapters / 107 vols counted; agent-demo codes resolve to 2020 files |
