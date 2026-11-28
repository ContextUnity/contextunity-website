---
title: "5-Minute Quickstart"
weight: 10
template: "docs_page.html"
insert_anchor_links: "right"
---

# 5-Minute Quickstart

Start a complete local ContextUnity mesh on `127.0.0.1` with zero external cloud dependencies.

## 1. Install CLI & Workspace

```bash
# Install the unified operator CLI
uv tool install contextunity-cli

# Or clone the monorepo for full service development
git clone https://github.com/ContextUnity/contextunity.git
cd contextunity && uv sync --all-packages
```

## 2. Initialize Local Config (`C0`)

```bash
contextunity config init
```

This creates `~/.contextunity/` with `contextunity.yml` and per-service `C0` configs (`router.yml`, `brain.yml`, `worker.yml`, `shield.yml`, `forge.yml`), plus a loopback `CU_PLATFORM_SECRET` (`Stage A` auth).

## 3. Start the Local Service Mesh

```bash
contextunity local up
```

Default loopback endpoints:
- **ContextRouter**: `127.0.0.1:50050` (gRPC)
- **ContextBrain**: `127.0.0.1:50051` (gRPC + SQLite)
- **ContextWorker**: `127.0.0.1:50052` (gRPC + Huey)
- **ContextShield**: `127.0.0.1:50054` (gRPC)
- **ContextForge**: `127.0.0.1:8300` (Dashboard + MCP)

## 4. Validate & Run a Project Manifest

```bash
contextunity router validate --manifest contextunity.project.yaml
contextunity agent run --graph assistant --input '{"question": "Summarize architecture"}'
```
