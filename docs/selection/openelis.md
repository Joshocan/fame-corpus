# OpenELIS artefact selection

## Purpose and selection rule

The OpenELIS slice represents the laboratory information system side of the laboratory order-to-result workflow. Candidates cover order receipt, sample preparation/management, result entry and validation, relevant APIs, requirements, and schema. Repository pins are in `corpus/catalog/healthcare.yaml`; exact commits and hashes are recorded in the public manifests.

## Selected candidate artefacts

| ID | Source file | Selection reason |
|---|---|---|
| OE-MAN-01 | `OpenELIS-Global-2/docs/User Manual.md` | Only Parts 4 (lab orders), 5 (electronic orders), 12 (results entry), and 13 (validation) are retained because they map to the lab loop. The parts remain separate and share one source group. Conversion alerts are removed as format residue. |
| OE-MAN-02 | `OpenELIS-Global-2/docs/configuration/test-results-configuration.md` | Describes configuration that affects test-result handling in the workflow. |
| OE-MAN-03 | `OpenELIS-Global-2/docs/panel-loinc-terminology-migration.md` | Describes a terminology binding used in the system without importing the LOINC catalogue. |
| OE-REQ-01 | `OpenELIS-Global-2/specs/010-sample-management/spec.md` | Captures requirements for sample management, a central workflow step. |
| OE-REQ-02 | `OpenELIS-Global-2/specs/OGC-949-unified-test-catalog/spec.md` | Captures requirements for the test catalogue used to order and process laboratory tests. |
| OE-SCH-01 | `OpenELIS-Global-2/specs/010-sample-management/data-model.md` | Documents the sample-management data model from the pinned source. |
| OE-API-01 | `.../contracts/add-tests.openapi.yml` | Describes adding tests to a sample/order workflow. |
| OE-API-02 | `.../contracts/create-aliquot.openapi.yml` | Describes aliquot creation, relevant to sample preparation. |
| OE-API-03 | `.../contracts/search-samples.openapi.yml` | Describes finding samples, relevant to sample handling. |
| OE-MAN-04 | `openelis-docs/docs-manual/publish/order-entry-v5/enter-order.xhtml` | Documents order entry; page status is checked against `contracts.json`. |
| OE-MAN-05 | `.../order-entry-v5/prepare-samples.xhtml` | Documents sample preparation after an order is entered. |
| OE-MAN-06 | `.../order-entry-v4/sample-check.xhtml` | Documents sample checking; retained with its review status labelled. |
| OE-MAN-07 | `.../results-330/results-entry.xhtml` | Documents live OpenELIS 3.3.0 results entry and supersedes the corresponding 2024 manual section. |
| OE-MAN-08 | `.../validation-v4.xhtml` | Documents validation and was promoted to the End User Manual on 3.3.0; its page text still says 3.2.2.0, so that discrepancy is preserved. |

The exact repository paths, pins, revisions, and hashes are in the manifest. `OE-META-01` (`openelis-docs/docs-manual/contracts.json`) is retained as curator metadata for page status/version review; it is not an indexed corpus input.

## Collected public artefact

| ID | Source | Decision and rationale |
|---|---|---|
| OE-SCH-02 | Full schema-only dump from a running OpenELIS Global 3.3.0 database | Collected to retain the complete structural context and avoid an arbitrary table boundary in the source artefact. The schema is distributed across roughly 670 Liquibase change files, so one reproducible database snapshot is practical to inspect and cite. The analysis can identify the lab-loop tables while keeping the full dump intact. The dump contains schema definitions only, not clinical row data. Registered against database image `itechuw/openelis-global-2-database:3.3.0` and its recorded digest; licence follows the OpenELIS 3.3.0 repository's MPL-2.0 licence. |

## Explicitly excluded candidates

| Candidate | Reason |
|---|---|
| `docs/fhir-access.md` | Appears only after the selected 3.3.0 pin, on the development branch. Including it would break the pin discipline. |
| `docs/messages.md` | Covers lab-to-lab referral messaging, which is outside the selected workflow and concerns cross-system integration. |
| `specs/001-sample-storage/` | Sample storage is outside the defined lab order-to-result scope. |
| Other parts of the 2024 user manual | They do not correspond to the selected order, electronic order, results entry, or validation steps. |
| Unlisted `.before`, `.orig`, and `.final` documentation drafts | The candidate selection uses the specific pages in the inventory; these alternates are not treated as additional independent sources. |

The five selected 3.3.0 documentation pages include review/draft statuses where applicable. They are retained and labelled because status is evidence about source currency, not an automatic exclusion rule.

Other OpenELIS repository files outside the runbook's candidate inventory are **not screened**, rather than individually rejected.
