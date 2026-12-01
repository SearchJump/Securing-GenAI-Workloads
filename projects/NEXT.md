# Verification status

The [portfolio index](README.md) links the implementation and review material for each repository.

| Area | Available to reproduce now | Separate evidence still needed |
| --- | --- | --- |
| RAG and agent access | In-memory Qdrant regression; caller-to-resource integration tests | Authenticated production identity and retrieval traces with approved disclosure. |
| Network architecture | CloudFormation endpoint example and structural tests | Private DNS resolution, permitted invocation and a separately observed denial in a real account. |
| Cloud response and identity | Offline timeline, expected events, recovery exercise, policy and timestamped synthetic review cases | Authorized tenant observations, session revocation timing, and real operator sign-off. |
| ML delivery and build identity | Mocked registry, promotion and rollback calls; OIDC policy checks | Registry integration, verified artifacts, health monitoring, and operational rollback evidence. |
| Assistant evaluation | Labeled fixtures, deterministic scorer and intentionally mixed example outputs | Measured runs with a named model and prompt version, observed tool events, and independent labeling. |
| NemoClaw | Local validation summary and public broker review examples | Target-host runtime trace, integration credentials and shadow operation. |

Synthetic examples contain no client records. Target-host and cloud evidence should be added only after actual observation and sanitization.
