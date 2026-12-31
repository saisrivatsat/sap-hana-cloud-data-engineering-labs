# SAP HANA Cloud Data Engineering Labs

An independent, hands-on learning portfolio covering SAP HANA Cloud modeling, data provisioning, security, performance, and data stewardship. The exercises use a fictional wholesale distributor, Aurora Distribution, and entirely synthetic data.

The goal is not to memorize exam answers but to learn how to design a model, implement it, deploy it in a sandbox, and prove that the results are correct.

> **Status:** learning portfolio v0.1. The portable SQL and synthetic-data checks are executable locally. The HANA Cloud / Business Application Studio labs are practice specifications to implement and validate in an authorized sandbox; this repository does not claim they have been deployed. It contains no actual certification assessment prompts, solutions, SAP training files, company data, credentials, or screenshots.

## Start here

```bash
git clone https://github.com/saisrivatsat/sap-hana-cloud-data-engineering-labs.git
cd sap-hana-cloud-data-engineering-labs
python3 scripts/validate.py
```

Python 3 is sufficient for the local reference checks (only the standard library, including SQLite). No SAP tenant or cloud credentials are needed for this path. For the HANA implementation path, use a personally authorized SAP HANA Cloud environment and follow [environment preparation](docs/environment.md).

## Expected reference validation

Running `python3 scripts/validate.py` against the bundled synthetic data should finish with a PASS message. The baseline assertions in the script expect:

| Market | Order lines | Ordered qty | Shipped qty | Open qty | Order value (cents) |
|---|---:|---:|---:|---:|---:|
| AMER | 6 | 60 | 49 | 11 | 76,000 |
| APAC | 3 | 30 | 12 | 18 | 34,500 |
| EMEA | 3 | 23 | 23 | 0 | 42,500 |
| Total | 12 | 113 | 84 | 29 | 153,000 |

The model should preserve one row per order line even though individual lines can have multiple shipment events. Two order lines have no shipped quantity. The script also tests that an intentionally inserted overshipment is detected and then rolls that change back. A mismatch is a reason to investigate the transformation or fixture, not to weaken the assertions.

These are expected results derived from the reference script, not a claim of execution in SAP HANA Cloud. The portable checks validate the synthetic business logic using SQLite; a HANA implementation still needs independent sandbox validation.

## Business scenario and architecture

Aurora wants to track order value and delivery fulfillment across sales regions. Separate source formats must be standardized; product and customer descriptions should enrich the transactional facts without changing their grain; delivery events must be summarized before joining; regional analysts should only see their authorized data.

```mermaid
flowchart LR
  A[Americas orders] --> U[Normalize and union]
  B[International orders] --> U
  U --> F[Order-line fact]
  C[Customer master] --> S[Analytical model]
  P[Product master] --> S
  F --> S
  E[Shipment events] --> G[Aggregate to order line]
  G --> S
  S --> R[Regional reporting and ranking]
  S --> Q[Reconciliation and quality checks]
  S --> Z[Authorized consumption]
```

## Learning roadmap

| Lab | Topic | Practical deliverable |
|---|---|---|
| 01 | Environment and HDI | Isolated BAS project, container and deployment checklist |
| 02 | Tables and sample data | Typed tables, CSV import mappings, integrity checks |
| 03 | Projection and dimensions | Customer/product dimensions, labels and calculated attributes |
| 04 | Joins and cardinality | Header-free line fact, safe shipment enrichment |
| 05 | Analytical cube | Measures, star joins and reconciliation |
| 06 | Dynamic analysis | Top-N ranking, partitioning, ties and parameters |
| 07 | Union and pruning | Normalize different schemas and test regional pruning |
| 08 | Security | Regional row restrictions, least privilege, negative tests |
| 09 | Federation | Authorized remote source, virtual table and reconciliation |
| 10 | Performance | Explain-plan observations and join/pruning experiments |
| 11 | Data stewardship | Key checks, missing references, quantity exceptions, regression tests |
| 12 | AI-assisted development | Generate synthetic master data; review and test artifacts |
| Capstone | End-to-end model | Fulfillment analytics model and evidence-based validation report |

Read the [practice labs](labs/README.md), [data dictionary](docs/data-dictionary.md), [troubleshooting guide](docs/troubleshooting.md), and [interview review](docs/interview-prep.md).

## What is in the repository?

- `data/`: small deterministic CSV files, including differently shaped regional order feeds.
- `sql/`: database-independent reference queries for core logic, with HANA implementation notes in the labs.
- `scripts/validate.py`: repeatable local integrity and reconciliation checks, with assertions and a nonzero exit on failure.
- `docs/`: environment, architecture decisions, data definitions, troubleshooting, and interview preparation.
- `labs/`: practice tasks, expected outputs, and done criteria.
- `docs/capstone.md`: proposed end-to-end portfolio project and evidence checklist.

## How to use this learning portfolio

1. Read the business question and grain before building anything.
2. Complete a lab in a sandbox using your own model names.
3. Run independent SQL validation; compare counts and totals at the correct grain.
4. Document changed assumptions, observed results, and unresolved risks.
5. Commit only synthetic data, reusable code, and sanitized notes. Never commit service keys, passwords, customer information, employer artifacts or assessment content.

## Further learning

- [SAP Learning — Developing Data Models with SAP HANA Cloud](https://learning.sap.com/courses/developing-data-models-with-sap-hana-cloud)
- [SAP Help — Managing SAP HDI Containers and Artifacts](https://help.sap.com/docs/hana-cloud-database/sap-hana-cloud-sap-hana-database-developer-guide-for-cloud-foundry-multitarget-applications-sap-business-app-studio/managing-sap-hdi-containers-and-artifacts)
- [SAP Help Portal](https://help.sap.com/) — current guides for calculation views, SQL, authorization and remote sources.

Independent learning material; not affiliated with or endorsed by SAP.
