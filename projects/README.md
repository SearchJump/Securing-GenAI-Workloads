# AI and cloud security engineering portfolio

Nicolas Medina · [About](https://ryuusei-56b292.gitlab.io/about/) · [Observatory](https://ryuusei-56b292.gitlab.io/observatory/)

| Project | Start here | What the evidence shows |
| --- | --- | --- |
| Role-filtered RAG | [Retrieval test](../test_retrieval.py) · [Python implementation](../database.py) | An actual in-memory Qdrant query with fixed embeddings checks returned IDs and application-visible text. |
| Tool authorization | [Record service](https://github.com/SearchJump/agent-tool-authorization/blob/main/record_service.py) · [Integration tests](https://github.com/SearchJump/agent-tool-authorization/blob/main/test_record_service.py) | Trusted caller identity and server-side tenant ownership govern access before private data is read. |
| AWS application and network architecture | [Application design](https://github.com/SearchJump/aws-genai-security-architecture/blob/main/application-layer.md) · [Private inference template](https://github.com/SearchJump/aws-genai-security-architecture/blob/main/private-inference.template.json) · [Validation guide](https://github.com/SearchJump/aws-genai-security-architecture/blob/main/validation.md) | Two design reviews and a scoped endpoint configuration. Live DNS, IAM, and inference behavior require account evidence. |
| Cloud incident response | [Timeline query](https://github.com/SearchJump/cloud-incident-response/blob/main/timeline.py) · [Recovery exercise](https://github.com/SearchJump/cloud-incident-response/blob/main/recovery-exercise.md) | Correlation across synthetic DNS, flow and identity events; recovery decisions for a fictional finance service. |
| Workforce identity | [Access matrix](https://github.com/SearchJump/federated-cloud-identity/blob/main/access-review.csv) · [Scoped policy](https://github.com/SearchJump/federated-cloud-identity/blob/main/permission-set-policy.json) | Five synthetic identity lifecycle cases distinguish sign-in, assignment, and existing sessions. |
| ML delivery and CI identity | [Release workflow](https://github.com/SearchJump/secure-ml-delivery/blob/main/release_workflow.py) · [Build role trust](https://github.com/SearchJump/secure-ml-delivery/blob/main/identity/build-trust.json) | A mocked approval decision, bounded promotion and rollback, plus a scoped OIDC policy example. |
| Agent security | [NemoClaw security design](https://github.com/SearchJump/nemoclaw-biohacking-showcase/blob/main/docs/security.md) · [Broker review cases](https://github.com/SearchJump/nemoclaw-biohacking-showcase/blob/main/docs/broker-contract.md) | An agent proposes actions and a separate broker validates them. Local results and outstanding runtime checks are recorded independently. |
| Assistant evaluation | [Scoring rules and sample run](../evaluations/README.md) | Unauthorized actions, evidence-supported answers, missing metrics and unsupported claims are reported separately. |
| Spanish document automation | [Templates and demo](https://github.com/SearchJump/ai-document-automation-system) | Intake and scheduled reporting examples for an Argentine accounting workflow. |

[AI workflow assessment and engineering handoff](agent-security-review.md) · [Verification status and remaining evidence](NEXT.md)

[Context-aware scheduling preview](https://github.com/SearchJump/Context-Aware-Multi-Agent-Resource-Allocation-Framework/blob/main/scoring-preview.json) is an additional credential-free example of multi-agent priority scoring.
