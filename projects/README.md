# Cloud and AI security engineering projects

Technical work by Nicolas Medina. Start with a code path, design decision or incident record. Each repository identifies the evidence that is available to review.

| Project | Public artifact | What to inspect |
| --- | --- | --- |
| [Role-filtered RAG in Python](../database.py) | Qdrant retrieval and Python application | Where document classification enters the actual query. |
| [Agent tool authorization](https://github.com/SearchJump/agent-tool-authorization) | Python policy and six tests | How tenant ownership, caller scope and the tool action determine access. |
| [AWS GenAI application security](https://github.com/SearchJump/aws-genai-security-architecture/blob/main/application-layer.md) | Architecture diagram and acceptance cases | Which component handles web filtering, retrieval access and tool authorization. |
| [Private Bedrock inference](https://github.com/SearchJump/aws-genai-security-architecture/blob/main/network-defense.md) | Network diagram and traffic-path review | How the app separates user responses, Bedrock calls and general internet egress. |
| [Entra ID to AWS workforce access](https://github.com/SearchJump/federated-cloud-identity) | Identity design and five synthetic access-review cases | How account assignment, elevation and session lifetime affect an access review. |
| [Cloud incident response](https://github.com/SearchJump/cloud-incident-response) | Containment runbook and four synthetic event records | Which events justify containment and which questions still require evidence. |
| [Secure ML delivery](https://github.com/SearchJump/secure-ml-delivery) | Model release decision, Python gate and four tests | How an approved model version is bound to an artifact, image and endpoint. |
| [NemoClaw security showcase](https://github.com/SearchJump/nemoclaw-biohacking-showcase/blob/main/docs/security.md) | Agent broker and sandbox design with validation notes | Which decisions execute outside the model and which controls require runtime validation. |

[Next engineering milestones](NEXT.md)
