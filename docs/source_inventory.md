# Source inventory — known sources, not yet classified

> Sources that have been **visited** have a page in [`wiki/`](wiki/README.md), which supersedes
> the entry here. **As of 2026-12-09 every entry has a wiki page or is listed in the wiki's
> "not reachable" table.**

*Compiled 2026-12-08. A list of what exists, for the owner to classify into tiers
(`sources.md`). **No tier is assigned here** — the owner defines them. Facts are quoted
from where they were read; nothing here was verified against the running services.*

Places this was read from:
- **ours** — `chiweic/agent-demo` docs (`docs/ddc_mcp_review.md`,
  `docs/mcp_fleet_review/0{1,3,4}_*.md`, `docs/about_notices_surface.md`,
  `docs/fleet_plan.md`, `CLAUDE.md`), describing the MCP servers we run.
- **DILAbot** — the tools page of https://dilabot.dila.edu.tw/tools, read 2026-12-08.
  DILAbot is DILA's own Buddhist-texts Q&A; its licence notes describe **DILA's** use,
  not ours.
- **web search** — 2026-12-08, owner's suggestion. Mostly second-hand (articles that
  *cite* a resource); weakest of the three — each entry needs checking at its own site.

---

## 1. Already in our MCP fleet

| source | server / tag | content (as documented) | notes |
|---|---|---|---|
| 《法鼓全集》 | `ddc` / `faguquanji` | "214 books / 4,071 chapters", chapter code `07-11-033` | edition of our index **unverified** (S-5) |
| freebooks | `ddc` / `wisbook` | shengyen.org free e-books, a **re-edition** of much of 全集; ~⅓ of chapters pure extracts, ~⅓ partial overlap | a second edition of the same author — dedup against 全集 already built |
| 影音開示 — video | `media` / `video_ddmtv01`, `video_ddmtv02` | DDM YouTube teaching channels: 1,260 videos / 200.9 h; 165 / 142.1 h; broadcast captions, "editorially condensed from speech" | captions are not verbatim |
| 影音開示 — audio | `media` / `audio` | shengyen.org voice archive, 136 talks / ~114 h, 6 series (經典學院, 新手篇, 安心篇, 生活篇, 禪修篇, 佛曲及梵唄) | ASR transcripts |
| DDM materials | `ddm` / `news`, `short_story`, `qa`, `magazine` | 11,190 articles: news 4,627 · 心靈小品 2,101 · 問答 452 · 《法鼓雜誌》 4,010 | |
| CBETA | `cbeta` :8768 | running since 2026-08-19, consumed by nothing | passages lack `work`/`juan` → no canonical locator until re-ingest |
| 星雲大師全集 | `hsingyun` :8769 | running, consumed by nothing | out of scope today (V-3) |

**Stopped / retired on the reference host** (`fleet_plan.md`): `book853` :8770 and `dfb`
:8771 — contents not documented in the repo. `dfb` may be 丁福保《佛學大辭典》 (DILAbot
uses the id `dfb` for it) — **unconfirmed**.

**Named elsewhere, not in the fleet:** 七葉書舍 (listed as a data source in
`about_notices_surface.md`; nothing else known).

**Deliberately excluded:** `video_ddmmedia1321` — an audiobook channel reading
智慧隨身書／法鼓全集 text already held canonically.

---

## 2. Known from DILAbot

### 2.1 聖嚴法師 — directly relevant

| source | what DILAbot states |
|---|---|
| **《法鼓全集》2020 Memorial Edition** | "published by Dharma Drum Publishing, **digital edition produced by DILA**". 110 volumes: series 1–9 = **109 volumes written by 聖嚴法師**; series 11 「相關著作」= **1 volume, 《聖嚴法師年譜》, not written by him**. Reading site: ddc.shengyen.org |

Two consequences, flagged for the owner:
- **DILA produced the 2020 digital edition** — the edition of record. DILA is the natural
  source for a correctly paginated tier-A text (answers S-5's concern at its root).
- **《聖嚴法師年譜》 is inside 全集 but not his writing.** Whatever tier 全集 gets, the
  年譜's *voice* is not 聖嚴法師 — the voice rule (`sources.md` §3) must exclude it.

### 2.2 Canon and textual apparatus — CBETA

| tool | content |
|---|---|
| CBETA semantic / keyword search, text reader | full CBETA collection; reader by text number + 卷 + line numbers |
| CBETA revision records (校訂考證資料庫) | ~51,000 revision records since late 2010 |
| CBETA rare characters (gaiji) | ~32,000 characters (github.com/cbeta-org/cbeta_gaiji) |

### 2.3 Modern masters and scholars

DILAbot: the first four are **already inside CBETA** (searched by CBETA collection id);
the rest are separately indexed collections.

| collection | author | where | rights as stated by DILAbot |
|---|---|---|---|
| 太虛大師全書 | 太虛 (1890–1947) | **CBETA `TX`** | CBETA |
| 呂澂佛學著作集 | 呂澂 (1896–1989) | **CBETA `LC`** | CBETA |
| 印順法師佛學著作集 (妙雲集, 華雨集, 佛在人間 …) | 印順 (1906–2005) | **CBETA `Y`** | CBETA |
| 演培法師全集 | 演培 (1917–1996) | **CBETA `YP`** | CBETA |
| 南亭和尚全集 (378 pieces, 13 vols) | 南亭 | nanting.dila.edu.tw | DILA edition; copyright 華嚴蓮社 |
| 道安長老著作集 (10 works, 18 vols) | 道安 | daoan.seeland.org.tw | 西蓮淨苑; TEI by CBETA |
| 東初老人全集 (14 works) | **東初** | dongchu.dila.edu.tw | 東初出版社; digitised by 中華佛研所 + 法鼓佛教學院 |
| 成一和尚著作集 (44 works) | 成一 | chengyi.dila.edu.tw | DILA edition; copyright 華嚴蓮社 |
| 智諭老和尚著作集 (63 works) | 智諭 | zhiyu.seeland.org.tw | 西蓮淨苑; TEI by CBETA |
| 李志夫教授特輯 (134 writings) | 李志夫 | chibs.edu.tw | 中華佛學研究所 (2006) |
| 賢度法師華嚴著作集 (17 works) | 賢度 | hsiendu.dila.edu.tw | DILA edition; copyright 華嚴蓮社 |

Note for the owner: **印順's collection is CBETA `Y`** — but **corrected 2026-12-08** after
reading CBETA's own copyright page: `Y`, `TX`, `LC` and `YP` are *excluded* from CBETA's CC
licence and need their copyright holders' permission (see [wiki/cbeta.md](wiki/cbeta.md)).
**東初老人 is 聖嚴法師's own teacher** — his works are the most direct "earlier master"
source for tracing.

### 2.4 Other canons and parallels

| source | content | licence as stated |
|---|---|---|
| Pāli Canon — SuttaCentral (bilara-data) | Mahāsaṅgīti Pāli root text | public domain |
| Sanskrit — GRETIL (SUB Göttingen) | Sanskrit sūtras and śāstras, by edition | CC BY-NC-SA 4.0 |
| 阿含經南北傳對讀 (莊春江) | all four Āgamas, Chinese–Pāli | CC BY-NC-SA 4.0 |
| DILA 瑜伽師地論 database (ybh.dila.edu.tw) | 43 Chinese / Sanskrit / Tibetan texts + commentaries | non-commercial |
| DILA 法華經 database (sdp.dila.edu.tw) | 15 versions + commentaries (法華文句, 法華玄義 …) | non-commercial |
| DILA 唯識 texts database (vmtd.dila.edu.tw) | 21 versions of 4 treatises + 成唯識論 and Tang commentaries | non-commercial / CC BY-NC-SA |
| 別譯雜阿含經 comparative study (bza.dila.edu.tw) | 364 sūtras vs Pāli, Sanskrit, Tibetan, Old Uyghur | — |
| Bibliotheca Polyglotta (Univ. Oslo) | sentence-aligned Skt–Chi–Tib–Eng, 41 texts + Madhyamaka commentaries | by permission |
| Dharmamitra MITRA-parallel v3 | machine alignment, ~700 Taishō texts with Skt/Tib — **not hand-reviewed** | — |

### 2.5 Reference works

- **Authority databases (DILA, authority.dila.edu.tw):** persons, text catalogue, places,
  time (reign-era conversion; CC BY-SA 3.0).
- **Dictionaries:** 23 dictionaries, 1,836,406 entries. Chinese 9 (incl. 丁福保《佛學
  大辭典》, Soothill & Hodous, 教育部重編國語辭典), Sanskrit 5 (Monier-Williams, Apte,
  Cappeller, Edgerton BHSD, Amarakośa), Pāli 4 (DPD, PTS PED, Buddhadatta), Tibetan 1
  (Rangjung Yeshe), multilingual 4 (Mahāvyutpatti, 瑜伽師地論總索引, two MITRA lexicons).
- **Bibliography:** NTU Digital Library of Buddhist Studies (臺大佛學數位圖書館) —
  modern scholarship records; queried live, no copy kept.


### 2.6 Added 2026-12-09 — masters found by the 全集 sample

Both are named in 5 of 201 sampled chapters (`findings/quanji-references-2026-12-09.md`).

| master | where | note |
|---|---|---|
| 弘一 (1880–1942) | **CBETA collection G**: 35 律學 works, about 324k characters | his 律學 shaped 聖嚴法師's vinaya writing; wiki: [hongyi](wiki/hongyi.md) |
| 虛雲 (d. 1959) | **print only**: 年譜法彙 (岑學呂 ed.), 全集 (淨慧 ed.) | cited for sayings and 年譜 anecdotes; wiki: [xuyun](wiki/xuyun.md) |

---

## 3. Found by web search (2026-12-08) — second-hand, verify each

| source | what the result says | read from |
|---|---|---|
| **聖嚴法師數位典藏專案** | since 2013, digitising **his manuscripts (手稿) and works**; run by 法鼓山文化中心數位典藏組 | an article in 《佛教圖書館館刊》 (gaya.org.tw/journal/m66) |
| 阿含經南北傳對讀 (agama.buddhason.org) | 莊春江's parallel reading of the Āgamas with the Pāli Nikāyas (長/中/增支/相應), plus his 《阿含經隨身剪輯》 and 《阿含經故事選》; **owner already aware** | articles citing it; the site itself was not read |
| SAT 大正新脩大藏經テキストデータベース (21dzk.l.u-tokyo.ac.jp/SAT) | Taishō canon full text, University of Tokyo; integrates the DDB | the SAT site |
| Digital Dictionary of Buddhism (DDB, A. Charles Muller) | terms, texts, temples, schools, persons in East Asian canonical sources | library listings; Muller's paper |
| 臺大佛學數位圖書館暨博物館 (buddhism.lib.ntu.edu.tw → now dlbs.liberal.ntu.edu.tw; wiki: `wiki/ntu-dlbs.md`) | besides the bibliography (§2.5): full-text PDFs of many articles, a 佛學原典 section (Chinese, Sanskrit, Tibetan, Pāli, Manchu), dictionaries | the site's own pages |
| 台灣佛教文獻數位資料庫 | Taiwanese Buddhist historical documents since Ming–Qing | a 2002 project description — **current status unknown** |
| 數字敦煌 / IDP 國際敦煌項目 | Dunhuang manuscripts and images | an article on Dunhuang resources |

Two notes:
- **The 數位典藏 project could be the most important lead here.** Manuscripts would be
  the most primary form of 聖嚴法師's own words — earlier than any edition. Who holds
  them, and whether they are text or images, is unknown.
- A search of 法鼓文理學院's library for a list of its databases found none; its library
  site should be read directly.

---

## 4. Outside Taiwan — web search (2026-12-08), second-hand, verify each

### 4.1 聖嚴法師 in English — directly relevant

| source | what the results say | read from |
|---|---|---|
| **Chan Magazine** (Chan Meditation Center, New York) | quarterly **since 1977**; **lectures by 聖嚴法師**, translations, retreat reports; recent issues as PDFs | chancenter.org |
| **Dharma Drum Publications** (DDP) | his English books, plus Chan Magazine full text listed beside them | chancenter.org/chanctr/ddp |
| English translation of the Complete Works | "steadily translating the rest of his writings into English" | chancenter.org |
| commercial English editions | North Atlantic Books, Shambhala | publisher listings |

**Decided 2026-12-08:** tier A, form `translation` (`sources.md` §2.1). The question was:
his New York lectures were given in Chinese and published in
English through translators and editors. Is that his voice (tier A), or a translation
of it (and if so, tier B with voice 聖嚴法師-in-translation)? Some of these talks may
exist *only* in English.

### 4.2 Canons and texts

| region | source | what the results say |
|---|---|---|
| Japan | **SAT 大正新脩大藏經テキストデータベース** (U. Tokyo) | Taishō canon full text; links into the DDB; Digital Hôbôgirin (2021) |
| Japan | 花園大学 国際禅学研究所 (IRIZ) | a Zen texts database is listed (open access) — **contents not confirmed** |
| Korea | Digital Tripitaka Koreana (高麗大藏經研究所, since 1996; with Dongguk) | digital 高麗藏; **CBETA Online now links 高麗藏 page images (2024.R2)** |
| Korea | 한국불교전서 (Dongguk) | 288 texts by 171 Korean monks and scholars, Silla to Joseon |
| Tibetan + | **BDRC / BUDA** (Buddhist Digital Resource Center) | largest online archive of Tibetan texts; now also Pāli, Chinese, Sanskrit; open access |
| Sanskrit | Digital Sanskrit Buddhist Canon (DSBC, University of the West) | free Sanskrit Buddhist canon, begun 2003 (Lewis Lancaster) |
| Sanskrit | Mangalam Corpus | 446 lemmatised Buddhist Sanskrit texts, ~7.5 M words (Zenodo) |
| Pāli | Chaṭṭha Saṅgāyana Tipiṭaka (Vipassana Research Institute) | **not found by the search**; known by name only — check |
| China | 中華大藏經 (mainland) | **no online platform found** |

### 4.3 Translations and reference

| source | what the results say |
|---|---|
| **84000** | English translation of the Tibetan canon (Kangyur/Tengyur), planned to 2110 |
| **BDK English Tripiṭaka** | English translation of selected Taishō texts, 108 volumes in the first series; many free PDFs |
| **Digital Dictionary of Buddhism** (DDB, A. Charles Muller) | East Asian Buddhist terms, texts, persons; integrated with SAT |
| **INBUDS** 印度学仏教学論文データベース (JAIBS) | Japanese scholarship on Indian and Buddhist studies, since 1984 |

---

## 5. For the owner to decide

1. Tier (A/B/C) for each source above, or "out of scope".
2. Whether to **partner with DILA** rather than re-build: they already produced the 2020
   全集 digital edition and index CBETA (with line numbers), the modern-master collections
   and the authority databases.
3. 《聖嚴法師年譜》 — in 全集, but not his voice.
4. The 聖嚴法師數位典藏 manuscripts (§3): pursue, and with whom.
5. ~~聖嚴法師's English lectures and books (§4.1)~~ — **decided 2026-12-08: tier A as derivatives** (`sources.md` §2.1).
6. Which reference works (authority DBs, dictionaries, bibliography) belong in scope —
   they are not evidence of what anyone *said*, so they may need their own category
   rather than a tier.
