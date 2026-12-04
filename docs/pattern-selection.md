# Integration Pattern Selection Guide

| Need | Usually consider | Design checks |
|---|---|---|
| Immediate query or command response | Synchronous API | Timeout, authZ, rate limit, idempotency for commands |
| Decoupled notification or state change | Event publish/subscribe | Event ownership, schema evolution, replay, deduplication |
| Work distribution to competing consumers | Queue | Visibility/lease timeout, DLQ, retry bounds |
| Long-running multi-system business process | Workflow orchestration or Saga | State persistence, compensation, human exception path |
| Large historical movement | Batch / bulk API / file transfer | Restartability, checksums, reconciliation |
| Ongoing source change propagation | CDC or domain events | Initial-load handoff, deletes, ordering, lag |
| External partner exchange | API, EDI, webhook or MFT | Partner identity, acknowledgements, replay, audit |

No pattern is universally best. Select against business latency, consistency, volume, ownership, security, failure handling and operational capability.
