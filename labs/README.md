# Hands-on practice labs

These are original exercises, not certification questions. Use the independent Aurora scenario and [data dictionary](../docs/data-dictionary.md). Complete labs in an authorized sandbox and keep a record of actual results. The HANA tasks are proposed exercises; the local reference script is the tested baseline.

## 01 — Environment and HDI
**Goal:** understand design-time objects versus deployed runtime objects.
- Create an isolated HANA native application project and namespace. Initialize Git and ensure secrets are ignored.
- Add one table, seed it and deploy in the development HDI container.
- Locate the runtime object in Database Explorer. Record the mapping between artifact and runtime object.
- **Done when:** deployment succeeds, the expected table has 6 product rows, and no credentials are stored in Git.

## 02 — Tables and CSV data provisioning
**Goal:** load synthetic master and transaction data with explicit types.
- Define customer, product, two differently shaped order tables, and shipment event tables.
- Use design-time table definitions, matching CSV files and table data import mappings for lab seed data.
- Verify non-null fields, unique keys, data types and the expected row counts.
- **Done when:** 6 customer rows, 6 product rows, 6 rows from each order feed and 12 event rows load; identifiers remain text where applicable.

## 03 — Projection, dimension and calculated attributes
**Goal:** model reusable business descriptions without changing grain.
- Build a customer dimension with ID, name and market; a product dimension with ID, display name and category.
- Use a calculated display attribute combining the product ID and product name; define data types deliberately.
- Add a market filter to a separate practice projection. Compare filtered and unfiltered counts.
- **Done when:** each dimension returns exactly one row per key; calculated labels are readable and filtering matches the selected market.

## 04 — Joins and cardinality
**Goal:** avoid fan-out and preserve unmatched facts.
- Normalize the regional source fields to a common order-line schema.
- Aggregate shipment events by both order ID and line ID *before* joining to orders.
- Extend the fact with customer and product attributes using left joins where missing matches must remain visible.
- Compare a naive event-level join against the pre-aggregated design. Explain the difference.
- **Done when:** enriched fact returns 12 rows, order value stays 153,000 cents, and two unshipped lines remain in the model. Only declare many-to-one cardinality after proving right-side uniqueness.

## 05 — Cube, star join and measures
**Goal:** build a reusable analytical interface.
- Define an analytical cube on the order-line fact and attach reusable dimensions where appropriate.
- Expose quantity and value as additive measures. Treat the order value at line grain, not as a repeated header value.
- Calculate fulfillment percentage from summed quantities.
- Test totals at aggregate, market, product and line levels.
- **Done when:** overall ordered quantity 113, shipped 84, open 29; totals reconcile at all tested grains.

## 06 — Dynamic ranking and parameters
**Goal:** rank products by order value within each reporting market.
- Aggregate facts at market/product grain before ranking. Use descending value and partition by market.
- Add an integer top-N input parameter with positive bounds. Try N=1, N=2 and N greater than available products.
- Create an isolated synthetic tie and compare RANK, DENSE_RANK and ROW_NUMBER strategies. Document which definition matches the business question.
- **Done when:** top-two baseline is AMER P01/P05, EMEA P01/P05 and APAC P04/P06. Top-N behavior with ties and parameters is documented.

## 07 — Union and source pruning
**Goal:** combine inconsistent source schemas without inventing duplicate output columns.
- Use mappings in the data dictionary to align the two source shapes into six canonical business fields plus order date.
- Record a source identifier and establish that source branches have disjoint business keys before using UNION ALL.
- If supported by the HANA modeling environment, configure union pruning metadata for source keys. Use a compatible source discriminator rather than assuming a market alone identifies a physical source.
- Compare filtered and full totals. Inspect execution evidence to determine whether a branch was skipped; equal results alone do not prove pruning.
- **Done when:** each input contributes 6 lines, union yields 12, and optimized queries preserve the baseline.

## 08 — Analytic authorization and least privilege
**Goal:** restrict consumption by market while avoiding excessive grants.
- Design a role for an EMEA analyst and a separate AMER analyst.
- Configure the intended row-level restriction using HANA analytic authorization on the model.
- Grant necessary object access and the restricted privilege to authorized *test* principals only.
- Test positive and negative cases with separate accounts. Confirm grants do not unintentionally combine to widen access.
- **Done when:** the EMEA principal can see its 3 lines and cannot see other markets; an unrestricted baseline account returns 12 lines. Do not infer access control merely from a successful deployment.

## 09 — Remote source and virtual table
**Goal:** understand data access through federation instead of copying source records.
- Use an approved secondary sandbox database with a synthetic inventory table. Obtain the connection details from your administrator.
- Configure a remote source with the supported adapter and least-privilege credentials; do not store secrets in source control.
- Make a virtual table and compare selected columns and row counts with the authorized remote source.
- Evaluate filters, connectivity errors and the alternative of replicating data.
- **Done when:** test queries return the expected synthetic rows, and access limitations and latency are documented. No modifications to external systems or other users' objects.

## 10 — Performance and explainability
**Goal:** separate correctness from query optimization.
- Choose a repeatable aggregate query and capture a plan and elapsed time in the authorized sandbox.
- Compare projection/filter placement, validated join cardinality and eligible branch pruning.
- Run equivalent query shapes using the same data and warm-up procedure. Avoid claiming improvements from one timing sample.
- **Done when:** results match before and after, with measured plan differences or an explicit note that no improvement was observed.

## 11 — Data-quality and stewardship
**Goal:** anticipate data issues instead of discovering them in downstream reports.
- Test key uniqueness, missing references, invalid amounts, over-shipped quantities, and reconciliation by market.
- Inject an over-shipment into a temporary local transaction and prove that the quality query catches it; roll back.
- Separate source defects from model-introduced defects. For each issue document business impact, evidence, owner and proposed resolution.
- **Done when:** baseline has no quality exceptions, injected overshipment is detected, and the original data is restored.

## 12 — AI-assisted engineering
**Goal:** use AI for acceleration while retaining ownership of the implementation.
- Ask an authorized AI assistant to create a new inventory master-data example using fictional products, warehouses and stock quantities, in its own directory.
- Request table definitions, CSV seed files, import mappings and a verification script.
- Review every generated file, confirm schema names, keys, counts and types, and correct any unsupported dependencies.
- **Done when:** expected files and row counts are independently validated. Never reveal secrets, customer records, confidential work or assessment data to the tool.

## Capstone
Complete the [fulfillment analytics project](../docs/capstone.md), then record results, limitations and a non-confidential architecture summary.
