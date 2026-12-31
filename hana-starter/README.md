# Minimal HANA design-time example

This small product-master example is provided as a starting point, not a complete deployable project. Use BAS to generate an authorized HANA native database module with the appropriate HDI plugins and deployment dependencies first.

Set the generated namespace to `LAB` with subfolder behavior that ignores folder names, then add the supplied three files to that module's source directory. Review the namespace and artifact references against the tenant version before deploying.

- `PRODUCT.hdbtable` describes the target column table.
- `PRODUCT.csv` contains six fictional products.
- `PRODUCT.hdbtabledata` maps the CSV to the design-time table.

After an authorized sandbox deployment, verify the product count, distinct product IDs and category counts using Database Explorer. The expected total is six rows, with two products in each category.

The import artifact is appropriate for this static lab seed data. Do not use it to manage normal mutable business records without reviewing the data ownership and redeployment behavior in [SAP's documentation](https://help.sap.com/docs/HANA_CLOUD_DATABASE_CN/d6709f3cfac943968fb75c7d637062b2/35c4dd829d2046f29fc741505302f74d.html).

No HANA deployment was performed as part of preparing this repository.
