# Digital lending: application drop-off and early default

**Ujjwal Srivastava · Business Analyst portfolio · Independent case study**

Only 17,500 of 100,000 simulated applications reached disbursal. The sponsor wants 20% conversion and a six-month early-default rate at or below 4.3%. April already sits at 4.60%. This project follows one decision from funnel analysis through requirements, acceptance tests and pilot design: give every completed credit score a decision or an accountable owner before considering a change to lending policy.

**[Read the project PDF](report/digital-lending-case-study.pdf)** · [Run the analysis](analysis/run.py) · [Explore the traceability matrix](delivery/traceability.csv) · [Review the UAT cases](delivery/uat-cases.csv)

## What the evidence says

| Decision question | Finding | Business implication |
|---|---|---|
| Where is the largest loss? | 38,000 stop before KYC, including 16,000 at income and employment. | Instrument field exits and reasons before redesigning the form. |
| Which cases justify the first intervention? | 1,481 completed scoring with no outcome, within 6,600 unresolved after seven days. | Inspect timeout logs, confirm safe reference reuse and assign exceptions to Credit Operations. |
| Can that close the conversion gap? | Under central assumptions, 296 extra loans lift conversion to 17.796%. The 20% goal needs 2,500 extra loans. | A queue fix alone cannot meet the goal. Measure its contribution in a controlled pilot. |
| Can credit policy be relaxed? | The April 90+ DPD rate exceeds the ceiling by 0.30 percentage points. Two segments contain 722 of 1,323 cases at 60+ DPD. | Reconcile mature cohorts and measure repayment outcomes before proposing a policy pilot. |

## Follow the work

1. **Discovery and diagnosis.** The eight [original case documents](sources/) cover scope, stakeholders, the AS-IS journey, measured losses, hypotheses and draft requirements.
2. **Analysis.** [Input definitions](data/README.md), [SQL](analysis/metrics.sql) and [computed results](results/) show counts, denominators, risk and scenario assumptions. A separate UCI public-data exercise examines repayment history.
3. **Solution design.** The [future process](delivery/future-process.md) covers KYC exceptions, bureau retries, decisions and reporting handoffs.
4. **Delivery and validation.** The [backlog addendum](delivery/backlog-addendum.md), [RTM](delivery/traceability.csv), [34 UAT scenarios](delivery/uat-cases.csv) and [pilot and acceptance plan](delivery/pilot-and-acceptance.md) connect design to evidence and release decisions.

## Reproduce the numbers

From the repository root, run the following with Python 3.8+ and SQLite 3.25+ (standard Python installations include SQLite).

```bash
python3 analysis/run.py
```

The script reads the local aggregate CSVs, checks nine reconciliations and writes the funnel, outcome, segment and sensitivity tables to `results/`. For the independent public-data exercise, download the original ZIP from the UCI source in [the data notes](data/README.md), then run:

```bash
python3 -m pip install 'xlrd>=2,<3'
python3 analysis/public_comparison.py /path/to/uci-download.zip
```

## Evidence status

The lending case uses simulated figures and role-play interviews. SQL and Python outputs are reproducible from the published inputs. The UCI result was computed on the original public workbook. Uplift values are scenarios. UAT execution, stakeholder approvals, deployment and measured post-release benefits require a live implementation.
