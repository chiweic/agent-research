# CLAUDE.md

Guidance for Claude Code in this repository.

## What this is
research.shengyen.org — a research workbench for senior practitioners and researchers
(cited reports, evidence explorer) over the Dharma Drum Mountain corpus + CBETA.
Read `docs/vision.md` (missions, current focus: tracing) and `docs/sources.md` (source
tiers, evidence rules). `docs/architecture.md` is a **working draft, not the design of
record** — vision.md and sources.md outrank it. `docs/notes/` holds parked ideas, not
decisions. **Never store 法鼓全集 text in this repo** (architecture.md, Pillar 1). The product name is NOT decided; do not invent one.

## Boundary with ask.shengyen.org
`chiweic/agent-demo` serves the public site (問問聖嚴師父). **Nothing done here may change
what it serves**: do not edit its MCP fleet, cells, `DEEP_AGENTS_SOURCES`, nginx :2500,
or its Langfuse environment. Shared services are consumed over HTTP only.

## Traps inherited from the shared infrastructure
- Milvus collections live in database `langchain_demo`; default connections return `[]`
  with no error. Always pass `db_name`.
- Each MCP server needs its Bearer key from `~/.config/<svc>_mcp/.env.secret`.
- `cbeta` passages lack canonical locators until the re-ingest (design §4). Never
  fabricate a T/X reference.
- The reranker is shared and token-bound (~2.5x headroom at public peak). Use the
  backup rerank lanes and non-H200 LLM lanes by default (design §5).
- Publish ports on explicit addresses (127.0.0.1 / docker gateway), never 0.0.0.0.
- If the LangGraph server image is used: its gRPC/pprof ports collide SILENTLY with
  agent-demo's cells — pick a distinct range.
- Vendor credentials belong in `~/.config/deep_agents/` or this project's own config dir,
  never in an MCP server's directory.

## Research integrity rules (the product's core)
- Quotes must be verbatim substrings of retrieved passages.
- Attribute to 聖嚴法師 only what his own works say; label who is speaking.
- Never blend sutra text with commentary.
- "Not found in the searched scope" is the only licensed absence claim; completeness
  claims require a lexical search.

## Conventions
- User-facing output: 繁體中文.
- `main` is the only long-lived branch; short topic branches merge back.
