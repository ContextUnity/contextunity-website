# ContextUnity Website

Public landing page and synchronized documentation portal for [ContextUnity](https://contextunity.com), built with [Zola](https://www.getzola.org/).

## Local Development

```bash
# Sync documentation from ../contextunity, build, and verify internal links
./build.sh check

# Start local preview server with live reload (http://127.0.0.1:1111)
./build.sh serve
```

## Documentation Sync

`sync-docs.py` imports curated architecture docs, service guides, ADRs, and the platform roadmap from `../contextunity` (or `CU_DOCS_REPO_ROOT` in CI) into `content/docs/`.

## Deployment

- `.github/workflows/deploy.yml` runs on `push` to `main`, `workflow_dispatch`, and `repository_dispatch` (`docs-updated` from `ContextUnity/contextunity`).
- Builds static output with Zola and deploys `public/` to **GitHub Pages** (`actions/deploy-pages@v4`).

## ACDD Workflow

Update the site and verify links against `../contextunity` using:

```bash
acdd start --goal "Update website for v0.6 docs and release" --workflow website_update
```
