# Local laboratory catalogue capture

**Phase:** 9.3  
**State:** Read-only export procedure prepared for the now-running OpenELIS 3.3.0 deployment. Live catalogue CSVs have not yet been captured or reviewed.

## Why these exports are needed

The public schema and source documentation explain how each application represents concepts, tests, panels, mappings and sample constraints. They do not show the local catalogue values installed in the OpenMRS and OpenELIS deployment selected for the experiment. Capture those deployment-specific catalogues independently before proposing any cross-system mapping.

## Version and scope gate

Before exporting, record the actual running OpenMRS platform, O3 application, FHIR2 and Lab on FHIR module versions, plus the OpenELIS release and database migration state. The corpus source pin alone is not a deployed version record. Current observations are in `docs/selection/correspondence-deployment-baseline.md`: OpenELIS 3.3.0 app/database images are running, the webapp health endpoint returned `UP`, and the latest recorded Liquibase order is 1454. OpenMRS FHIR2 4.3.0 is confirmed; Lab on FHIR is not installed. OpenMRS platform/core version and the deployed O3 order-type filter still need recording.

For OpenMRS, `orderableConceptSets` is nested inside each item of the O3 `orderTypes` array, so it will not appear as a top-level property in Implementer Tools. The observed running app shows `orderTypes: []`; there are no entries in that array to inspect for nested set UUIDs. Record that exact UI state. Do not add an entry just to reveal the nested fields. Also inspect the runtime JSON configuration source if available before concluding that there is no override outside the Implementer Tools view.

The backend defines orderable concepts through `order_type_class_map`: an active concept is backend-orderable when its concept class is mapped to an active order type. The SQL therefore exports the active order-type/class mappings, all active concepts in those mapped classes, and active `LabSet` membership separately. This gives the actual backend orderable catalogue without guessing the class names, but it does not prove which sets the current O3 frontend displays when its `orderTypes` array is empty. Preserve that distinction in the export notes.

For OpenELIS, export test rows marked `orderable`, retaining `is_active` and any other status fields, plus relevant panels. Keep the LOINC values from both the legacy `test.loinc` field and `test_code` rows. Export panel membership and sample-type constraints as separate relations. The provided query does not read patient/order/sample/result records.

## Queries

- `tools/sql/openmrs_orderable_catalogue.sql` exports OpenMRS concept UUIDs, display names, concept class, `is_set`, active state, existing LOINC codes, and set membership.
- `tools/sql/openelis_catalogue.sql` exports OpenELIS test IDs/GUIDs, names, local codes, orderability and active flags, section and method, existing LOINC values, sample types, panel membership, panel legacy LOINC, and panel sample-type constraints.

Review the SQL against the actual database schema before running it. The OpenELIS query only reads `panel.loinc` for panels because the corpus's 3.3.0 schema snapshot does not show `panel_terminology_mapping`. If that table exists in the live deployment, inspect its actual deployed columns and add a separate read-only export for its mappings. Do not make up columns from another version.

The SQL files now start a read-only transaction and contain only catalogue `SELECT`s. Run each file as a complete script so the transaction covers every query. A read-only account is still preferred. Save each result grid separately as UTF-8 CSV with headers (or preserve raw database output and record the conversion): three result sets for OpenMRS and three for OpenELIS. Keep the outputs outside the repository until they are reviewed for unexpected identifiers and confirmed to contain catalogue metadata only. Never export patient records, patient identifiers, actual orders, encounters, samples, or results.

### Terminal capture on the Docker host

From the `fame-corpus` root on the Mac, first create a private review folder outside Git:

```bash
mkdir -p /Users/joshuaocansey/Downloads/fame-catalogue-review
```

Run the OpenMRS file inside its MariaDB container. This saves both result sets as tab-separated raw client output because the MariaDB container has no host port published:

```bash
docker exec -i fame-openmrs-db-1 sh -c \
  'exec mariadb --user="$MYSQL_USER" --password="$MYSQL_PASSWORD" "$MYSQL_DATABASE" --batch' \
  < tools/sql/openmrs_orderable_catalogue.sql \
  > /Users/joshuaocansey/Downloads/fame-catalogue-review/openmrs-resultsets.tsv
```

Run the OpenELIS file with PostgreSQL's CSV output. It contains three `SELECT`s, so the file has three CSV result sets, each with its own header:

```bash
docker exec -i -e PGPASSWORD=clinlims openelisglobal-database \
  psql -X -q --csv -U clinlims -d clinlims \
  < tools/sql/openelis_catalogue.sql \
  > /Users/joshuaocansey/Downloads/fame-catalogue-review/openelis-resultsets.csv
```

These are review intermediates, not final registered artefacts. Split the result sets into the five named CSVs in the table below, convert the OpenMRS TSV result sets to UTF-8 CSV, review headers and rows, and only then place approved outputs under `input-raw/`. If the database password differs from the local default, use the configured password locally; never paste it into the repo or chat.

Check the live panel mapping table without reading its rows:

```bash
docker exec -e PGPASSWORD=clinlims openelisglobal-database \
  psql -X -q -U clinlims -d clinlims -c \
  "SELECT table_schema, table_name FROM information_schema.tables \
   WHERE table_schema = 'clinlims' AND lower(table_name) = 'panel_terminology_mapping';"
```

The expected correspondence-stage filenames map to the result sets as follows:

| File | Query result |
|---|---|
| `CORR-OMRS-CAT-01__order-type-class-map.csv` | OpenMRS active backend order types and mapped concept classes |
| `CORR-OMRS-CAT-02__orderable-concepts.csv` | OpenMRS active concepts in backend-mapped orderable classes, including current LOINC mappings |
| `CORR-OMRS-CAT-03__labset-members.csv` | OpenMRS active LabSet panel-to-member concept relation |
| `CORR-OE-CAT-01__orderable-tests.csv` | OpenELIS orderable tests and current codes/sample types |
| `CORR-OE-CAT-02__panels-and-members.csv` | OpenELIS panels and panel-to-test relation |
| `CORR-OE-CAT-03__panel-sample-types.csv` | OpenELIS panel sample-type constraints |

Before export, capture the SQL file hashes with `shasum -a 256 tools/sql/openmrs_orderable_catalogue.sql tools/sql/openelis_catalogue.sql`. After review, record each CSV's exact byte count and SHA-256. Check whether `clinlims.panel_terminology_mapping` exists using `information_schema.tables`; if present, inspect `information_schema.columns` and prepare a separate export using only the deployed columns.

## Proposed correspondence-stage files

```text
corpus/domains/healthcare/correspondence/openmrs-openelis/
  source-manifest.csv
  input-raw/
    CORR-OMRS-CAT-01__orderable-concepts.csv
    CORR-OMRS-CAT-02__panel-members.csv
    CORR-OE-CAT-01__orderable-tests.csv
    CORR-OE-CAT-02__panels-and-members.csv
    CORR-OE-CAT-03__panel-sample-types.csv
```

These are proposed IDs and names, not captured artefacts yet. The correspondence-stage manifest must record, for each export, the source system/version, database schema/migration state, query file and SHA-256, export time, output byte count and SHA-256, columns, inclusion filter, licence/authority basis, source group, and any transform. Do not put these records in the system-model `manifest.csv` or `index-manifest.csv`.

## Current capture status

No deployment catalogue export is present in this workspace. Docker access is unavailable to the assistant process, and no reviewed CSVs have been supplied. The existing schema-only OpenELIS dump and OpenMRS Liquibase schema files informed query design, but do not supply live catalogue values. Implementer Tools was checked after loading the patient Orders app; its `orderTypes` array is empty, and the nested `orderableConceptSets` entries are therefore absent from the displayed configuration. The revised OpenMRS SQL captures backend order-type/class mappings and active mapped concepts without depending on the O3 UI array. The remaining work is to run both scripts from the user's database client, review the six catalogue result sets, and register their actual provenance and hashes. Exact local LOINC mappings remain unknown until those exports are reviewed.
