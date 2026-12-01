# msads-agent (Python)

Server SDK (Python 3.8+, standard library only) for the MS Ads Network **Agent Exchange**: get sponsored offers for an AI agent's
intent, render them with the mandatory Sponsored label, and report impression / click / task events.

```bash
pip install msads-agent
```

```python
import os
from msads_agent import AgentExchange
ax = AgentExchange(agent_id="agt_...", key=os.environ["MSADS_KEY"], secret=os.environ.get("MSADS_SIGNING_SECRET"))

res = ax.get_offers({
    "unit": "msads_YOUR_PLACEMENT", "test": True, "max_offers": 3,
    "intent": {"task_type": "purchase", "category": "electronics.laptops", "budget": {"max": 900, "currency": "USD"}},
    "consent": {"user_consented_to_offers": True},
})
for o in res.get("offers", []):
    print(AgentExchange.sponsored_text(o))

ax.send_event(offer_ref, "impression", "imp-" + offer_ref)
ax.send_event(offer_ref, "task_completed", "done-123", AgentExchange.proof_hash("ORDER-123"))
```
Full example: `examples/quickstart.py`.

## Signing (optional, recommended)
When a signing secret is set, every request carries `X-MSADS-Agent`, `X-MSADS-Timestamp`, `X-MSADS-Nonce` and
`X-MSADS-Signature: v1=hex(HMAC-SHA256(secret, ts\nnonce\nMETHOD\n/path\nsha256_hex(body)))`.
Test vectors: `test_vectors.json` (identical across the Node, Python and PHP SDKs).

## Rules
- Keep the key and signing secret on your server. Never ship them in a mobile app, browser or bot client.
- Send an **intent summary only** to `get_offers` — no raw chat text, no personal data.
- Always show the `disclosure.label` ("Sponsored") with an offer. `sponsored_text()` does this for WhatsApp / Telegram / SMS.
- Use `test: true` until your placement is approved; test traffic is never billed.

## Errors
Non-2xx answers raise `MsadsError` with `status` and the parsed `body` (`401` bad key/signature, `422` validation, `429` rate limit).

Docs: https://docs.msadsnetwork.com/agent-sdk/ · Support: partner@msadsnetwork.com · License: MIT
