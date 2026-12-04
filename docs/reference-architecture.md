# Enterprise Integration Reference Architecture

```mermaid
flowchart LR
  subgraph Channels
    WEB[Web / Mobile]
    PARTNER[Partners]
    USERS[Employees]
    IOT[Industrial / Edge]
  end
  subgraph Access
    GW[API Gateway]
    IAM[Identity Provider]
    WAF[WAF / Edge Security]
  end
  subgraph Integration
    API[API Services]
    FLOW[Workflow / iPaaS]
    BUS[Event Broker]
    MFT[Managed File Transfer]
  end
  subgraph Enterprise
    ERP[ERP]
    CRM[CRM]
    MES[MES / WMS]
    HR[HR / Finance]
  end
  subgraph DataAI
    LAKE[Lakehouse / Warehouse]
    GOV[Catalog / Governance]
    AI[AI / RAG / Agents]
  end
  WEB --> WAF --> GW
  PARTNER --> GW
  USERS --> GW
  IOT --> BUS
  IAM --> GW
  GW --> API
  API --> ERP
  API --> CRM
  FLOW --> MES
  BUS --> FLOW
  MFT --> ERP
  ERP --> BUS
  CRM --> BUS
  BUS --> LAKE
  ERP --> LAKE
  LAKE --> GOV --> AI
```

## Architecture layers

1. **Channels and partners:** user experiences, partner systems, devices and edge applications.
2. **Access and identity:** API gateway, WAF, identity provider, workload identity and policy enforcement.
3. **Integration capabilities:** APIs, orchestration, event broker, messaging and managed file transfer.
4. **Systems of record:** ERP, CRM, MES, HR, finance and domain applications.
5. **Data and intelligence:** ingestion, lakehouse/warehouse, catalogue, lineage, analytics and AI.

## Cross-cutting controls

Security, privacy, observability, resilience, schema/contract governance, CI/CD, FinOps and service ownership apply across all layers.

## Design cautions

- Do not make an event broker a universal substitute for APIs or workflow engines.
- Avoid bypassing system-of-record business rules with direct database writes.
- Separate operational control paths from analytics and AI paths.
- Treat end-to-end exactly-once processing as a business-level design objective requiring idempotency and reconciliation, not as a broker setting.
