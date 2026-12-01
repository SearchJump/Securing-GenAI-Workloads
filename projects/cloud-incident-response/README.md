# Investigating unusual DNS activity from an AI workload

[Standalone repository with the latest implementation and verification material](https://github.com/SearchJump/cloud-incident-response).


**Incident decision record · fictional tabletop.** A support API running on EC2 starts querying an unfamiliar domain. Two workloads generate similar DNS traffic. Only one receives successful answers. The incident lead must decide what to contain and what the evidence supports.

| Synthetic evidence (UTC) | Interpretation | Next decision |
| --- | --- | --- |
| 09:11 · Resolver logs show repeated blocked queries from workload A. | The DNS filter acted on those queries. Their number alone does not establish a successful transfer. | Preserve query metadata, process attribution and the firewall rule in force. |
| 09:13 · Workload B receives successful DNS answers for the same domain. | The resolver served answers. Whether sensitive content left the system is still unknown. | Identify the process and service owner. Compare query structure and timing with expected dependencies. |
| 09:16 · A flow record for B's ENI shows ACCEPT to an external IP on TCP 443. | A network flow was permitted. The flow record cannot identify the payload or prove a relation to the DNS event. | Correlate application and endpoint telemetry with the destination and time. Check the ENI and account attribution. |
| 09:20 · CloudTrail shows the workload role made an unexpected API call. | The event identifies a role session and API action. It does not establish which process held the credentials. | Review session context, resource access and nearby events. Assess whether credentials require separate containment. |

### Contain, preserve and recover

1. Open a UTC timeline. Export the relevant GuardDuty finding, resolver logs, ENI flow records and CloudTrail events. Record retrieval time, storage location and evidence hashes. Preserve storage evidence according to the response plan.
2. With the incident lead and service owner, move healthy capacity into service before isolating affected instances when risk and timing allow. Apply the isolation decision to every attached ENI and document the forensic access path.
3. Check already tracked connections explicitly. A security group change can leave them alive. A stateless network ACL can interrupt matching traffic but affects the whole subnet. Record affected services and a rollback plan before changing a shared subnet control.
4. Investigate the workload identity separately. Compare API activity with intended permissions and address outstanding sessions. Closing a network path alone does not revoke credentials.
5. Restore from a known-good build. Verify service health, DNS behavior and role activity over an agreed observation window. Record what remains unconfirmed, including any possible data loss.

**Reference** · [Amazon GuardDuty guidance for compromised EC2 instances](https://docs.aws.amazon.com/guardduty/latest/ug/compromised-ec2.html)
