# Interview and concept review

Use these questions for active recall. Answer aloud before reading the guidance.

| Question | What a strong answer covers |
|---|---|
| What is HDI? | Declarative deployment of database artifacts into isolated containers; distinguish source definition from runtime objects. |
| Why choose a calculation view? | Reusable business semantics, modeling, consumption, joins and aggregation; verify the appropriate modeling approach for the use case. |
| What is the fact grain? | What a single row represents; keys, additive measures and the consequences of merging different grains. |
| What is join cardinality? | Expected relationship between inputs; prove uniqueness and validate before assigning metadata. |
| How can joins inflate measures? | Fan-out from many-side records; pre-aggregate or isolate measures at their correct grain. |
| Why a left join? | Preserve facts where a dimension or optional event is absent; expose rather than silently discard exceptions. |
| Dimension versus measure? | Grouping/filtering context versus quantities to aggregate; not every numeric column is additive. |
| Why is averaging row percentages risky? | An unweighted average differs from sum(numerators)/sum(denominators). |
| What is a star schema? | Fact data connected to descriptive dimensions; consistent dimensional keys and business measures. |
| UNION versus UNION ALL? | Duplicate elimination vs retaining rows; make overlap policy and grain explicit. |
| What does pruning achieve? | Avoid eligible work when query filters rule out source branches; verify via execution evidence. |
| RANK vs DENSE_RANK vs ROW_NUMBER? | Gaps after ties, contiguous ranks, or unique sequential positions; define determinism and intended top-N behavior. |
| Input parameter vs ordinary filter? | Parameter supplies model logic a value (e.g., limit); filters restrict rows according to modeled semantics. |
| How do analytic privileges differ from object access? | Row-level business restrictions versus permission to query the object; test both. |
| What is least privilege? | Grant only the minimum object and row access required for a test or business role. |
| What is a virtual table? | A local representation of a remote object for federated access; consider network, pushdown and source permissions. |
| Federation versus replication? | Query-time remote access versus a local copy; latency, freshness, reliability and cost tradeoffs. |
| How do you validate a release? | Key checks, reconciliation, negative tests, baseline comparison, exact examples and documented evidence. |
| How do you use AI responsibly? | Limit inputs to authorized data, review generated artifacts, run tests and own decisions. |
| How would you communicate a discrepancy? | Evidence, business impact, reproducibility, known/unknown cause, owner and next step. |
