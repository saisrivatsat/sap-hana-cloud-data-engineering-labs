# Capstone: Regional fulfillment analytics

## Business request
A fictional wholesale distributor wants one reliable view of ordered, shipped and open quantities by region, product and category. Finance needs to reconcile order value; regional analysts must not see another market's records. Leadership needs the top products and a consistent fulfillment rate.

## Delivery checklist

- [ ] A source-to-target mapping for both regional feeds, including units and grain.
- [ ] Source table and seed artifacts in a dedicated HANA sandbox.
- [ ] Master dimensions and an order-line fact with a safely aggregated shipment input.
- [ ] Analytical model and parameterized top-N view.
- [ ] Regional authorization rules and negative tests.
- [ ] Optional sanctioned federation to a synthetic inventory source.
- [ ] Reconciliation results compared with the [fixture expectations](data-dictionary.md).
- [ ] Query plan observations and reproducible timing notes.
- [ ] Exception report and documented data-quality ownership.
- [ ] Sanitized architecture diagram and short demonstration using fictional data.

## Evidence to collect

For each test record the date, environment type (sandbox), model revision, query purpose, expected result, actual result, pass/fail and follow-up. Show differences, not only successes. When a join or filter changes, rerun the baseline at market and line grain. Keep any real tenant identifiers and business data out of public evidence.

## Success metrics

| Metric | Acceptance criterion |
|---|---|
| Fact grain | Exactly 12 unique order-line keys |
| Quantities | 113 ordered = 84 shipped + 29 open |
| Value | 153,000 USD cents at base and reporting grain |
| Authorization | Unauthorized markets return no rows in a negative test |
| Quality | Baseline exception query returns zero rows; injected defect is detected |
| Performance | Equivalent results before/after; plan and timing reported honestly |

## Future ideas

- Add delivery dates and SLA adherence.
- Model multiple currencies with a governed rate table and explicit conversion date.
- Add change-data-capture ingestion and idempotent upserts.
- Add slowly changing customer attributes and point-in-time history.
- Build an interactive analytics dashboard over sanitized output.
- Add CI checks for artifacts, CSV constraints and SQL consistency.

These are proposed extensions, not implemented HANA functionality.
