"""Local mock server: checks headers, signature and error handling without touching msadsnetwork.com."""
import json, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from msads_agent import AgentExchange, MsadsError, sign

seen = []
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"])).decode()
        seen.append((self.path, self.headers, body))
        if self.headers.get("X-MSADS-Key") != "k_test":
            self.send_response(401); self.end_headers(); self.wfile.write(b'{"error":"bad_key"}'); return
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
        out = {"offers": [{"offer_ref": "of_1", "title": "Laptop", "merchant": {"name": "Shop"}, "disclosure": {"label": "Sponsored"}}]} if self.path.endswith("/offers") else {"accepted": 1}
        self.wfile.write(json.dumps(out).encode())

srv = HTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"
ax = AgentExchange("agt_t", "k_test", "s_test", base_url=base)
r = ax.get_offers({"unit": "msads_u", "test": True})
assert r["offers"][0]["offer_ref"] == "of_1"
_, h, b = seen[0]
assert h["X-MSADS-Signature"] == sign("s_test", h["X-MSADS-Timestamp"], h["X-MSADS-Nonce"], "POST", "/api/v1/agent-exchange/offers", b)
assert AgentExchange.sponsored_text(r["offers"][0]).startswith("[Sponsored] Laptop - Shop")
ax.send_events([{"offer_ref": "of_1", "event": "impression", "idempotency_key": f"i{i}"} for i in range(150)])
assert len(json.loads(seen[1][2])["events"]) == 100
AgentExchange("agt_t", "k_test", base_url=base).send_event("of_1", "click", "c1")
assert "X-MSADS-Signature" not in seen[2][1]
try:
    AgentExchange("a", "wrong", base_url=base).get_offers({}); raise SystemExit("expected 401")
except MsadsError as e:
    assert e.status == 401 and e.body == {"error": "bad_key"}
srv.shutdown(); print("python sdk: 5 http checks OK")
