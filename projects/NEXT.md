# Next engineering milestones

The current release includes the RAG prototype, two AWS design reviews, two tested Python policies, an identity review matrix and a synthetic incident record. The following milestones describe future work and its acceptance criteria.

| Priority | Change | Evidence required to call it complete |
| --- | --- | --- |
| 1 · RAG | Add a disposable in-memory Qdrant fixture to exercise the existing classification filter. | Assert allowed and excluded document IDs for each clearance using deliberately similar texts. The test must run without model-provider credentials. |
| 2 · Agent authorization | Connect verified caller context, a server-side resource lookup and the decision function through a small service adapter. | Test a permitted read and a denied cross-tenant operation. Record that the denied operation makes zero downstream calls. |
| 3 · Cloud response | Add a query for the published synthetic incident events. | Reproduce the three workload-B events in UTC order, retain the excluded workload-A evidence and list which hypotheses remain unresolved. |
| 4 · Cloud identity and networking | Add an access-review evidence template and a minimal private-inference configuration. | Distinguish role assignment from active-session expiry, and network reachability from permission to invoke a model. Account-backed results should identify exactly which checks were performed. |
| 5 · ML delivery | Read approval and artifact identifiers from a trusted provider adapter. | Use a mocked SageMaker client to verify rejection before deployment and a controlled rollback to the recorded endpoint configuration. |
