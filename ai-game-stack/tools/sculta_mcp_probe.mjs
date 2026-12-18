import { spawn } from "node:child_process";

const root = "/workspace/ai-game-stack";
const node = "/opt/codex/runtimes/codex-primary-runtime/dependencies/node/bin/node";
const child = spawn(node, [`${root}/tools/sculta/bin/sculta-mcp.mjs`], {
  stdio: ["pipe", "pipe", "pipe"],
});
let buffer = "";
const pending = [];
child.stdout.setEncoding("utf8");
child.stdout.on("data", (chunk) => {
  buffer += chunk;
  while (buffer.includes("\n")) {
    const at = buffer.indexOf("\n");
    const line = buffer.slice(0, at);
    buffer = buffer.slice(at + 1);
    if (line.trim()) pending.shift()?.(JSON.parse(line));
  }
});
function send(message) {
  child.stdin.write(JSON.stringify(message) + "\n");
}
function receive() {
  return new Promise((resolve, reject) => {
    pending.push(resolve);
    setTimeout(() => reject(new Error("MCP response timeout")), 10000);
  });
}
send({jsonrpc: "2.0", id: 1, method: "initialize", params: {
  protocolVersion: "2024-11-05", capabilities: {},
  clientInfo: {name: "deployment-test", version: "1.0"}
}});
const init = await receive();
send({jsonrpc: "2.0", method: "notifications/initialized", params: {}});
send({jsonrpc: "2.0", id: 2, method: "tools/list", params: {}});
const listed = await receive();
send({jsonrpc: "2.0", id: 3, method: "tools/call", params: {
  name: "eval", arguments: {
    code: "part = box(1, 1, 0.2) | cut(cyl(0.2, 1))",
    strict: true
  }
}});
const called = await receive();
console.log(JSON.stringify({
  initialize: init.result.serverInfo,
  tools: listed.result.tools.map((tool) => tool.name),
  eval_call: called,
}, null, 2));
child.kill();
