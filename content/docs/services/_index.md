---
title: "Core Services"
weight: 10
sort_by: "weight"
template: "docs_section.html"
page_template: "docs_page.html"
insert_anchor_links: "right"
---

# Core Services

ContextUnity separates orchestration, memory, durable execution, security, and human observability into five independent services communicating over typed `ContextUnit` gRPC contracts:

- **[ContextRouter](/docs/services/router/)** — Stateless LangGraph 1.2 runtime, manifest compiler, model pools, and `RouterConductor`.
- **[ContextBrain](/docs/services/brain/)** — Tenant-scoped memory (`Blackboard`, `BrainCell`, `CellEdges`, `BrainSynapse`, `BrainEngram`), Graph-First retrieval, and `UDB`.
- **[ContextWorker](/docs/services/worker/)** — Durable execution kernel with `PATH L` (Huey) and `PATH T` (Temporal) parity across 5 specialized actors.
- **[ContextShield](/docs/services/shield/)** — `ShieldVault`, `ShieldCipher`, `ShieldSigner`, and `ShieldSentry` (`Constitution` + `Effect Authorization`).
- **[ContextForge](/docs/services/forge/)** — Read-only observability workspace, `ForgeLibrarian`, Review Queues, and supervised Lab Mode.
