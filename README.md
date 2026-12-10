# research.shengyen.org

A research workbench for senior practitioners and researchers in 聖嚴法師's teaching —
cited research reports and an evidence explorer over the Dharma Drum Mountain corpus
and CBETA.

**Status: design only.** Read in order:

1. [`docs/vision.md`](docs/vision.md) — missions, principles (draft)
2. [`docs/sources.md`](docs/sources.md) — source tiers and evidence assessment (draft)
3. [`docs/source_inventory.md`](docs/source_inventory.md) — known sources, unclassified
4. [`docs/wiki/`](docs/wiki/README.md) — one page per visited source
5. [`docs/architecture.md`](docs/architecture.md) — working architecture (**draft**, not the design of record)
6. [`docs/findings/`](docs/findings/) — measurements, e.g. what 聖嚴法師 cites (全集 sample)

**Sources: top-level survey done (2026-12-09)**. Every known source has a wiki page or an
"unreachable" entry. Tier decisions, permissions and depth come later, as tracing needs them.

Current focus: **tracing (溯源)**. `docs/notes/` holds parked ideas, not decisions.

Separate from ask.shengyen.org (問問聖嚴師父, repo `chiweic/agent-demo`) by intent:
different audience, different deployment. Shared infrastructure (MCP servers, Milvus,
model plane, Logto) is consumed over HTTP, never imported.
