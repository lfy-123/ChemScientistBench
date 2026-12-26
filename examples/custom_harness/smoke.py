"""Exercise SciAgent with deterministic Chat Completions, never a paid API."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import subprocess
import sys
import threading

PAPER = "paper_8cd7be72ae518048"
ROOT = Path(__file__).resolve().parents[2]
RESULTS = {"case_id": "case_07", "models": [], "states": [], "metrics": [], "claims": [],
           "evidence": [], "unresolved": ["Protocol test only. No scientific conclusion."]}
STEPS = [
    ("list_action_domains", {"request": {}}),
    ("file_ops", {"command": "write", "path": "report/report.md", "content": "# Protocol test only\nNo calculation or scientific conclusion."}),
    ("file_ops", {"command": "write", "path": "report/results.json", "content": json.dumps(RESULTS)}),
]


class Replay(BaseHTTPRequestHandler):
    def do_POST(self):
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        step = self.server.calls
        assert self.path == "/v1/chat/completions" and step <= len(STEPS)
        assert "1,2-dihydronaphthalene" in str(request["messages"])
        assert ("Budget reminder:" in str(request["messages"])) == (step == len(STEPS))
        if step:
            assert any(m["role"] == "tool" and not str(m["content"]).startswith("Error:") for m in request["messages"])
        self.server.calls += 1
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        if step < len(STEPS):
            name, args = STEPS[step]
            assert name in [t["function"]["name"] for t in request["tools"]]
            delta = {"tool_calls": [{"index": 0, "id": f"test{step}", "type": "function",
                                    "function": {"name": name, "arguments": json.dumps(args)}}]}
            reason = "tool_calls"
        else:
            delta, reason = {"content": "Integration test complete."}, "stop"
        for body, finish in [({"role": "assistant", **delta}, None), ({}, reason)]:
            chunk = {"id": f"chatcmpl-{step}", "object": "chat.completion.chunk", "model": request["model"],
                     "created": 1, "choices": [{"index": 0, "delta": body, "finish_reason": finish}]}
            self.wfile.write(("data: " + json.dumps(chunk) + "\n\n").encode())
        self.wfile.write(b"data: [DONE]\n\n")


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 0), Replay) as server:
        server.calls = 0
        threading.Thread(target=server.serve_forever, daemon=True).start()
        env = dict(os.environ, RCB_API_BASE=f"http://127.0.0.1:{server.server_port}/v1",
                   RCB_API_KEY="local-replay", RCB_EXTERNAL_ROOT="", RCB_EXTERNAL_PYTHON=sys.executable)
        result = subprocess.run(["bash", "scripts/run_main40.sh", "--agent", "external", "--no-score",
                                 "--mode", "autonomous_research", "--paper-id", PAPER,
                                 "--model", "gpt-4o-mini", "--max-turns", "4", "--report-reserve", "1",
                                 "--external-command", "examples/custom_harness/sciagent_adapter.py"],
                                cwd=ROOT, env=env, text=True, stdout=subprocess.PIPE)
        if result.returncode:
            print(result.stdout)
        result.check_returncode()
        batch = Path(result.stdout.split("Batch directory: ")[-1].splitlines()[0])
        run = next(batch.glob("autonomous_research-*"))
        meta = json.loads((run / "_meta.json").read_text())
        assert server.calls == 4 and meta["status"] == "completed"
        assert meta["external_protocol_validation"]["valid"] and meta["submission_validation"]["valid"]
        usage = json.loads((run / "results.json").read_text())["tokens"]["agent"]
        assert usage["model_step_count"] == 4 and usage["enforcement"] == "gateway"
        trace = [json.loads(line) for line in (run / "_tool_trace.jsonl").read_text().splitlines()]
        assert any(t["tool"] == "list_action_domains" and t["status"] == "success" for t in trace)
        output = batch.parents[1]
        target = ROOT / "workspaces/harness_checks" / output.name
        target.parent.mkdir(exist_ok=True)
        output.rename(target)
        print(f"PASS: SciAgent, MCP, 4 responses, final reminder and both deliverables. No score.\n{target}")
