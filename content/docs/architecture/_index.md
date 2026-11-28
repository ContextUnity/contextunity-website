---
title: "Architecture & Contracts"
weight: 20
sort_by: "weight"
template: "docs_section.html"
page_template: "docs_page.html"
insert_anchor_links: "right"
---

# Architecture & Contracts

Cross-service boundaries, typing contracts, and operational invariants that keep ContextUnity fail-closed and modular.

- **[Platform Boundary](/docs/architecture/platform-boundary/)** — Core vs. consumer project responsibilities.
- **[ContextUnit Protocol](/docs/architecture/contextunit-protocol/)** — Envelope wire format and gRPC service contracts.
- **[Type Boundaries (`L0–L4`)](/docs/architecture/type-boundaries/)** — Strict narrowing and payload key ownership.
- **[Security Model](/docs/architecture/security-model/)** — Four orthogonal security boundaries and threat model.
- **[FinalVerdict & OutcomeObservations](/docs/architecture/final-verdict-outcome-observations/)** — Closed terminal verdicts and delayed Q-learning.
- **[Delivery Readiness](/docs/architecture/delivery-readiness/)** — Completion gates and fail-closed requirements.
- **[Local / Prod Parity](/docs/architecture/local-prod-parity/)** — SQLite/Huey loopback vs. PostgreSQL/Temporal parity.
