# Early design ideas — PARKING LOT, NOT A DESIGN

> **Demoted 2026-12-08 (owner): drafted too early, lacks focus.** These are ideas carried
> over from a draft written for a different product (`agent-demo`, 2026-11-19), before the
> missions and source rules existed. Nothing here is decided. Mine it for ideas once a
> focus is chosen; do not read it as the plan. Current focus: **tracing** (`../vision.md`).


*Drafted 2026-12-08. Status: **PROPOSAL** — nothing is built. Carried over from a
design first drafted inside `chiweic/agent-demo` (2026-11-19) and re-scoped for a
separate audience and a separate repo. Numbers marked **(estimate)** are not measured;
numbers with a source were measured in `agent-demo` and are cited there.*

## 0. What this is

A research workbench for **senior practitioners and researchers** working on deeper or
more complex questions in 聖嚴法師's teaching and the canon it draws on. It is a
**separate product** from ask.shengyen.org (問問聖嚴師父), with its own repo, its own
deployment and its own audience. The product name is **not decided** (§10.1); this doc
says "the research site".

Scope of sources (owner, 2026-11-19): **all Dharma Drum Mountain material** — 《法鼓全集》,
影音開示, DDM 新聞・雜誌・問答・心靈小品 — **plus CBETA** sutras and commentaries.

| | ask.shengyen.org | the research site |
|---|---|---|
| who | anonymous public | invited senior practitioners and scholars |
| values | a warm, readable answer, fast | precise sources, original text, completeness, an audit trail |
| latency | first token in seconds | minutes, if progress is visible |
| citations | a link | CBETA canonical refs (T/X 冊・經號・卷・頁欄行), 法鼓全集 edition + page, talk timestamps, exportable |
| worst failure | a cold or preachy answer | misattribution, a fabricated quote, "not found" presented as "never said" |

---

## 1. What a researcher can do

1. **Research report** — a topic or question becomes a structured, cited report
   (問題界定 → 分節論述 → 綜合 → 文獻未見之處 → 參考文獻). §3.
2. **Evidence explorer** — every retrieved passage, filterable by corpus, work, speaker
   and date, with original text. The report's evidence ledger *is* this view's data.
3. **Term tracing** — every place 聖嚴法師 uses a term (心靈環保, 話頭, 默照), ordered by
   date, to show how usage developed. Needs the lexical index (§4).
4. **Sutra ↔ commentary** — a CBETA passage aligned with where 聖嚴法師 comments on it.
5. **Projects** — questions, evidence, notes and reports that persist across sessions.
6. **Citation export** — BibTeX / Zotero (CSL-JSON), and Markdown / PDF reports.

Suggested first version: **reports + evidence explorer** (they share one data model).
Term tracing follows the lexical index; projects and alignment follow use.

---

## 2. Relationship to ask.shengyen.org

Separate repo, separate deployment, **shared infrastructure** — consumed over HTTP,
never imported:

| shared | how the research site uses it | the trap it inherits |
|---|---|---|
| MCP servers `ddc` :8772, `media` :8776, `ddm` :8773, `cbeta` :8768 | its own MCP fleet copies (keyed on its own identity) | Bearer key per server from `~/.config/<svc>_mcp/.env.secret`; a missing one hard-fails graph build |
| Milvus | via the MCP servers | collections live in database **`langchain_demo`**; plain defaults return `[]` with no error |
| model plane (embed / rerank / LLM) | **slow lanes by preference** (§5) | the reranker is token-bound with ~2.5× headroom shared with the public site |
| Logto (`auth.changpt.org`) | a separate application + a `researcher` role | APAC LangSmith endpoint if the LangGraph image is reused |
| the host | own ports, own systemd units, own tunnel | gRPC port collisions are SILENT; never publish on `0.0.0.0` |
| `deep_agents` (sibling repo) | **decision §10.3** — reuse its `task` sub-agent and middleware, or not | |

**Rule:** nothing here may change what ask.shengyen.org serves. No edits to its MCP
fleet, its cells, its `DEEP_AGENTS_SOURCES`, or its analytics.

---

## 3. The report pipeline

```
 question
   ▼
 ① SCOPE ──────► ≤3 clarifying questions if ambiguous
   ▼
 ② PLAN ───────► outline: 4–8 sections = {sub-question, corpora, budget}
   │               ⏸ researcher edits / approves; no retrieval before this
   ▼
 ③ RESEARCH ───► one researcher per section, bounded parallel; writes the
   │               EVIDENCE LEDGER only, never prose
   ▼
 ④ ASSESS ─────► hard rules (code) → model assessment → claim status
   │               + quote gate + entailment gate   (sources.md §3–4)
   ▼
 ⑤ SYNTHESISE ─► sections from the ledger only, each SHOWN AS IT FINISHES;
   │               then 綜合 and 「文獻未見之處」
   ▼
 ⑥ ASSEMBLE ───► Markdown + bibliography by tier + method appendix
```

### Evidence ledger

```python
class Evidence(BaseModel):
    id: str                    # cited as [E12]
    section: str
    source: Literal["ddc", "media", "ddm", "cbeta"]
    tier: Literal["A", "B", "C"]          # closeness to the master — sources.md §2
    holding: Literal["full_text", "reference_only"]
    voice: str                 # who is speaking — sources.md §1
    status: str | None         # 確證/有據/待查/存疑/矛盾 after assessment — sources.md §4
    retrieval: Literal["vector", "lexical"]   # which index found it (§4)
    work: str                  # 《正信的佛教》, talk title, 《大般若經》…
    locator: str               # CBETA T/X ref, 全集 edition+page, talk timestamp
    date: str | None           # of the work/talk — term tracing needs it
    source_url: str
    passage: str               # verbatim, untruncated
    claim: str
```

Separating *finding* from *writing* makes every later check mechanical, keeps synthesis
over a compact ledger, and gives the researcher the audit trail.

### Assess
Governed by **`../sources.md`** (tiers, holding, voice, claim status) — that file wins where
this one disagrees.

- **Quote gate** (no LLM): every 「」 quote must be a substring of a ledger passage after
  normalisation; a miss is dropped and paraphrased with its citation — never repaired.
- **Entailment gate**: does `[E12]` support the sentence citing it? Unsupported → re-cite
  or cut.

### Method appendix (new for this audience)
Every report ends with: the approved outline, every query run per section with its index
(vector / lexical), corpora searched and excluded, evidence count per section, and gate
drops. Researchers judge a result by its method.

---

## 4. Retrieval: vector is not enough

Vector search returns the top-k *similar* passages. It cannot support "聖嚴法師 discusses
this in 14 places", and it misses exact-term occurrences. Term tracing, concordance and any
completeness claim need a **lexical full-text index** over the same corpora.

- Every claim of completeness must cite a **lexical** search; a vector-only finding may
  say "found in", never "only in" or "N times".
- 「文獻未見之處」 may only ever say "not found in the searched scope", never "never said".
  The scope is listed in the method appendix.
- Index choice (Milvus BM25 sparse vs. a separate engine such as OpenSearch / Postgres
  with a CJK tokenizer) — **open, §10.6**. Chinese tokenisation of 文言 and Buddhist terms
  is the hard part; character n-grams are the safe baseline.

### CBETA prerequisite — before launch, not after
`cbeta`'s `retrieve` passages carry title-based book ids (chunk metadata has `book_title`
but no `work`/`juan`), so they do not join to `get_chapter` and have **no canonical
locator**. A researcher cannot use a canon citation without one. **Re-ingest with
`work` / `juan` / 頁欄行 is phase 1.** Until then canon evidence is labelled
「CBETA（出處待補）」 and never given an invented locator. Also: confirm `cbeta`'s compose
targets the live `rag_bot_qwen3h200_*` stack — it has never carried production load.

---

## 5. Capacity: slow lanes on purpose

The reranker sustains ~78–94k prompt tokens/s with ~2.5× headroom at the public site's
peak (`agent-demo` `docs/model_plane_capacity.md`). One report ≈ 36 retrievals in a few
minutes **(estimate)** vs ~2 per chat turn. The research site must not take the public
site's first-token time with it.

- **Rerank on the backup lanes** — the local 3090 Qwen3-Reranker-4B (via its template
  shim) and/or DeepInfra's exact-4B (qualified at the noise floor, ~1.8 s RTT). Too slow
  for chat, fine for a background report. Never the H200 rerank lane by default.
- **LLM on `deepseek` / `openrouter`**, not the H200 27B that serves most public chat —
  a cold 152k-token prefill measured 37.48 s there and would delay chat's first tokens.
- **Never deepen `media` reranking** for research; recall comes from the lexical index.
- Concurrency cap per deployment (start: 2 running reports, the rest queued with a
  visible position). Budgets are server-owned; the outline editor cannot raise them.
- **Proof before launch:** a staged burst of reports while the public site's replay gate
  runs with its first-token ceilings. Public TTFT must not move.

---

## 6. Access

Invite-only: Logto application for the research site + a `researcher` role; no guests.
Per-user daily quota. Who is invited — individuals or institutions — is §10.2.

---

## 7. Delivery

- **Backend:** a LangGraph graph `deep_research` (or a plain Python service — §10.4),
  background runs, `interrupt()` for outline approval, custom stream events
  (`section_started`, `evidence_count`, `verifying`, `section_done`, `done`).
- **Storage:** its own Postgres database — `reports`, `evidence`, `projects`, `notes`.
  Not the public site's `langgraph` / `agent_demo` schema.
- **Frontend:** report view with footnotes that open the cited passage; evidence explorer;
  outline editor; progress view; export.
- **Deploy:** own systemd units, own loopback ports (pick a range that collides with
  nothing in `agent-demo`'s cell table, including gRPC/pprof if the LangGraph image is
  used), own tunnel for research.shengyen.org.

---

## 8. Telemetry

Own Langfuse project or a distinct `environment` / release prefix, so no research trace
can land in the public site's dashboards. One report = one trace; root attributes
`report.sections`, `report.evidence_count`, `report.lexical_queries`,
`report.quote_gate_drops`, `report.entailment_flags`, `report.wall_s`.

---

## 9. Evaluation

Judge-free first (an LLM judge disagreed with itself 13% of the time on `agent-demo`'s
rubric):

| metric | gate |
|---|---|
| quote fidelity after gate | 1.0 (anything less is a bug) |
| misattribution to 聖嚴法師 (citation not his own work) | 0 |
| tier blending (sutra text presented as his words, or vice versa) | 0 |
| canon citations with a canonical locator | 1.0 after the re-ingest |
| citation coverage of substantive sentences | ≥ 0.9 |
| entailment | ≥ 0.9 |
| gap honesty on seeded unanswerable questions | reported, then gated |
| completeness claims backed by a lexical search | 1.0 |

Eval set: ~30 questions written **with** a domain reviewer (法師 / DDM or 法鼓文理學院
scholar) — doctrine, practice, comparative, canon-commentary (≥8 need CBETA beside DDM),
term-tracing, plus 5 unanswerable. Expert review of sampled reports is the real gate.

---

## 10. Decisions open

1. **Product name** — the site needs one; ask.shengyen.org's is 問問聖嚴師父.
2. **Who gets in** — invited individuals, institutions (DILA / 法鼓文理學院), or both.
3. **Reuse `deep_agents`** — import its sub-agent + middleware stack (shared code, shared
   release coupling) or start clean.
4. **Backend runtime** — LangGraph server image (consistent with ask.shengyen.org's ops)
   or a plain FastAPI service (fewer moving parts for a low-traffic site).
5. **First version** — reports + evidence explorer (recommended), or reports only.
6. **Lexical index** — Milvus BM25 vs a separate engine; tokenizer for 文言.
7. **Hsingyun corpus** — out of scope today; comparative study may argue for it later.
8. **Domain reviewer** for the eval set.

---

## 11. Rollout

| phase | scope | exit |
|---|---|---|
| 0 | repo, decisions §10, eval set drafted with the reviewer | decisions recorded |
| 1a | CBETA locator re-ingest; lexical index over the four corpora | canon passage → canonical locator; term query returns exhaustive hits |
| 1b | report pipeline, CLI only | §9 gates on 30 questions; expert review of 10 |
| 2 | web UI (reports + explorer), invite-only, own deployment | staged burst leaves public TTFT unchanged |
| 3 | term tracing, projects, sutra↔commentary alignment, export | researcher feedback |
