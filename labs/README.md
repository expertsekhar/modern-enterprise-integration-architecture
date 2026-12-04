# Practical Labs

## Lab 1 — Contract-first order API
1. Inspect `api-examples/openapi/orders.yaml`.
2. Validate the required fields and response codes.
3. Add a customer lookup endpoint without exposing internal database structures.
4. Document authentication and object-level authorization.

## Lab 2 — Publish and consume an order event
1. Inspect the AsyncAPI contract.
2. Add a `schemaVersion` evolution exercise.
3. Simulate duplicate delivery.
4. Explain why consumers must be idempotent.

## Lab 3 — Secure webhook handling
1. Run the Python example.
2. Generate an HMAC-SHA256 signature over the exact request bytes.
3. Send a duplicate event ID.
4. Replace the in-memory set with durable storage and a unique constraint.

## Lab 4 — CDC design
1. Use the CDC checklist for a source with no reliable last-modified timestamp.
2. Compare log-based CDC, change tables and periodic snapshots.
3. Define initial-load hand-off and reconciliation.
