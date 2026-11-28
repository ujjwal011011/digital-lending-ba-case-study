# Proposed lending journey

**Decision owner:** Business Head. **Scope:** the fictional lender's application, KYC, underwriting and repayment reporting. The proposed changes retain the existing lending rules and mandatory identity checks. All approvals in this document are pending.

```mermaid
flowchart TD
 A["Application submitted"] --> B["Run existing KYC checks"]
 B --> C{"KYC result"}
 C -->|Passed| D["Collect underwriting inputs"]
 C -->|Review required| M["Record pickup and reviewer decision"]
 M -->|Cleared| D
 M -->|Failed| F["Record final outcome"]
 C -->|Third quality failure| W["Record 24-hour restart time"]
 D --> S["Score application"]
 S --> O{"Decision available?"}
 O -->|Yes| T{"Approved?"}
 T -->|Yes| P["Offer, e-sign and bank check"]
 P --> L["Disburse and assign cohort"]
 T -->|No| R["Record all failed rules"]
 O -->|No| E{"Reusable timeout reference?"}
 E -->|Yes| Y["Bounded retry with same reference"]
 E -->|No| Q["Assign exception owner"]
 Y -->|Decision| T
 Y -->|Retries exhausted| Q
 Q -->|Reviewed decision| T
```

| Handoff | Event or record | Acceptance condition |
|---|---|---|
| Product to Engineering | Screen entered, exited, last field code, app version | Typed income and raw identifiers stay out of analytics. Unknown exits retain an explicit category. |
| KYC vendor to Operations | Append-only event, application ID, attempt number, status, reason, vendor reference and event time | Orphans enter reconciliation. Duplicate callbacks are idempotent. Latest status per entrant reconciles to KYC starts. |
| Operations to Compliance | Created, picked-up and decision times, reviewer outcome | Queue and handling durations are measured separately. Suspected tampering goes to review. |
| Scoring engine to Credit Operations | Application, original bureau reference, attempts, exception owner and age | Retries require approved reuse. An unresolved case older than one day has an owner. Closure carries a decision or recorded reason. |
| Funding to Credit Risk | Loan ID, disbursal month, due schedule and dated delinquency events | Each funded loan links to an approval. Compute cohort maturity before showing a final rate. |
| Collections to Credit Risk | Handover ID, linked loan and application, segment, contact status and payment outcome | Track unmatched handovers and reconcile monthly totals to Finance. |

Where the source FRD uses both a restricted KYC status list and the word “stopped”, model the quality lockout as a separate flag with a restart timestamp. Compliance and the vendor must confirm this mapping before build.
