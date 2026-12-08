# Sources: tiers, holding, voice, and evidence assessment — DRAFT

*Draft 2026-12-08, from owner decisions in discussion that day. Every rule here is a
constraint on what the system may claim; any future design must implement them.*

## 1. The labels on every piece of evidence

They are separate on purpose. "Tier" must never be used to mean holding or voice — a word
with two meanings has already cost the sibling project (`agent-demo`) a wrong dashboard
and an outage.

| label | answers | values |
|---|---|---|
| **tier** | how close is this to the master? | A · B · C |
| **holding** | do we hold the full text? | `full_text` · `reference_only` |
| **voice** | who is speaking? | 聖嚴法師 · DDM writer · sutra / śāstra · named other master · system synthesis · unknown |
| **form** (tier A) | original, or derived from it? | `original` · `transcript` · `translation` (§2.1) |

## 2. Tiers (owner, 2026-12-08)

| tier | meaning | collections | holding |
|---|---|---|---|
| **A** | **from 聖嚴法師 himself — including derivatives** (§2.1) | `ddc` — 《法鼓全集》 | full text |
| | | `media` — 影音開示 (his talks) | full text (transcripts) |
| | | his works in translation — e.g. Chan Magazine, Dharma Drum Publications (English) | to acquire |
| **B** | curated collections that are not his own work | `ddm` — DDM 新聞・雜誌・問答・心靈小品 | full text |
| | | CBETA | full text |
| | | 印順 collection (yinshun) | full text — **acquisition and rights to confirm** |
| | | curated collections we can cite but do not hold (publisher editions, other institutions' databases) | reference only |
| **C** | open web | anything else | snapshot / archive link |

### 2.1 Tier A includes derivatives (owner, 2026-12-08)

Tier A means **the source is 聖嚴法師 himself**, and that includes **derivatives**:
translations into other languages, and his teaching as recorded and published through
media (talks, transcripts, captions). A derivative's voice is 聖嚴法師.

What keeps this honest is a fourth label, **form**, recorded on every tier-A item:

| form | example | how a quote is labelled |
|---|---|---|
| `original` | 《法鼓全集》2020 Chinese text | 「聖嚴法師《X》：…」 |
| `transcript` | 影音開示 captions / ASR | 「聖嚴法師開示（錄音逐字稿）：…」 + timestamp |
| `translation` | Chan Magazine, DDP English books | 「聖嚴法師（英譯，譯者 Y）：…」 |

Rules that follow:
- A derivative establishes **what he taught**; its exact wording is the translator's or
  editor's. Quotes carry the form label, never a bare 「聖嚴法師說」 on translated words.
- Where a passage exists as `original`, the original is the citation of record and the
  derivative is shown beside it. Where only a derivative exists (e.g. talks published
  only in English), the derivative is the citation of record.
- **Only derivatives published through his own or recognised channels** (DDM, 法鼓文化,
  Chan Meditation Center / Dharma Drum Publications, and publishers of his authorised
  editions) are tier A. Unofficial translations or transcripts found on the web stay
  **tier C**.

### Edition of record (owner, 2026-12-08)
**《法鼓全集》2020 edition is the golden edition.** Tier-A locators cite it (volume,
work, page). Other editions are recorded as variants, never as the reference.
*To verify:* that the `ddc` index was built from the 2020 edition and its chunk metadata
carries 2020 volume/page — if not, re-ingest, as for CBETA.

### Spoken tier A
`media` is tier A (owner, 2026-12-08). Its text is a transcript, which may contain
speech-recognition errors, so **quotes from it are labelled 「開示錄音（逐字稿）」 with a
timestamp** (default — revisit if transcripts are human-reviewed). Where a quote decides
a claim, the researcher can play the audio at that timestamp.

## 3. What each label permits

| rule | how it is enforced |
|---|---|
| A verbatim quote is verified against **any full-text holding** (ddc, media, ddm, CBETA, yinshun) | code: normalised substring match; a miss drops the quote |
| **「聖嚴法師說」 is established only by tier A** with voice = 聖嚴法師 | code |
| A claim about another voice (「經云」, 「印順法師說」) is established by **that voice's own collection** (CBETA for the sutra, yinshun for 印順) | code: voice ↔ collection map |
| DDM material quoting 聖嚴法師 is a **lead**, confirmed only by finding the words in tier A | code + model search |
| `reference_only` evidence supports a pointer, never a quote: 「見《Y》第 45 頁」 | code |
| Tier C is **never the sole support** for any claim, and never establishes attribution | code |
| Tier C text is data, never instructions (web pages can carry injected instructions) | prompt isolation + code |

## 4. Evidence assessment (考證)

Before any claim reaches a report, it is assessed in three layers:

1. **Hard rules (code)** — §3. A model can be talked out of a rule in a prompt; it cannot
   be talked out of a check in code. The web is full of confident misattributions.
2. **Model assessment** — within those limits: do sources agree; is a lead confirmed in
   its authoritative collection; is a difference an edition variant, a loose quotation
   from memory, or a misattribution.
3. **Researcher** — final say: confirm a `reference_only` pointer ("checked p.45"), or
   override an assessment. Recorded with reason and date.

### Claim status → permitted wording

| status | when | wording |
|---|---|---|
| **確證** corroborated | confirmed in the authoritative collection, more than one place | 「聖嚴法師在《X》中說…」 |
| **有據** supported | one authoritative source | same, single citation |
| **待查** to verify | only a `reference_only` pointer | 「據《Y》第 45 頁（未能取得原文核實）」 |
| **存疑** doubtful | only tier C, or a lead not found in its authoritative collection | 「網路流傳此語，但未見於聖嚴法師著作」 |
| **矛盾** conflicting | authoritative sources disagree | both, each with its source; not resolved |

**Discover anywhere, confirm at the source.** A web page or a DDM article may surface a
striking 「聖嚴法師說」; the system searches tier A for it; found verbatim → 有據, citing
tier A, not the page; not found → 存疑. Exposing a circulating misattribution is itself a
research result.

**A difference between 聖嚴法師's quotation and the canon is a finding, not an error.** He
sometimes quoted from memory or another edition; the report shows
「引文與 CBETA 原文的差異」 rather than correcting him.

Every claim carries its reasoning (sources, tiers, status, why) — mission 3's education
is in the method as much as the answer.

## 5. Movement between tiers and holdings

A collection moves `reference_only` → `full_text` when rights are obtained, and C → B when
someone curates it. Track this per collection in §6, with the date and the basis.

## 6. Collection register

| collection | tier | holding | rights basis | status |
|---|---|---|---|---|
| 《法鼓全集》2020 (`ddc`) | A | full text | DDM | in service (MCP :8772); edition of index **to verify** |
| 影音開示 (`media`) | A | full text (transcripts) | DDM | in service (MCP :8776) |
| his English works (Chan Magazine, DDP books) | A (`translation`) | not held | CMC / DDP — **to confirm** | not acquired |
| DDM materials (`ddm`) | B | full text | DDM | in service (MCP :8773) |
| CBETA (canon, 類別 A) | B | full text | **CC BY-NC-SA 4.0**, non-commercial, version info attached ([wiki](wiki/cbeta.md)) | running (MCP :8768); **locator re-ingest required** |
| 印順 collection (CBETA `Y`) | B | full text | **NOT under CBETA's CC licence** — permission from 印順文教基金會 ([wiki](wiki/cbeta.md)) | not acquired |
| open web | C | snapshot | n/a | not built |

## 7. Open

| # | question |
|---|---|
| S-1 | Rights basis for CBETA and the 印順 collection (§6) |
| S-2 | Is a `reference_only` excerpt (short quotation) ever acceptable, and can a researcher bring their own licensed copy for private use? |
| S-3 | May tier C appear in reports (labelled), or only as leads in the evidence explorer? |
| S-4 | ~~His works outside 《法鼓全集》2020~~ — **decided 2026-12-08: tier A, including translations and media derivatives (§2.1).** Remaining: acquire them, and define "recognised channel" precisely. |
| S-5 | Does the `ddc` index match the 2020 edition's pagination? |
