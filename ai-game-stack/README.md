# AI Game Development Stack

This directory contains the reproducible deployment bundle from the Cloud environment.

- Deployment report: [`DEPLOYMENT_REPORT.md`](DEPLOYMENT_REPORT.md)
- Godot smoke-test project: [`projects/stack-smoke-test`](projects/stack-smoke-test)
- MCP configuration template: [`config/codex-mcp.toml`](config/codex-mcp.toml)
- Full tool source snapshots: [`tools/BuildersGate`](tools/BuildersGate) and [`tools/sculta`](tools/sculta)
- Full snapshot manifest: [`SNAPSHOT_MANIFEST.md`](SNAPSHOT_MANIFEST.md)
- Runtime/binary snapshots: [`runtime-snapshot`](runtime-snapshot)
- Verification logs and Sculta preview artifacts: [`logs`](logs)
- Upstream source pins: [`SOURCES.md`](SOURCES.md)

The bundle intentionally excludes virtual environments, package caches, `.godot` import caches, BuildersGate private `.bgate` state, dashboard tokens, and temporary runtime directories.
