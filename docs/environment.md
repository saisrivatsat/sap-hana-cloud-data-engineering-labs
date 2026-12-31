# Environment and prerequisites

There are two supported learning paths.

## Local path (no SAP access needed)

- Python 3 with its standard library and SQLite.
- Git for tracking changes.
- Run `python3 scripts/validate.py` from the repository root.
- The script loads both feeds into the same normalized table, enables foreign keys, and checks the model in an in-memory database. It does not authenticate to, or deploy anything into, SAP.

## SAP HANA Cloud path (sandbox only)

Prerequisites: an authorized SAP BTP/Cloud Foundry environment, SAP HANA Cloud database, SAP Business Application Studio (BAS) with the relevant HANA development tools, and permissions to provision/bind development services. Exact service availability and UI names can differ by tenant and release.

1. Create a new HANA Native Application dev space and a fresh database project in BAS.
2. Use the project generator for the database module, deployment tooling, HDI configuration and namespace. Choose a new namespace, for instance `LAB`.
3. Create or bind a dedicated HDI container. Keep the sandbox separate from production and assessment systems.
4. Confirm that the database module's dependencies are installed and supported by the environment's Node.js version.
5. In the generated database module, add a small table and seed file. See [the starter example](../hana-starter/README.md).
6. Deploy just the lab artifact(s), review the log, and verify the object and row count in Database Explorer using an authorized account.
7. Extend the example using the remaining CSV files and labs. Record artifact name, grain and expected count before deployment.

**Configuration is tenant-specific.** Do not copy service bindings, tenant IDs, schema names, passwords, certificates or training workspace metadata. Keep environment-specific values out of Git and use the platform's approved service binding mechanism.

## Official documentation

- [SAP Help: Managing SAP HDI Containers and Artifacts](https://help.sap.com/docs/hana-cloud-database/sap-hana-cloud-sap-hana-database-developer-guide-for-cloud-foundry-multitarget-applications-sap-business-app-studio/managing-sap-hdi-containers-and-artifacts)
- [SAP Help: Table Data (.hdbtabledata)](https://help.sap.com/docs/HANA_CLOUD_DATABASE_CN/d6709f3cfac943968fb75c7d637062b2/35c4dd829d2046f29fc741505302f74d.html)
- [SAP Learning: Developing Data Models with SAP HANA Cloud](https://learning.sap.com/courses/developing-data-models-with-sap-hana-cloud)

Review the documentation for the release running in your own tenant before implementing lab artifacts.
