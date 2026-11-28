# Delivery, pilot and acceptance

## Scope and sequence

| Sequence | Owner | Deliverable and exit gate |
|---|---|---|
| Discovery, weeks 1–2 | BA + Credit Risk | Reconcile the six most recent mature monthly cohorts. Ask Engineering for bureau error types, retry terms and the original request reference. Agree definitions with Business Head and Collections. |
| Design, weeks 3–4 | BA + Product | Walk through the exception queue, mock alerts and KYC statuses with Operations and Compliance. Freeze acceptance criteria after the decisions below. |
| Release 1 | Engineering + Credit Operations | Add exception ownership, safe retries and reconciliation. Daily funnel and cohort views refresh. Compliance reviews audit coverage across every release. |
| Release 2 | Operations + Product | Add KYC history, queue times, exit and rule reasons, then pilot controls. Vendor estimate and written Compliance view precede KYC release. |
| Release 3 | Engineering + Collections | Introduce verified customer links and reconcile repayment outcomes. Quarantine ambiguous links. |
| Post-release | Sponsor + Credit Risk | At 12 weeks review conversion, eligible first-instalment misses and 30+ DPD. At six months assess the fully observed cohort against the 4.3% ceiling. |

Plan within two developers, one tester and INR 30 lakh inclusive of vendor charges. Finance and Engineering must validate cost and delivery dates. BR-09 audit requirements apply across releases.

## First controlled change

Pilot reference reuse and an owned exception queue on eligible scored applications. Before pilot activation, establish the usual path, obtain bureau approval for reuse, baseline exception age, and review maturity and headroom with Credit Risk. Keep existing decisions and policy rules. Log technical failures, manual reviews and applicant exits separately.

Assign eligible applications to usual handling or the new recovery path before retry. A stable customer key keeps repeat applications in the same arm where a verified link exists. Measure time to decision, unresolved cases older than one day, new enquiries per eligible case, decisions per arm, disbursals per assigned application and portfolio conversion. Monitor risk across all newly funded loans as well as by arm. Agree allocation, duration and minimum evaluable sample with Risk before launch. Record counts and uncertainty before attributing differences to the treatment.

For any future segment-rule pilot, require at least eight weeks of segment data, a control group, a loss estimate, committee approval and sponsor signature. KYC changes also need the written Compliance view. On a breach, alert Credit Risk and the Business Head. The sponsor can pause the pilot and restore the previous rule for new applications. Preserve the prior assignments and audit events.

## Open decisions for sign-off

| Decision | Proposed treatment for the case | Required owner or evidence |
|---|---|---|
| Portfolio risk baseline | April is 4.60%. The 4.0% six-cohort baseline is unverified. Recompute each cohort and document how the six rates are averaged. | Credit Risk and sponsor, with a loan-level cohort extract |
| Threshold equality | Sponsor target permits exactly 4.30%. Proposed warning at 4.00% through 4.30% inclusive, breach strictly above 4.30%. Compare unrounded rates. | Business Head and Credit Risk resolve the FRD wording before deployment |
| Bureau retries | Draft limit of three retries, five minutes apart, then escalation within ten minutes. No fresh enquiry without the agreed bureau rule. | Engineering, bureau and Credit Risk |
| Pending and inactivity | Proposed seven-day rule applies only to eligible inactive cases. Exclude an active review or late vendor response pending agreed reconciliation. | Operations, vendor and Compliance confirm status history and timing |
| Reporting readiness | At weeks 12 and earlier report early signals with eligible denominators. Rates during months four and five, if shown, are provisional. Require six months of observation for the final comparison. | Credit Risk and Collections |
| Data and performance | Confirm retention, privacy wording, queue business calendar, volume headroom, latency, and warning thresholds for early signals. | Engineering, Operations and Compliance |
| Financial exposure | A delinquency rate is a frequency measure. A currency loss estimate needs exposure at default and expected recovery for additional loans. | Finance and Credit Risk before any segment-policy pilot |

## UAT and exit

The case pack contains 26 functional scenarios and eight non-functional checks. US-25 adds the filtered KYC view (FR-02.7). US-26 adds permissioned export (FR-06.5). Their role statements are in the backlog addendum. The original stories remain available as authored. All UAT rows are designed and unexecuted.

Use isolated test data, configured thresholds, an approved working-day calendar, role-based accounts and an immutable audit log. For each test capture build, run date, actual result, screenshot or query, tester, and any defect ID. Block release on unresolved mandatory control failures, duplicate credit enquiries, missing audit evidence or unauthorised access. Re-test fixes and their linked cases. Product, Credit Risk, Compliance and the sponsor sign their applicable controls before release. No project sign-off or rollout has occurred.
