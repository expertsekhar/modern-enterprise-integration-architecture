import hashlib
import hmac
import os
from typing import Optional

from fastapi import FastAPI, Header, HTTPException, Request

app = FastAPI(title="Enterprise Webhook Consumer Example")
SECRET = os.environ.get("WEBHOOK_SECRET", "")
_seen_event_ids = set()  # In-memory demo only; replace with durable unique constraint.

@app.post("/webhooks/orders")
async def receive_order_event(
    request: Request,
    x_signature: Optional[str] = Header(default=None),
):
    if not SECRET:
        raise HTTPException(status_code=503, detail="Webhook secret is not configured")

    body = await request.body()
    if len(body) > 256_000:
        raise HTTPException(status_code=413, detail="Payload too large")

    expected = hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()
    supplied = (x_signature or "").removeprefix("sha256=")
    if not hmac.compare_digest(expected, supplied):
        raise HTTPException(status_code=401, detail="Invalid signature")

    try:
        payload = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    event_id = payload.get("eventId")
    if not event_id:
        raise HTTPException(status_code=400, detail="eventId is required")

    if event_id in _seen_event_ids:
        return {"status": "duplicate_ignored", "eventId": event_id}

    # In production, persist event ID and business effect transactionally.
    _seen_event_ids.add(event_id)
    return {"status": "accepted", "eventId": event_id}
