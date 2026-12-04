# Modern Enterprise Integration Architecture — Companion Repository

**Book:** *Modern Enterprise Integration Architecture: A Practical Guide to Designing, Building and Governing Connected Enterprises*  
**Author:** Satya Sekhar Das Mandal

This repository is the practical companion to the book. It contains architecture references, interface contracts, implementation patterns, reusable templates, labs and operational checklists.

## What is here

| Area | Contents |
|---|---|
| `diagrams/` | Architecture blueprints and diagram source |
| `api-examples/` | OpenAPI contracts and sample requests |
| `event-driven/` | AsyncAPI event contract and event examples |
| `implementations/` | Small runnable reference implementations |
| `data-integration/` | CDC, reconciliation and data-pipeline patterns |
| `security/` | Threat-modelling and security checklists |
| `devops/` | CI/CD and infrastructure examples |
| `templates/` | Architecture, governance and operations templates |
| `labs/` | Guided practical exercises |

## Getting started

1. Browse `docs/reference-architecture.md` for the end-to-end reference architecture.
2. Review `api-examples/openapi/orders.yaml` and the sample payloads.
3. Explore the event contract in `event-driven/asyncapi/orders.yaml`.
4. Run the Python webhook example in `implementations/python-webhook/`.
5. Use the templates to document an integration in your own environment.

## Principles

- Prefer contract-first interfaces and explicit ownership.
- Choose synchronous APIs for request/response interactions and asynchronous messaging/events for decoupled workflows.
- Design for retries, idempotency, duplicate delivery, replay and reconciliation.
- Apply authentication, authorisation, least privilege and data minimisation.
- Instrument business outcomes as well as technical health.
- Treat examples as teaching references, not production-ready drop-in systems.

## Compatibility and safety

Examples are intentionally vendor-neutral where practical. Cloud-provider features, product names, quotas and pricing change; verify current vendor documentation before production adoption. Never commit secrets, production data, private keys or customer information.

## Suggested learning path

1. API-led integration
2. Event-driven order processing
3. Reliable webhook consumption
4. CDC and reconciliation
5. Security and production readiness
6. Architecture governance and operational ownership

## Feedback

Use GitHub Issues to report defects, suggest examples or request clarifications. Please include the relevant chapter, file path, expected behaviour and reproducible steps.
