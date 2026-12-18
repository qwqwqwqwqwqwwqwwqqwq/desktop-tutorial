import json
import os
import subprocess
import sys

root = "/workspace/ai-game-stack"
env = os.environ.copy()
env["BGATE_HOME"] = f"{root}/bgate-home"
env["BGATE_ROOT"] = f"{root}/projects/stack-smoke-test"
env["HOME"] = f"{root}/runtime-home"
env["XDG_CONFIG_HOME"] = f"{root}/runtime-home/.config"
env["XDG_CACHE_HOME"] = f"{root}/runtime-home/.cache"
cmd = [f"{root}/venv-bgate/bin/python", "-m", "bgate_mcp.server"]
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE, text=True, env=env, bufsize=1)

def send(message):
    proc.stdin.write(json.dumps(message) + "\n")
    proc.stdin.flush()

def receive():
    line = proc.stdout.readline()
    if not line:
        raise RuntimeError(f"server closed stdout; stderr={proc.stderr.read()}")
    return json.loads(line)

send({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2024-11-05", "capabilities": {},
    "clientInfo": {"name": "deployment-test", "version": "1.0"}}})
init = receive()
send({"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}})
send({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
tools = receive()
send({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {
    "name": "bgate_doctor", "arguments": {"refresh": True,
    "project_dir": f"{root}/projects/stack-smoke-test"}}})
doctor = receive()
send({"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {
    "name": "project_status", "arguments": {
    "project_dir": f"{root}/projects/stack-smoke-test"}}})
status = receive()
send({"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {
    "name": "godot_check_project", "arguments": {
    "godot_project": f"{root}/projects/stack-smoke-test", "timeout": 60}}})
godot_check = receive()
send({"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {
    "name": "godot_run", "arguments": {
    "godot_project": f"{root}/projects/stack-smoke-test", "timeout": 60,
    "force": True, "script": "extends SceneTree\nfunc _init():\n  var asset = load('res://assets/processed_part.glb')\n  print('BGATE_GODOT_ASSET_LOADED=', asset != null)\n  quit()"}}})
godot_run = receive()

names = [item["name"] for item in tools["result"]["tools"]]
print(json.dumps({"initialize": init["result"]["serverInfo"],
                  "tools_count": len(names),
                  "required_tools": {name: name in names for name in
                      ["bgate_doctor", "project_status", "godot_check_project", "godot_run"]},
                  "doctor": doctor,
                  "project_status": status,
                  "godot_check_project": godot_check,
                  "godot_run": godot_run}, indent=2, ensure_ascii=False))
proc.terminate()
proc.wait(timeout=5)
