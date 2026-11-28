#!/usr/bin/env python3
"""Assemble the human-oriented Zola documentation tree in content/docs/.

Reads live canonical Markdown docs from ContextUnity (`CU_DOCS_REPO_ROOT` or
`../contextunity`) and curated guides from `pages/*.md.in`, organizing them
into 5 top-level sections:
  1. Getting Started (/docs/getting-started/)
  2. Core Services   (/docs/services/)
  3. Architecture    (/docs/architecture/)
  4. ADRs            (/docs/adr/)
  5. Roadmap         (/docs/roadmap/)
"""

from __future__ import annotations

import os
import re
import shutil
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parent
DOCS_REPO_ROOT = Path(os.environ.get("CU_DOCS_REPO_ROOT", SITE_DIR.parent / "contextunity")).resolve()
PAGES_DIR = SITE_DIR / "pages"
OUT_DOCS = SITE_DIR / "content" / "docs"
GITHUB_BLOB = "https://github.com/ContextUnity/contextunity/blob/main"

ALLOWED_FRONTMATTER_KEYS = {
    "title",
    "description",
    "date",
    "updated",
    "weight",
    "draft",
    "slug",
    "path",
    "aliases",
    "authors",
    "template",
    "in_search_index",
    "sort_by",
    "page_template",
    "paginate_by",
    "render",
    "transparent",
    "insert_anchor_links",
}

ALERT_TITLES = {
    "NOTE": "Note",
    "TIP": "Tip",
    "IMPORTANT": "Important",
    "WARNING": "Warning",
    "CAUTION": "Caution",
}

# Exact repo-relative doc -> website route mapping
ROUTE_MAP = {
    "README.md": "/docs/getting-started/overview/",
    "docs/README.md": "/docs/",
    "docs/environment.md": "/docs/getting-started/environment/",
    "docs/architecture/cli-architecture.md": "/docs/getting-started/cli-architecture/",
    "docs/architecture/manifest-specification.md": "/docs/getting-started/manifest-specification/",
    "docs/architecture/router-architecture.md": "/docs/services/router/",
    "docs/architecture/brain-service.md": "/docs/services/brain/",
    "docs/architecture/worker-temporal.md": "/docs/services/worker/",
    "docs/architecture/shield-service.md": "/docs/services/shield/",
    "docs/architecture/forge-service.md": "/docs/services/forge/",
    "docs/architecture/platform-boundary.md": "/docs/architecture/platform-boundary/",
    "docs/architecture/contextunit-protocol.md": "/docs/architecture/contextunit-protocol/",
    "docs/architecture/type-boundaries.md": "/docs/architecture/type-boundaries/",
    "docs/architecture/security-model.md": "/docs/architecture/security-model/",
    "docs/architecture/final-verdict-outcome-observations.md": "/docs/architecture/final-verdict-outcome-observations/",
    "docs/architecture/delivery-readiness.md": "/docs/architecture/delivery-readiness/",
    "docs/architecture/local-prod-parity.md": "/docs/architecture/local-prod-parity/",
    "docs/adr/index.md": "/docs/adr/",
    "docs/adr/0001-agentic-swarm-ecosystem.md": "/docs/adr/0001-agentic-swarm-ecosystem/",
    "docs/adr/0002-manifest-first-architecture.md": "/docs/adr/0002-manifest-first-architecture/",
    "docs/adr/0004-flat-memory-as-medium.md": "/docs/adr/0004-flat-memory-as-medium/",
    "docs/adr/0006-sandwich-architecture.md": "/docs/adr/0006-sandwich-architecture/",
    "docs/adr/0007-governance-is-not-storage.md": "/docs/adr/0007-governance-is-not-storage/",
    "docs/adr/0008-recovery-is-not-continuity.md": "/docs/adr/0008-recovery-is-not-continuity/",
    "docs/adr/0010-wiki-first-compilation.md": "/docs/adr/0010-wiki-first-compilation/",
    "docs/adr/0011-graph-first-vector-fallback.md": "/docs/adr/0011-graph-first-vector-fallback/",
    "docs/adr/0014-execution-trace-udb-observability-boundary.md": "/docs/adr/0014-execution-trace-udb-observability-boundary/",
    "docs/adr/0015-encrypted-external-object-offload.md": "/docs/adr/0015-encrypted-external-object-offload/",
    "docs/adr/0016-bounded-graph-run-and-durable-goal-workflow.md": "/docs/adr/0016-bounded-graph-run-and-durable-goal-workflow/",
    "docs/adr/0017-auth-runtime-postures-and-signed-project-binding.md": "/docs/adr/0017-auth-runtime-postures-and-signed-project-binding/",
    "docs/adr/0018-execution-evidence-and-memory-formation.md": "/docs/adr/0018-execution-evidence-and-memory-formation/",
    "docs/roadmap.md": "/docs/roadmap/platform-roadmap/",
    "docs/development/release.md": "/docs/roadmap/release/",
    "TESTS.md": "/docs/roadmap/tests/",
    "docs/testing/independent-review.md": "/docs/roadmap/independent-review/",
}

ADR_DOCS = [
    ("docs/adr/0001-agentic-swarm-ecosystem.md", "adr/0001-agentic-swarm-ecosystem.md", 10),
    ("docs/adr/0002-manifest-first-architecture.md", "adr/0002-manifest-first-architecture.md", 20),
    ("docs/adr/0004-flat-memory-as-medium.md", "adr/0004-flat-memory-as-medium.md", 30),
    ("docs/adr/0006-sandwich-architecture.md", "adr/0006-sandwich-architecture.md", 40),
    ("docs/adr/0007-governance-is-not-storage.md", "adr/0007-governance-is-not-storage.md", 50),
    ("docs/adr/0008-recovery-is-not-continuity.md", "adr/0008-recovery-is-not-continuity.md", 60),
    ("docs/adr/0010-wiki-first-compilation.md", "adr/0010-wiki-first-compilation.md", 70),
    ("docs/adr/0011-graph-first-vector-fallback.md", "adr/0011-graph-first-vector-fallback.md", 80),
    ("docs/adr/0014-execution-trace-udb-observability-boundary.md", "adr/0014-execution-trace-udb-observability-boundary.md", 90),
    ("docs/adr/0015-encrypted-external-object-offload.md", "adr/0015-encrypted-external-object-offload.md", 100),
    ("docs/adr/0016-bounded-graph-run-and-durable-goal-workflow.md", "adr/0016-bounded-graph-run-and-durable-goal-workflow.md", 110),
    ("docs/adr/0017-auth-runtime-postures-and-signed-project-binding.md", "adr/0017-auth-runtime-postures-and-signed-project-binding.md", 120),
    ("docs/adr/0018-execution-evidence-and-memory-formation.md", "adr/0018-execution-evidence-and-memory-formation.md", 130),
]


def strip_and_parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw_fm = text[4:end]
    body = text[end + 5 :]
    meta: dict[str, str] = {}
    for line in raw_fm.splitlines():
        if ":" in line and not line.startswith(" ") and not line.startswith("-"):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, body


def infer_title(body: str, fallback: str) -> str:
    for line in body.splitlines():
        m = re.match(r"^#\s+(.+?)\s*$", line)
        if m:
            return m.group(1).strip()
    return fallback.replace("-", " ").replace("_", " ").title()


def yaml_quote(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def build_frontmatter(
    *,
    title: str,
    weight: int,
    is_section: bool,
    extra: dict[str, str],
) -> str:
    lines = ["---", f"title: {yaml_quote(title)}", f"weight: {weight}"]
    if is_section:
        lines.append('sort_by: "weight"')
        lines.append('template: "docs_section.html"')
        lines.append('page_template: "docs_page.html"')
        lines.append('insert_anchor_links: "right"')
    else:
        lines.append('template: "docs_page.html"')
        lines.append('insert_anchor_links: "right"')
    if extra:
        lines.append("extra:")
        for k, v in sorted(extra.items()):
            lines.append(f"  {k}: {yaml_quote(v)}")
    lines.append("---\n")
    return "\n".join(lines)


def convert_github_alerts(body: str) -> str:
    lines = body.splitlines()
    out: list[str] = []
    i = 0
    in_fence = False

    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            i += 1
            continue

        if not in_fence:
            m = re.match(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\](.*)$", line.strip())
            if m:
                kind = m.group(1)
                inline_rest = m.group(2).strip()
                title = inline_rest if inline_rest else ALERT_TITLES[kind]
                alert_lines: list[str] = []
                i += 1
                while i < len(lines) and lines[i].lstrip().startswith(">"):
                    stripped = re.sub(r"^>\s?", "", lines[i].lstrip())
                    alert_lines.append(stripped)
                    i += 1
                inner = "\n".join(alert_lines).strip()
                out.append(f'<div class="callout callout-{kind.lower()}">')
                out.append(f'<div class="callout-title">{title}</div>')
                if inner:
                    out.append("")
                    out.append(inner)
                    out.append("")
                out.append("</div>")
                continue

        out.append(line)
        i += 1

    return "\n".join(out) + "\n"


def rewrite_links(body: str, rel_repo_path: Path | None) -> str:
    if rel_repo_path is None:
        return body

    link_re = re.compile(r"(!?\[[^\]]*\])\(([^)\s]+)\)")

    def resolve_target(raw_target: str) -> str:
        if raw_target.startswith(("http://", "https://", "mailto:", "#", "/", "data:")):
            return raw_target

        if "#" in raw_target:
            path_part, frag = raw_target.split("#", 1)
            frag_suffix = f"#{frag}"
        else:
            path_part, frag_suffix = raw_target, ""

        if not path_part:
            return raw_target

        resolved = (DOCS_REPO_ROOT / rel_repo_path.parent / path_part).resolve()
        try:
            repo_rel = resolved.relative_to(DOCS_REPO_ROOT)
        except ValueError:
            return raw_target

        repo_rel_str = repo_rel.as_posix()
        if repo_rel_str in ROUTE_MAP:
            base = ROUTE_MAP[repo_rel_str]
            if "#" in base and frag_suffix:
                return base.split("#", 1)[0] + frag_suffix
            return f"{base}{frag_suffix}"

        return f"{GITHUB_BLOB}/{repo_rel_str}{frag_suffix}"

    out_lines: list[str] = []
    in_fence = False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
            continue
        out_lines.append(link_re.sub(lambda m: f"{m.group(1)}({resolve_target(m.group(2))})", line))
    return "\n".join(out_lines) + "\n"


def escape_zola_shortcodes(body: str) -> str:
    if "{{" not in body and "{%" not in body:
        return body
    return body.replace("{%", "{% raw %}{%{% endraw %}").replace("{{", "{% raw %}{{{% endraw %}")


def process_markdown_body(raw_text: str, rel_repo_path: Path | None) -> tuple[dict[str, str], str]:
    meta, body = strip_and_parse_frontmatter(raw_text)
    body = rewrite_links(body, rel_repo_path)
    body = convert_github_alerts(body)
    body = escape_zola_shortcodes(body)
    return meta, body.lstrip("\n")


def write_doc(
    dst_rel: str,
    *,
    title: str,
    weight: int,
    is_section: bool,
    body: str,
    extra: dict[str, str] | None = None,
) -> None:
    dst_path = OUT_DOCS / dst_rel
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    fm = build_frontmatter(title=title, weight=weight, is_section=is_section, extra=extra or {})
    dst_path.write_text(fm + "\n" + body.lstrip("\n"), encoding="utf-8")


def emit_from_repo(
    src_rel: str,
    dst_rel: str,
    *,
    weight: int,
    title: str | None = None,
    is_section: bool = False,
) -> None:
    rel = Path(src_rel)
    raw = (DOCS_REPO_ROOT / rel).read_text(encoding="utf-8")
    meta, body = process_markdown_body(raw, rel)
    resolved_title = title or meta.get("title") or infer_title(body, rel.stem)
    extra = {k: v for k, v in meta.items() if k not in ALLOWED_FRONTMATTER_KEYS}
    write_doc(dst_rel, title=resolved_title, weight=weight, is_section=is_section, body=body, extra=extra)


def emit_from_curated(
    curated_name: str,
    dst_rel: str,
    *,
    weight: int,
    title: str,
    is_section: bool = False,
) -> None:
    raw = (PAGES_DIR / curated_name).read_text(encoding="utf-8")
    meta, body = process_markdown_body(raw, None)
    write_doc(dst_rel, title=title, weight=weight, is_section=is_section, body=body, extra=meta)


def main() -> None:
    if not DOCS_REPO_ROOT.exists():
        raise SystemExit(f"ContextUnity docs repo not found at {DOCS_REPO_ROOT}")

    if OUT_DOCS.exists():
        shutil.rmtree(OUT_DOCS)
    OUT_DOCS.mkdir(parents=True, exist_ok=True)

    # Documentation Hub root
    emit_from_curated("docs_root.md.in", "_index.md", weight=1, title="Documentation", is_section=True)

    # 1. Getting Started
    emit_from_curated("getting_started_index.md.in", "getting-started/_index.md", weight=5, title="Getting Started", is_section=True)
    emit_from_curated("quickstart.md.in", "getting-started/quickstart.md", weight=10, title="5-Minute Quickstart")
    emit_from_curated("manifesto.md.in", "getting-started/manifesto.md", weight=12, title="ContextUnity Manifesto")
    emit_from_repo("README.md", "getting-started/overview.md", weight=15, title="Platform Overview")
    emit_from_repo("docs/architecture/cli-architecture.md", "getting-started/cli-architecture.md", weight=20, title="CLI Architecture")
    emit_from_repo("docs/architecture/manifest-specification.md", "getting-started/manifest-specification.md", weight=30, title="Project Manifest Specification")
    emit_from_repo("docs/environment.md", "getting-started/environment.md", weight=40, title="Environment & Ports")

    # 2. Core Services
    emit_from_curated("services_index.md.in", "services/_index.md", weight=10, title="Core Services", is_section=True)
    emit_from_repo("docs/architecture/router-architecture.md", "services/router.md", weight=10, title="ContextRouter")
    emit_from_repo("docs/architecture/brain-service.md", "services/brain.md", weight=20, title="ContextBrain")
    emit_from_repo("docs/architecture/worker-temporal.md", "services/worker.md", weight=30, title="ContextWorker")
    emit_from_repo("docs/architecture/shield-service.md", "services/shield.md", weight=40, title="ContextShield")
    emit_from_repo("docs/architecture/forge-service.md", "services/forge.md", weight=50, title="ContextForge")

    # 3. Architecture & Contracts
    emit_from_curated("architecture_index.md.in", "architecture/_index.md", weight=20, title="Architecture & Contracts", is_section=True)
    emit_from_repo("docs/architecture/platform-boundary.md", "architecture/platform-boundary.md", weight=10, title="Platform Boundary")
    emit_from_repo("docs/architecture/contextunit-protocol.md", "architecture/contextunit-protocol.md", weight=20, title="ContextUnit Protocol")
    emit_from_repo("docs/architecture/type-boundaries.md", "architecture/type-boundaries.md", weight=30, title="Type Boundaries (L0–L4)")
    emit_from_repo("docs/architecture/security-model.md", "architecture/security-model.md", weight=40, title="Security Model")
    emit_from_repo("docs/architecture/final-verdict-outcome-observations.md", "architecture/final-verdict-outcome-observations.md", weight=50, title="FinalVerdict & OutcomeObservations")
    emit_from_repo("docs/architecture/delivery-readiness.md", "architecture/delivery-readiness.md", weight=60, title="Delivery Readiness")
    emit_from_repo("docs/architecture/local-prod-parity.md", "architecture/local-prod-parity.md", weight=70, title="Local / Prod Parity")

    # 4. Architecture Decision Records
    emit_from_repo("docs/adr/index.md", "adr/_index.md", weight=30, title="Architecture Decision Records", is_section=True)
    for src_rel, dst_rel, weight in ADR_DOCS:
        emit_from_repo(src_rel, dst_rel, weight=weight)

    # 5. Roadmap & Testing
    emit_from_curated("roadmap_index.md.in", "roadmap/_index.md", weight=40, title="Roadmap & Testing", is_section=True)
    emit_from_repo("docs/roadmap.md", "roadmap/platform-roadmap.md", weight=10, title="Platform Roadmap (0.6 → 0.14)")
    emit_from_repo("docs/development/release.md", "roadmap/release.md", weight=20, title="Release & Packaging")
    emit_from_repo("TESTS.md", "roadmap/tests.md", weight=30, title="Testing Standards")
    emit_from_repo("docs/testing/independent-review.md", "roadmap/independent-review.md", weight=40, title="Independent Review")

    count = sum(1 for _ in OUT_DOCS.rglob("*.md"))
    print(f"Synced {count} documentation files from {DOCS_REPO_ROOT} into {OUT_DOCS.relative_to(SITE_DIR)}")


if __name__ == "__main__":
    main()
