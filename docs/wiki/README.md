# Source wiki

One page per source, so each site is understood once and not rediscovered.
Template: [`_template.md`](_template.md). Unvisited sources are listed in
[`../source_inventory.md`](../source_inventory.md); a source gets a page when it is visited.

**Conventions**
- Every fact is tagged: `[site YYYY-MM-DD]` (read on the source's own site),
  `[2nd-hand: url]` (from something about it), `[owner]`.
- Rights are quoted exactly, never paraphrased.
- Notes, short quotes and links only — never copies of a source's content.
- `tier_proposed` is a proposal; tiers are decided by the owner in `../sources.md`.
- A page whose `last_verified` is more than ~6 months old is due a revisit.

## Pages

| page | tier (proposed) | holding | last verified | headline |
|---|---|---|---|---|
| [法鼓全集2020紀念版](faguquanji-2020.md) | A · original | full text (index edition unverified) | 2026-12-08 | 109 volumes + 年譜; DILA built it; **personal use only without written authorisation** |
| [Chan Magazine](chan-magazine.md) | A · translation (his lectures) | none | 2026-12-08 | 2004–2025 online; **1978–2001 missing** |
| [Dharma Drum Publications](dharma-drum-publications.md) | A · translation | none | 2026-12-08 | 17 English titles (2008 list); translations, retreat talks, anthologies |
| [CBETA](cbeta.md) | B | none (agent-demo index: unknown release) | 2026-12-08 | CC BY-NC-SA 4.0 for the canon — **but 印順/太虛/呂澂/演培 are excluded**; XML P5 on GitHub |
| [聖嚴法師數位典藏](shengyen-digital-archive.md) | A · original (manuscripts) | none | 2026-12-08 | 21,485 items / 35,670 images, **internal, images only** |
| [東初老人](dongchu.md) | B (voice 東初) | none | 2026-12-08 | his teacher's 全集 + 人生雜誌 1949–62; site last updated 2008 |
| [印順 (rights)](yinshun.md) | B (voice 印順, 太虛) | none | 2026-12-08 | rights holder 印順文教基金會 (Taiwan) ≠ Yin-Shun Foundation (US); Ver.5.0 zips downloadable, **no rights statement found** |
| [DILA authority](dila-authority.md) | reference | none | 2026-12-08 | person / place / time / catalogue IDs; API + open data |
| [佛教藏經目錄](cbeta-jinglu.md) | reference | none | 2026-12-08 | canon catalogues; CC BY-NC-SA 3.0 TW |
| [SAT](sat.md) | B (canon) | none | 2026-12-08 | Taishō text + page images; **no redistribution** |
| [BDK English Tripiṭaka](bdk.md) | B | none | 2026-12-08 | ~85 English translations incl. Platform Sutra, Blue Cliff Record; most free as PDF; terms unread |
| [VRI Tipiṭaka](vri-tipitaka.md) | B | none | 2026-12-08 | Pāli canon; "encourage … academic, personal, and monastic research" |
| [DSBC](dsbc.md) | B | none | 2026-12-08 | Sanskrit texts; rights vary per text source |
| [84000](84000.md) | B | none | 2026-12-08 | English Tibetan canon, >50% of Kangyur; **CC BY-NC-ND 4.0, excerpts need permission**; glossaries CC BY |
| [BDRC](bdrc.md) | B | none | 2026-12-08 | Tibetan-centred digital library; only about-us read |
| [INBUDS](inbuds.md) | reference | none | 2026-12-08 | 日本印度学仏教学会's article DB; **academic use only**; moved to asvin.dhii.jp |
| [臺大佛學數位圖書館](ntu-dlbs.md) | reference | none | 2026-12-08 | 520,400 records / 162,241 full texts; personal non-commercial; moved to dlbs.liberal.ntu.edu.tw |
| [莊春江讀經站](agama-buddhason.md) | B (voice 莊春江) | none | 2026-12-08 | 阿含 ↔ Nikāya parallels per sutra, with 正聞本 numbering; no rights statement |

## Visit queue
1. **Not reachable from this environment (2026-12-08)** — the sites refuse us or fail TLS.
   We do not work around TLS errors or bot challenges.

   | source | failure |
   |---|---|
   | Korean canon (kabc.dongguk.edu) | the site's TLS certificate chain is incomplete |
   | DDB (www.buddhism-dict.net) | connection reset, then DNS failure |
   | IDP 國際敦煌項目 (idp.bl.uk) | Cloudflare bot challenge |
   | Mangalam corpus (zenodo.org) | 403 "unusual traffic from your network" |
   | IRIZ 花園大学 (iriz.hanazono.ac.jp) | the site's certificate chain includes a self-signed certificate |

   These need reading from an ordinary browser, or a page written from `[2nd-hand]` sources.
2. Rights pages still not found: 84000, BDRC (guessed URLs returned 404), BDK PDF terms.
3. The inventory is otherwise visited. Next would be second visits that go deeper:
   CBETA's parallel data, and the 聖嚴法師 records in NTU and INBUDS.
