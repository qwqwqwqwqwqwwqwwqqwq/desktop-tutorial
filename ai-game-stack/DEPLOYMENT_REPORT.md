# AI 游戏开发工具链部署报告

执行结论：核心无头工具链已在当前 Debian 云环境完成部署并通过端到端验证；Sculta → Blender → Godot → Git 与 BuildersGate MCP 适配链路可用。Codex MCP 配置已写入用户级配置，但本次真实 Codex 模型会话因 guest 中的登录令牌失效而未能完成模型驱动调用，详见“未完成/限制”。

## 部署环境

- OS / 架构：Debian GNU/Linux 13 (trixie) / x86_64；Linux kernel 6.18.64
- CPU / 内存 / 磁盘 / GPU：3 vCPU / 9.7 GiB RAM / 工作盘约 7.5 GiB 可用 / 无 NVIDIA GPU
- 持久化根目录：`/workspace/ai-game-stack`
- AI 客户端：Codex CLI 0.172.0-alpha.2；当前云 guest 的 Codex access token 已失效
- 图形环境：`DISPLAY` 未设置；未进行 Godot 可视化截图验收
- Docker：29.9.2 可用，但本次按无头原生路径部署，未使用容器

## 工具与版本

| 组件 | 实际版本 / 路径 | 状态 |
| --- | --- | --- |
| Godot | 4.7.2.stable.official.ed1daf0bf；`/usr/local/bin/godot` | 已验证：Compatibility 项目导入、运行、交互测试通过 |
| Blender | 4.3.2；`/usr/bin/blender` | 已验证：导入 Sculta GLB、重命名网格/材质、重新导出 GLB |
| Sculta | 0.4.8-dev；commit `bdf85539a2b458ba50e2acd92ec8a15d3bbc048b`；本地 Node CLI/MCP | 已验证：严格 CLI、MCP tools/list、MCP eval 调用 |
| BuildersGate | package 0.1.46；commit `6e6bfa2fd2e0e53890e1fa675e213affb4294919`；`venv-bgate` | 已验证：MCP tools/list、doctor、项目状态、Godot 检查/运行适配器 |
| Git | 2.56.1 | 已验证：项目初始化、两次测试提交、工作区干净 |
| Codex MCP | `/home/agent/.codex/config.toml` | 已配置：`builders-gate` 与 `sculta` 两个 stdio server；持久化配置写入成功 |

BuildersGate doctor 的核心能力为 green：Python、Godot、Blender、Node、ffmpeg/ffprobe 均可用。缺少 Godot Web export templates、Playwright、art API key、GPU 本地生成运行时、Aseprite 和 Unity；这些不是本阶段无头核心验收的必要项。Unity 未安装，按交接文档要求暂缓。

## MCP 验收

### Sculta

- `initialize`：成功，server `sculta-mcp`，version `0.4.8-dev`
- `tools/list`：成功，工具为 `eval`、`inspect`、`tx`、`export`
- 实际 `tools/call`：`eval`，`strict=true`，代码 `part = box(1, 1, 0.2) | cut(cyl(0.2, 1))`
- 返回：`WT=ok`、`NM=0`、`B=0`、`g=1`、`vol=0.175`

### BuildersGate

- `initialize`：成功，server `builders-gate`，version `1.30.0`
- `tools/list`：成功，返回 198 个工具；包含 `bgate_doctor`、`project_status`、`godot_check_project`、`godot_run`
- 实际工具调用：
  - `bgate_doctor(refresh=true)`：成功；识别 Codex CLI 已注册、Godot 4.7.2、Blender 4.3.2
  - `project_status(project_dir=...)`：成功；识别 Stack Smoke Test 为 3D Godot 项目
  - `godot_check_project(...)`：成功；`ok=true`、`errors=[]`、export lint 无 blocking finding
  - `godot_run(...)`：成功；返回 `BGATE_GODOT_ASSET_LOADED=true`

配置位置与模板：

- 实际 Codex 用户配置：`/home/agent/.codex/config.toml`
- 可复用模板：`/workspace/ai-game-stack/config/codex-mcp.toml`
- BuildersGate 用户运行状态目录：`/workspace/ai-game-stack/bgate-home`
- 项目 hook：`projects/stack-smoke-test/.claude/settings.json`

## 端到端验收

- 测试工程：`/workspace/ai-game-stack/projects/stack-smoke-test`
- Sculta 原始 GLB：`projects/stack-smoke-test/assets/sculta_part.glb`
- Blender 处理 GLB：`projects/stack-smoke-test/assets/processed_part.glb`
- Sculta 证据：`logs/artifacts/sculta_part.glb`、`sculta_part.png`、`sculta_part.svg`
- Godot 渲染器：`renderer/rendering_method="gl_compatibility"`
- Godot 初次运行：资产加载成功、互动次数 1、旋转增量 `0.785` rad、`GODOT_TEST_PASS=1`
- 验证性修改：将 `main.gd` 的旋转从 45° 改为 60°；复测旋转增量 `1.047` rad、资产加载成功、`GODOT_TEST_PASS=1`
- BuildersGate 复测：Godot check 与 adapter run 均通过，无错误
- Git 提交：
  - `f5c888c` — `chore: initialize stack smoke test`
  - `2f1aec8` — `test: verify interaction change through Godot`
- hook 验收：已安装，`matcher=Bash|Write|Edit|MultiEdit|NotebookEdit|Read|NotebookRead|Glob|Grep`

## 证据文件

- CLI 严格烟测：`logs/sculta-cli-smoke.log`
- Sculta MCP：`logs/sculta-mcp-probe.jsonl`、`logs/sculta-mcp-live.json`
- Blender：`logs/blender-process.log`
- Godot 初次/复测：`logs/godot-run-clean.log`、`logs/godot-run-after-change.log`
- BuildersGate MCP：`logs/buildersgate-mcp-live.json`、`logs/buildersgate-mcp-after-change.json`
- 版本/哈希：`logs/artifact-sha256.txt`
- 直接 MCP 探测脚本：`tools/sculta_mcp_probe.mjs`、`tools/mcp_probe.py`

## 状态与限制

- **已验证：** Godot、Blender 后台 GLB 流水线、Sculta CLI/MCP、BuildersGate MCP、Godot Compatibility 逻辑运行、Git 追踪与项目 hook。
- **已配置、待真实模型会话复测：** Codex 已加载 MCP 配置；尝试执行一次真实 `codex exec` 时，服务端返回 HTTP 401/451，提示 access token 已失效或当前账号已登出，因此没有虚构模型工具调用结果。
- **部分可用：** Godot/Blender 的独立实时编辑器 MCP 未安装；当前无 GUI，因此只验收无头能力和 Sculta 真实预览 PNG，未验收 Godot 游戏截图或实时编辑器桥接。
- **未请求/暂缓：** Unity、付费生成 API、艺术生成密钥、Godot Web export templates。
- Blender 输出有 Draco 压缩库不可用提示，但 GLB 导入、重命名和重新导出均成功，输出文件非空且已被 Godot 导入。

## 再次运行与回滚

```bash
ROOT=/workspace/ai-game-stack
PROJECT="$ROOT/projects/stack-smoke-test"
HOME="$ROOT/runtime-home" XDG_CONFIG_HOME="$ROOT/runtime-home/.config" \
XDG_CACHE_HOME="$ROOT/runtime-home/.cache" \
godot --headless --path "$PROJECT" --editor --import
HOME="$ROOT/runtime-home" XDG_CONFIG_HOME="$ROOT/runtime-home/.config" \
XDG_CACHE_HOME="$ROOT/runtime-home/.cache" \
godot --headless --path "$PROJECT" --quit-after 120
BGATE_HOME="$ROOT/bgate-home" "$ROOT/venv-bgate/bin/bgate" doctor
```

如需回滚验证性修改，可在项目 Git 仓库执行 `git revert 2f1aec8`；不涉及工具仓库或用户原有项目。Codex 重新登录后，直接在 `PROJECT` 目录启动新 Codex 会话即可读取已配置的两个 MCP server。
