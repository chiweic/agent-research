# Technology brainstorm — what could enable tracing and the research site

> **PARKING LOT, NOT A DESIGN.** Written 2026-12-09 at the owner's request: wide options,
> deliberately not limited to the two ideas named first (pydantic-ai-harness Researcher,
> Karpathy's LLM wiki). Nothing here is chosen. Per `vision.md`, no system design until
> tracing has been tried on real material.
>
> Facts about outside tools marked *(memory)* are from general knowledge and not yet
> verified. Everything else cites where it was read.

## 0. The job, as the 全集 sample shows it

From `findings/quanji-references-2026-12-09.md`:

- **87% of chapters have no ready locator.** The typical reference is a 「quotation」, a
  《title》 or a paraphrase.
- **The target is almost always the Chinese canon**, i.e. CBETA, with locators down to
  冊, page, column and line.
- **The 2020 editors' footnotes are gold answers.** They have the form
  `T51, no. 2076, p. …`. By rough extrapolation there are about 1,000 across the 全集.
- **Rights vary by source**, so every piece of evidence must carry its source and licence.

So the core technical problem is **matching a passage to a passage at line precision,
with evidence attached**. That is closer to digital-humanities text-reuse detection than
to web research. The ideas below are grouped by the job they would do.

---

## A. Finding the source passage

| idea | catches | why it might fit |
|---|---|---|
| **Exact substring search** over all of CBETA: suffix array or FM-index, or a full-text engine with CJK n-grams | verbatim 「quotes」 | deterministic, cheap, very precise; CBETA is small enough to index whole |
| **Character normalisation** first: 異體字 tables, CBETA gaiji (~32k), traditional/simplified, punctuation stripping | everything | without it, exact matching misses quotations for spurious reasons |
| **Near-duplicate hashing**: MinHash / LSH over shingles | abridged or slightly altered quotations | scales to every passage against every passage |
| **Local alignment**: Smith–Waterman, or BLAST-style seed-and-extend | partial quotations with omissions | the standard text-reuse method in DH. Tools: **passim**; **TACL**, built for Taishō/CBETA comparisons *(memory)* |
| **Dense retrieval + rerank** (our Qwen3 embedder and reranker, already running) | paraphrase, allusion | needs a CBETA index *with locators*; today's cbeta MCP lacks work/卷, so re-ingest CBETA XML P5 |
| **Classical-Chinese encoders**: SikuBERT, GuwenBERT and similar *(memory)* | paraphrase in 文言 | may beat general embedders on the canon's register; measure first |
| **Late-interaction or sparse retrieval**: ColBERT-style multi-vector, SPLADE | short distinctive phrases | finer than one vector per chunk, which matters for line-level locators |
| **Title and name resolution**: 《title》 → CBETA work id(s) via the cbdata API or canon catalogues; names → DILA authority ids | the 45% of chapters that name works | turns 「法華經」 into a candidate set (T0262 / T0263 / T0264), shrinking the search |
| **LLM reading the whole 卷** (long context; prompt caching when one 卷 is consulted repeatedly) | which translation, which commentary | expensive, so last, on candidates from the steps above |

## B. Pipelines and orchestration

- **Precompute everything, offline.** Trace all 3,971 chapters as a batch job and store
  the result as a citation graph. The site then *serves* traces and runs only deep dives
  live. This fits "trade time for quality" better than any live agent loop.
- **A deterministic pipeline with LLM steps**: extract references → match them (A) →
  LLM adjudicates → code verifies. It is repeatable and can be scored against the gold
  set.
- **Batch engines** for that: Dagster, Prefect, or plain scripts with checkpoint files.
  **Durable workflows** (Temporal, LangGraph checkpoints) for long interactive research
  jobs.
- **Agent shells for the open-ended part** ("explore this question across masters"):
  - **pydantic-ai-harness `Researcher`**
    ([docs](https://pydantic.dev/docs/ai/harness/researcher/)): web search/fetch plus
    subagent delegation plus tool-output caps. Its web core is tier C for us, so it is
    useful only with CBETA and 全集 tools swapped in.
  - **deepagents / LangGraph**: already operated for ask.shengyen.org, with Postgres
    checkpoints and Langfuse.
  - **Claude Agent SDK**, **OpenAI Agents SDK**, **DSPy** programs.
  - **MCP** stays the tool boundary in every case: our servers are already MCP.
- **Agent architectures worth trying:**
  - **Plan-and-execute**: plan which references to trace, then trace them.
  - **Blackboard**: specialist agents (quotation matcher, title resolver, commentary
    reader) post evidence to a shared board; an adjudicator writes the claim.
  - **Adversarial verification**: a "skeptic" agent tries to refute each proposed link.
    This maps directly onto 存疑 / 矛盾.
  - **Hypothesis search**: keep several candidate sources alive (which translation?
    which commentary?) and prune by evidence, instead of committing early.
- **Commercial "deep research" products** (OpenAI, Gemini, Claude Research) as
  **baselines** to beat, not as components. They search the web, not CBETA at line level.

## C. Representing what has been learned

- **LLM wiki** (Karpathy,
  [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), April 2026):
  an LLM compiles sources into persistent, interlinked markdown, files good answers back
  in, and periodically checks it ("lint").
  - Content-level pages would cover: sutra, master, concept, 全集 chapter.
  - **Rule:** pages are *derived*, never evidence. Every line carries a locator and a
    claim status, and lint re-verifies locators in code.
  - Our `docs/wiki/` already uses this pattern for sources.
- **A citation knowledge graph** with stable ids:
  - **nodes:** 全集 passage `07-11-033#p176.3`; canonical passage `T01n0026_p0487c14`;
    work; person (DILA authority); place; time.
  - **typed edges:** quotes, paraphrases, cites-title, follows-commentary, agrees,
    disagrees.
  - The wiki is how people read it; the graph is how you query and check it.
    GraphRAG-style retrieval on top.
- **TEI standoff annotation over the 全集**: store traces as standoff markup pointing
  into DILA's TEI. This is the DH-standard form, and could be **given back to DILA** —
  a concrete offer for the publisher meeting.
- **Linked-data vocabularies**: W3C Web Annotation for researchers' notes; PROV-O for
  provenance; nanopublications (one claim + its evidence + provenance as a unit).
- **Authority hubs to join to** *(memory, verify)*: DILA person/place/time; CBDB (China
  Biographical Database); CHGIS/TGAZ for places; Wikidata as the outward link.

## D. Evidence and verification

- **Hard checks in code** (`sources.md` §4):
  - the quoted string exists at the locator;
  - the locator resolves in CBETA;
  - the licence permits showing the text.
- **Generation that carries its citations**: model output whose spans bind to stored
  evidence records, such as citation-returning APIs, or a structured output schema
  `{claim, evidence_ids[], status}`.
- **A small trained verifier** (support / not-support), fine-tuned on gold pairs, as a
  cheaper and steadier judge than a large LLM.
- **Calibration**: map confidence to claim status (確證 / 有據 / 待查 …) with thresholds
  tuned on the gold set, not by prompt wording.
- **Human review as data**: every accept/reject by a researcher becomes training and
  evaluation data (active learning: ask humans about the most uncertain links first).

## E. Evaluation

- **Gold set:** the 2020 editors' footnotes. Hide them, trace the chapter, score
  line-level precision and recall. **Needs 法鼓山's permission** to use their notes this
  way; add it to the publisher-meeting list.
- **Prompt and pipeline optimisation against that metric**: DSPy-style, instead of
  hand-tuning prompts.
- **Langfuse datasets and experiments** (already run) for regression tracking. A replay
  harness like agent-demo's.
- **Baselines**: exact match only; retrieval only; a commercial deep-research product.

## F. Widening what can be traced (new evidence)

- **OCR for print and scans**: 人生 magazine scans, the 虛雲 print editions, the
  數位典藏 manuscript images. PaddleOCR or a vision-language model (Qwen-VL class).
  Handwriting recognition for 手稿 is harder.
- **Speech alignment for tier-A audio and video**: ASR (Whisper or FunASR class) with
  timestamps, so a spoken teaching is cited **to the second**. The `media` captions are
  "editorially condensed" (agent-demo `04_media_mcp.md`), so they are not verbatim.
- **Page images via IIIF** (SAT already serves IIIF): show the printed Taishō page beside
  the trace, so a researcher can check the digital text against print.

## G. Comparison (對照) — mission 3's second half

- **Claim extraction + stance alignment** across masters (argument mining): what 聖嚴,
  印順 and 太虛 each say about X, aligned by claim, not by keyword.
- **Topic modelling** (BERTopic class) over each master's corpus, to find where they
  overlap and differ.
- **Concept lineage**: follow a term (如來藏, 人間佛教 …) through time using DILA time
  authority dates on each passage.

## H. Researcher-facing surfaces

- **A parallel reader**: his text ↔ canonical passage ↔ commentary, side by side
  (SuttaCentral-style), with the IIIF page image on demand.
- **A graph explorer** (Cytoscape class), and **timeline and map views** driven by the
  authority databases.
- **Reports as documents**: Quarto or Jupyter Book–style publishing, with live links into
  CBETA Online and the 全集 reader at page level. Exports to TEI or Word for scholars.
- **Bring-your-own tool**: researchers who live in Obsidian or Zotero. Export the wiki and
  graph as markdown and CSL-JSON citations.
- **Mission 2 bridge**: publish reviewed research answers as a "golden" MCP server that
  ask.shengyen.org can consume. That is the link between the two products.

## I. Rights and provenance by construction

- Licence and tier on every chunk. A **policy layer** (an OPA/Cedar-style engine or plain
  code) decides per quote: *show text*, *show excerpt ≤ N chars*, or *link only*.
- Corresponds to findings across the wiki: 84000 forbids excerpts without permission; the
  全集 is personal use only; CBETA `Y`/`TX` are excluded from CC.

---

## Where the two named ideas land

| idea | layer | fit | main caution |
|---|---|---|---|
| Karpathy LLM wiki | C (knowledge) | **high**: compounding, educational, matches our `docs/wiki` habit | derived pages must never become evidence |
| pydantic-ai-harness Researcher | B (orchestration) | **medium**: delegation, typed outputs, output caps | web search core is tier C; competes with the deepagents we already run |

**Neither solves layer A**, matching the passage, which is where tracing succeeds or
fails.

## Candidate first experiments (cheap, measurable)

1. **Exact + fuzzy quotation matching vs the gold footnotes.** About 20 sampled 輯 07
   chapters that carry editor notes. Measures how far deterministic methods get.
2. **Dense retrieval on the residue.** The same chapters, using the existing embedder and
   reranker over a CBETA index that has locators. Measures what paraphrase matching adds.
3. **Title resolution.** 《title》 → CBETA work ids via the cbdata API. Measures how much
   it narrows the search.
4. **One hand-worked trace** turned into a wiki page plus graph edges. Shows what the
   knowledge layer would actually hold.

Each experiment is also the tracing trial `vision.md` asks for, so none of them commits
to a framework.
