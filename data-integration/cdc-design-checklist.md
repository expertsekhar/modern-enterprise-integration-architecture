# CDC and Incremental Data Integration Checklist

- [ ] Confirm whether source exposes log-based CDC, change tables, timestamps, sequence numbers or snapshots.
- [ ] Document source retention, log position/checkpoint semantics and extraction limits.
- [ ] Define initial-load and CDC hand-off so no changes are missed or double-applied without deduplication.
- [ ] Capture inserts, updates and deletes; specify soft-delete and tombstone semantics.
- [ ] Preserve source keys, event/change sequence and source commit timestamp where available.
- [ ] Make sink writes idempotent and define late/out-of-order event handling.
- [ ] Monitor lag, throughput, rejected records and source impact.
- [ ] Reconcile counts, control totals and business aggregates.
- [ ] Define replay, checkpoint recovery and schema evolution procedures.
- [ ] Protect sensitive fields and enforce retention/access controls.
