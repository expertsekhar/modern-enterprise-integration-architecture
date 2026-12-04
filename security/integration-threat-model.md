# Integration Threat-Modelling Worksheet

For each interface, record:

1. **Assets:** business data, credentials, tokens, event payloads, operational commands.
2. **Actors:** users, workloads, partners, administrators and third-party providers.
3. **Trust boundaries:** internet edge, partner zone, cloud account, cluster, broker and data platform.
4. **Threats:** spoofing, tampering, repudiation, information disclosure, denial of service, privilege escalation and unsafe business actions.
5. **Controls:** workload identity, OAuth2/OIDC as appropriate, mTLS where needed, object-level authorization, encryption, secret rotation, schema validation, quotas and audit.
6. **Detection:** security events, anomalous volume, denied requests, unusual data access and credential misuse.
7. **Recovery:** revoke credentials, isolate consumers, replay safely, reconcile business state and notify stakeholders.

Transport authentication does not replace business authorization. Validate that the caller may act on the specific business object.
