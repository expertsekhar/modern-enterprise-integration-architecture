# Reliable webhook consumer example

A minimal reference showing signature verification, bounded payload size and idempotent event handling.

## Run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
export WEBHOOK_SECRET='replace-with-a-local-test-secret'
uvicorn app:app --reload
```

Send a request with an HMAC-SHA256 signature in `X-Signature: sha256=<hex>`. This is a teaching sample; add durable storage, key rotation, replay-window checks, structured audit logging and production-grade rate limiting before deployment.
