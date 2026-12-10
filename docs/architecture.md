# Working architecture — DRAFT

> **Status: working draft, 2026-12-10. Not yet the design of record.** It becomes one only
> after Phase 0 has produced measurements and the owner approves. `vision.md` and
> `sources.md` outrank this file: where they disagree, they win.
>
> **Inputs:** the owner's missions and tier decisions; the 全集 sample
> (`findings/quanji-references-2026-12-09.md`); the brainstorm
> (`notes/tech-brainstorm.md`); and two outside write-ups the owner brought in, comparing
> the pydantic-ai-harness `Researcher` pattern with Karpathy's LLM-wiki pattern. From
> those we took: the "compile ahead of time vs interpret at question time" framing, the
> three loops, register separation, and the four pillars below. Where they guessed at our
> setup, this file uses what we actually run (§6 lists the corrections).

## 0. One-paragraph summary

A **compiled, verified wiki** is the memory. A **staged agent** is the engine that builds
it and answers questions over it. **Code, not prompts, checks every citation** before
anything is saved. We build **tracing first**: links between a 全集 passage and the
canonical passage it draws on, measured against the 2020 editors' footnotes. Interpretive
pages come last.

---

## Pillar 1 — Data layers and the rights boundary

| layer | holds | where it lives | may leave our machines? |
|---|---|---|---|
| **raw: CBETA** | CBETA XML P5, addressed as `T01n0026_p0487c14` | workspace disk, **outside git** (several GB) | yes, under CC BY-NC-SA 4.0. Collections `Y`, `TX`, `LC`, `YP` are **excluded** from that licence (`wiki/cbeta.md`) |
| **raw: 全集** | nothing stored by this project. Text is read at run time through the existing `ddc` service | agent-demo's fleet | **no** |
| **records** | evidence records (§1.1): ids, locators, labels, a hash of the matched text | git | yes; they contain no source text |
| **wiki** | pages compiled from records: structure, locators, our own summaries | git | see the open question below |

Rules:

1. **No 全集 text in git, in `records/` or in `wiki/`.** The 全集 is personal-use only
   without 法鼓山's written authorisation (`wiki/faguquanji-2020.md`). A page points to
   `07-11-033` plus page and line; the reader fetches the passage at view time.
2. **Every record carries all four labels from `sources.md` §1**: `tier`, `holding`,
   `voice`, `form`.
3. **Voice is assigned by markup, not by a model.** In the 2020 reader, editor notes are
   `editordot` and his own notes are `authordot`. Editor notes, prefaces by others and the
   年譜 never get voice 聖嚴法師.
4. **A licence field on every source** drives what a report may display: full text, a
   short excerpt, or a link only. Example: 84000 forbids excerpts without permission
   (`wiki/84000.md`).

**Open, for the publisher meetings:**
- Is a wiki page that *summarises* 全集 passages a derived work needing permission before
  it is published? Until answered, wiki pages about 全集 content stay internal.
- May we use the editors' footnotes as an evaluation key (Pillar 4)?

### 1.1 The evidence record

One record per link. Sketch, not final:

```yaml
id: ev-000123
claim: "quotes"            # quotes | paraphrases | cites-title | follows-commentary
from:                      # the citing passage
  locator: "07-11-033#p176.3"
  tier: A
  voice: 聖嚴法師
  form: original
  register: "07 經典釋義"   # from the 輯 code, see Pillar 3
to:                        # the cited passage
  locator: "T01n0026_p0487c14-20"
  tier: B
  voice: sutra
  licence: "CC BY-NC-SA 4.0"
match:
  method: exact            # exact | fuzzy | dense | llm | editor-note | human
  score: 1.0
  text_sha256: "…"         # hash of the matched span; never the text itself
status: 有據               # sources.md §4: 確證 | 有據 | 待查 | 存疑 | 矛盾
reviewed_by: null          # a researcher's accept / reject / note
```

---

## Pillar 2 — Three loops on the stack we already run

**No new framework.** The engine is the deepagents / LangGraph runtime already operated
for ask.shengyen.org; tools are MCP servers; models, embedder and reranker come from the
shared model plane. All of it is consumed over HTTP, never imported
(`CLAUDE.md`, boundary rule).

| loop | when | what it does |
|---|---|---|
| **Ingest** | offline, in batches | for one 全集 chapter: extract references → find candidate passages → adjudicate → **verify** → write records → update the pages those records touch |
| **Query** | when a researcher asks | read the wiki first; do live work only for gaps; verify; answer; file new verified records back |
| **Lint** | scheduled | re-verify every locator; find orphan pages, duplicate pages for one term, and conflicts between records |

**Query has two paths behind a router:**
- **Textual questions** (trace this reference; compare two translations): a fixed
  pipeline. The steps are known, so no planner is needed.
- **Thematic questions** (a movement's influence; a concept across masters): the staged
  agent. It plans, shows the plan to the researcher, runs one subagent per topic, then
  synthesises. Subagents return **evidence records, not prose**.

### 2.1 The gatekeeper (code)

Nothing is written to `records/` or `wiki/`, and no sentence enters a report, unless this
passes:

1. **The locator resolves.** The 全集 code and page exist; the CBETA position exists.
2. **The text is there.** The matched span is found at that locator. For `exact` this is
   a substring check after character normalisation; for other methods, an alignment score
   above a threshold tuned in Phase 0.
3. **The labels are present and consistent.** Voice comes from markup; tier matches the
   source's entry in `sources.md`.
4. **The display rule is respected.** No source text beyond what its licence allows.

A failure does not delete the finding. It is saved with status 待查 or 存疑 and the
reason.

---

## Pillar 3 — Page rules (the wiki's own rulebook)

These go into the content wiki's rule file when it is created. They are stated here so
the build has them from the start.

- **Every line on a page cites record ids.** A line with no record is not allowed.
- **Pages are derived, never evidence.** A report cites the records, never a page.
- **Register comes from the 輯 code**, not from a model's judgement:
  `01 教義論述 · 02 佛教史 · 03 文集 · 04 禪修 · 05 佛教入門 · 06 自傳、遊記 · 07 經典釋義 ·
  08 生活佛法 · 09 理念願景`. A page that gathers his statements on one topic groups them
  by register, so a beginner's analogy is never read as a technical definition.
  *Caveat:* the 輯 is the book's category, so it is a proxy. 輯 03 (文集) is mixed and
  may need a finer label later.
- **Statuses are the five in `sources.md` §4**, each with its permitted wording.
- **Conflicts are kept.** Two records that disagree both stay, marked 矛盾, with a note.
  Neither is overwritten.
- **No blending.** A sentence may not merge two masters, schools or periods without
  naming each.
- **Stable ids for names**: works by CBETA id, people by DILA authority id, so
  止觀 / śamatha-vipaśyanā and its variants land on one page.
- **Language:** pages in 繁體中文; file names by id, not by English slug.

---

## Pillar 4 — Build order and the benchmark

Tracing first (`vision.md`). The outside write-up put the benchmark second; here it comes
**first**, because the pages in Phase 1 are only as good as the matching underneath them.

### Phase 0 — measure passage matching (an experiment, no product)
- About 20 chapters from 輯 07 that carry editor footnotes.
- Hide the footnotes. Run, in order: exact match → fuzzy match → dense retrieval and
  rerank → LLM adjudication.
- Score line-level precision and recall against the footnotes, per method.
- **Decides:** whether CBETA needs a full-text index beside Milvus; the thresholds for the
  gatekeeper; whether today's models read classical Chinese well enough.
- **Needs:** CBETA XML with locators (the current `cbeta` index has none); the owner's
  word on using the footnotes this way.

### Phase 1 — pages for the works he cites most
- 法華經, 金剛經, 楞嚴經, 華嚴經, 六祖壇經 first (the sample's top five), then 景德傳燈錄.
- Each line on such a page is one verified link from a 全集 passage to a canonical one.
- Run the Ingest loop over the whole 全集 only once Phase 0's numbers are acceptable.

### Phase 2 — pages for the masters he names most
- 太虛, 印順, 東初, then 弘一 and the classical masters (智者, 蕅益, 蓮池).
- Blocked for 太虛 and 印順 until 印順文教基金會's permission is settled.

### Phase 3 — concept pages
- Only on top of verified links from Phases 1–2. These are the most interpretive pages, so
  they come last.

### Phase 4 — thematic questions and the comparison of approaches
- Answer a small set of questions, textual and thematic, **with and without** the wiki.
  This measures what the compiled layer adds in quality, cost and time.

---

## 5. What is decided, what is not

| | status |
|---|---|
| Wiki as memory + staged agent as engine | working assumption |
| Reuse the deepagents runtime, MCP, shared model plane | working assumption; no test needed |
| Code gatekeeper before any write | **required** by `sources.md` §4 |
| No 全集 text stored by this project | **required** by the rights position |
| Phase 0 first | proposed; awaits the owner |
| Thresholds, index choice, page layout | open until Phase 0 |
| Whether summary pages may be published | open; publisher meetings |

## 6. Corrections to the outside write-ups

Recorded so nobody re-imports them:

- They name a BGE reranker and a "hybrid dense + BM25" Milvus index. We run a Qwen3
  embedder and reranker; whether any index is hybrid is **unverified**, and the `cbeta`
  index lacks work and 卷 locators.
- Their citation format was invented. Ours: 全集 `07-11-033` plus page and line; CBETA
  `T01n0026_p0487c14`.
- They keep the raw corpus in a `raw/` folder in the repo. CBETA XML is too large for git,
  and 全集 text may not be stored here at all.
- They use three statuses. We keep the five in `sources.md`.
- They assume pydantic-ai as the engine. Either runtime can do this; ours is already in
  production.
- They start with concept pages. We start with verifiable links.
