# Inputs and units

The main analysis reads four small CSVs. The first three transcribe the simulated April 2026 counts in the original diagnostic. Case files represent a fictional lender. No underlying loan or application records were provided.

| Input | Grain and fields | Source |
|---|---|---|
| stages.csv | One ordered stage. Entrants count distinct applications reaching that stage in the case. | AS-IS map, pp. 1–3, and diagnostic, p. 2 |
| outcomes.csv | One outcome per named population. Cases are counts. KYC non-progression, underwriting, no decision and policy rejection have different denominators. | Diagnostic, pp. 3–5 |
| segments.csv | One mutually exclusive segment, funded loans and distinct loans reaching 60+ DPD within six months | Diagnostic, p. 6 |
| scenarios.csv | One assumption set. Fractions in [0,1]. Approval is conditional on resolution and funding is conditional on approval. Added-loan DPD90 is a sensitivity input. | Illustrative assumptions introduced in this portfolio |
| results/public_comparison.csv | One September repayment-code group. Clients and next-month defaults are counts. | Computed separately from UCI, see below |

The source reports 100,300 rows for 100,000 unique applications, 4,960 unlinked KYC records and 5,967 missing timestamps among 596,700 events. The aggregate run validates arithmetic. Re-deduplication, timing analysis and a loan-to-approval join require the missing source database. The original zero-exception join result is user-reported.

## Independent public-data example

I-Cheng Yeh, *Default of Credit Card Clients*, UCI Machine Learning Repository, DOI 10.24432/C55S3H, CC BY 4.0. The optional script reads the original workbook inside the ZIP. It groups the 30,000 Taiwan credit-card clients by September 2005 repayment code (PAY_0 at least 2 versus below 2) and measures the supplied next-month default indicator. The distributed result is an aggregate transformation. The source workbook is available from [UCI](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients). [License](https://creativecommons.org/licenses/by/4.0/).

The public dataset has a different product, geography and outcome window. It illustrates repayment-history segmentation. Its 22.12% overall result cannot estimate six-month delinquency for the fictional lender.
