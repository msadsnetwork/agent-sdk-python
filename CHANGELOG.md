# Changelog

## 0.1.1 (2026-12-01)

- README: install, quick start, signing, rules (Sponsored label, intent-only, keys server-side), errors — was a 5-line stub.
- `examples/quickstart.{js,py,php}` (test mode).
- Node: TypeScript types (`index.d.ts`, `"types"` in package.json); `examples/` added to `files`.
- PHP: `sendEvents()` batch (Node and Python already had it).
- Tests: local mock-HTTP tests for Node and Python (headers, signature, 100-event cap, unsigned mode, 401 -> MsadsError).

## 0.1.0 (2026-11-17)
- First release: getOffers, sendEvent(s), proofHash, sponsoredText, HMAC v1 signing.
