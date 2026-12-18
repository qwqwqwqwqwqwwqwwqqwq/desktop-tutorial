# Full environment snapshot manifest

This repository commit captures the non-secret parts of the Cloud deployment.

## Included

- `tools/BuildersGate/`: complete BuildersGate source checkout at commit `6e6bfa2fd2e0e53890e1fa675e213affb4294919`.
- `tools/sculta/`: complete Sculta source checkout at commit `bdf85539a2b458ba50e2acd92ec8a15d3bbc048b`.
- `projects/stack-smoke-test/`: Godot project, Blender-processed GLB, original Sculta GLB, MCP hook and project instructions.
- `config/`, `tools/*.py`, `tools/*.mjs`: MCP configuration template and verification/asset-processing scripts.
- `logs/`: deployment and end-to-end verification logs, hashes and Sculta preview assets.
- `runtime-snapshot/python/venv-bgate.tar.gz`: the installed BuildersGate Python environment snapshot, without Python bytecode caches.
- `runtime-snapshot/binaries/`: compressed Linux x86_64 Godot 4.7.2 and Blender 4.3.2 executables.
- `runtime-snapshot/state/`: non-secret project registry pointers and runtime-home settings.

## Deliberately excluded

- Access tokens, auth files, API keys and private credentials.
- `projects/stack-smoke-test/.bgate/`, including the dashboard bearer token and SQLite runtime database.
- Browser profile/cookies, temporary PIDs, `.godot` import caches and Python bytecode caches.
- Upstream Git object databases; the source files and exact upstream commits are included.

## Restore binary snapshots

```bash
gzip -dc runtime-snapshot/binaries/Godot_v4.7.2-stable_linux_x86_64.gz > Godot_v4.7.2-stable_linux_x86_64
chmod +x Godot_v4.7.2-stable_linux_x86_64
gzip -dc runtime-snapshot/binaries/blender-4.3.2-linux-x86_64.gz > blender-4.3.2-linux-x86_64
chmod +x blender-4.3.2-linux-x86_64
```

The original machine also had Python 3.12.14, Node.js 24.22.3, npm 11.19.1, Git 2.56.1 and Docker 29.9.2. System package installation remains OS-specific and is recorded in `DEPLOYMENT_REPORT.md`.
