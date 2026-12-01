# Approval and rollback for a SageMaker inference release

[Standalone repository with the latest implementation and verification material](https://github.com/SearchJump/secure-ml-delivery).


**Design record.** An application must invoke one approved model endpoint. The training job, release pipeline, endpoint container and application have different responsibilities. This release checklist identifies the evidence an operator needs before promoting a model.

| Stage | Permission or boundary | Release evidence |
| --- | --- | --- |
| Build and train | Training role reads versioned training and validation inputs and writes to the designated artifact location. | Input identifiers, image digest, configuration, validation results and model artifact identity recorded together. |
| Approve | A reviewer evaluates the model package and its evidence before promotion. Promotion consults the approval state. | An unapproved package stops the release. Approval records identify the reviewer and package version. |
| Deploy | A deployment identity can update the designated endpoint and pass only the intended hosting role. The hosting role reads the required image and artifact. | Confirm the effective artifact, image and endpoint configuration. Store the last known-good configuration ID. |
| Invoke | The application role can call the named endpoint. Validate client input at the API boundary and limit request size. | A valid fixture returns the expected schema. Malformed input is rejected. An unrelated endpoint is inaccessible to the caller. |
| Roll back | The operator restores the last known-good endpoint configuration according to the release policy. | Health metrics and a synthetic request recover. The release record contains timestamps and the restored configuration. |

This artifact defines release criteria. A later implementation can exercise them with a synthetic model and a mocked SageMaker client before an account-backed deployment.

**Service references** · [SageMaker Model Registry](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry.html) · [Deployment guardrails](https://docs.aws.amazon.com/sagemaker/latest/dg/deployment-guardrails.html)
