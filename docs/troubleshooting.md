# Troubleshooting guide

| Symptom | Likely investigation | How to verify |
|---|---|---|
| Project not recognized | Module layout, HDI configuration, deployment tooling | Compare against a freshly generated sandbox project |
| Dependency installation warning | Runtime/version compatibility | Inspect supported Node versions and dependency documentation; avoid force-upgrades |
| Artifact deployment failure | Invalid syntax, missing dependency, namespace mismatch | Read the first root error in the deployment log and isolate the artifact |
| CSV import mismatch | Header, type, namespace, column order, incorrect target | Match columns against the table and verify expected count |
| Columns appear as duplicates after union | New output created instead of mapping into existing output | Compare target schema and mapping of each branch |
| Order totals inflated | Wrong grain, event fan-out, repeated header amounts | Reconcile keys and values before and after each join |
| Missing transactions | Inner join on optional data, unexpected filters | Perform anti-join checks and compare left-join results |
| Rank output looks wrong | Ranking before aggregation or wrong partition, direction, ties | Compare grouped totals and ranking on a small sample |
| Analytic access still too broad | Existing grants or incorrect authorization configuration | Test from a separate restricted principal; inspect effective privileges |
| Pruning gives correct values but performance unchanged | Branch may not be skipped | Inspect plan evidence, not only output values |
| Remote object unavailable | Adapter, authorized network routing, credentials or access | Confirm with administrator and test only the approved source |
| AI output looks plausible but fails | Unsupported syntax or missing files | Compare with current documentation; test and review before accepting |

## Debugging workflow

1. Isolate the affected grain, columns and source.
2. Reproduce using a small deterministic query or synthetic record.
3. Compare pre-change versus post-change results.
4. Decide if the issue was inherited from the source or introduced by the change.
5. Record the impact and evidence; route to the right owner and validate the resolution.
