# Cloud and AI security engineering projects

Technical work by Nicolas Medina. Each entry links to the code, diagram, or operational decision record that a reviewer can inspect.

| Project | Available artifact | What to inspect |
| --- | --- | --- |
| [Role-filtered RAG in Python](../database.py) | Application code using Qdrant | Where document classification enters the vector query and what happens under ordinary user clearance. |
| [Agent tool authorization](agent-tool-authorization/) | Python policy and six automated tests | How a verified caller, an action, resource ownership and scope determine access. |
| [Application-layer protection on AWS](aws-genai-architecture/application-layer.md) | Architecture diagram and acceptance cases | Where ingress filtering ends, retrieval is authorized and tool execution is checked. |
| [Private Bedrock inference on AWS](aws-genai-architecture/network-defense.md) | Network diagram, route decisions and verification criteria | Why customer responses, private model calls and internet-bound dependencies use different paths. |
| [Entra ID to AWS workforce access](federated-cloud-identity/) | Cross-cloud identity design | How onboarding, privilege elevation and active sessions affect access reviews. |
| [Cloud incident response](cloud-incident-response/) | Synthetic DNS incident and containment runbook | What resolver logs, flow records and identity events can establish, and how to verify containment. |
| [SageMaker release security](secure-ml-delivery/) | Model release and rollback criteria | Which identity may train, approve, deploy or invoke a model and what evidence accompanies promotion. |

For a working example of an agent design with an external action broker, see the [NemoClaw security showcase](https://github.com/SearchJump/nemoclaw-biohacking-showcase/blob/main/docs/security.md).
