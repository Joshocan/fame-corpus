# OpenMRS artefact selection

## Purpose and selection rule

The OpenMRS slice represents the EHR side of the laboratory order-to-result workflow. The candidate inventory was selected to cover orders, results, patient and encounter context, relevant data structures, and the user-facing order/test workflow. Files come from pinned repositories listed in `docs/RUNBOOK.md`; the exact resolved commits and hashes are recorded in `corpus/manifest.csv`.

The inventory below describes the current design. Four files were fetched in the initial inventory but remain **pending scope decisions**; they must not be treated as final inclusions until those decisions are logged.

## Selected candidate artefacts

| ID | Source file | Selection reason |
|---|---|---|
| OMRS-API-01 | `openmrs-contrib-rest-api-docs/source/includes/Orders/order.md` | Describes the order API, the EHR representation used when a lab test is requested. |
| OMRS-API-02 | `.../Orders/order_type.md` | Describes order types, needed to interpret what kind of order the workflow creates. |
| OMRS-API-03 | `.../Observations/obs.md` | Describes the observation API, relevant to recording results. |
| OMRS-API-04 | `.../Encounter/encounter.md` | Adds encounter context for the patient-facing clinical workflow. |
| OMRS-API-05 | `.../Concepts/concept.md` | Describes concepts used to represent tests and clinical values. |
| OMRS-API-06 | `.../Concepts/concepts_class.md` | Describes concept classification, which provides context for coded concepts. |
| OMRS-API-07 | `.../Concepts/concept_source.md` | Describes terminology-source binding without importing the terminology itself. |
| OMRS-API-08 | `.../Concepts/concept_map_type.md` | Describes the type of concept mappings, relevant to terminology binding. |
| OMRS-API-09 | `.../Concepts/concept_reference_term_type.md` | Describes reference-term types, relevant to terminology binding. |
| OMRS-API-10 | `.../Patient/patients.md` | Describes patient records, the subject of a lab request and its results. |
| OMRS-API-11 | `.../Patient/patient_identifier_type.md` | Describes patient identifiers used to identify the subject across workflow records. |
| OMRS-API-12 | `openmrs-contrib-o3-docs/content/en-US/docs/backend/fhir-api.mdx` | Documents the OpenMRS FHIR API. Its newer version description is retained and labelled as a version mismatch, rather than silently treated as matching FHIR2 2.2.0. |
| OMRS-SCH-01 | `openmrs-core/.../liquibase-schema-only-2.5.x.xml` | Provides the base schema; normalization retains changes touching the selected lab tables. No 2.6.x snapshot exists at the selected core pin. |
| OMRS-SCH-01b | `openmrs-core/.../liquibase-update-to-latest-2.5.x.xml` | Adds the selected `orders` and `test_order` changes absent from the base snapshot. |
| OMRS-SCH-01c | `openmrs-core/.../liquibase-update-to-latest-2.6.x.xml` | Adds the selected `patient_identifier` change for the pinned 2.6 release. |
| OMRS-MAN-01 | `openmrs-esm-patient-chart/packages/esm-patient-orders-app/README.md` | Describes the patient-chart order application that supports placing lab orders. |
| OMRS-MAN-02 | `openmrs-esm-patient-chart/packages/esm-patient-tests-app/README.md` | Describes the patient-chart tests application, relevant to viewing/managing tests. |
| OMRS-MAN-W01 | OpenMRS wiki page 26936830, `Order Entry End User Guide for Lab Orders` (Confluence v12, current) | Provides user-facing evidence for the lab order-entry workflow. The captured revision and creation time are preserved in manifest metadata. |
| OMRS-REQ-W01 | OpenMRS wiki page 26938220, `O3 Lab & Diagnostics Ordering MVP` (Confluence v13, current) | Provides requirements for the O3 lab and diagnostics ordering workflow. The captured revision and creation time are preserved in manifest metadata. |
| OMRS-REQ-W02 | OpenMRS wiki page 735772680, `Orders App and Lab App Improvements 2026` (Confluence v13, current) | Provides current requirements spanning order creation and lab fulfilment. The captured revision and creation time are preserved in manifest metadata. |

The three schema files share source group `OMRS-SCH`; 01b and 01c amend 01. They are related evidence, not three independent witnesses.

The three `OMRS-META-*` manifest rows point to API response JSON sidecars in `corpus/input-meta/openmrs/`. They preserve page title, current status, version number, and version creation time for curation; they are not indexed inputs.

The three wiki snapshots and their API response sidecars are recorded as `CC-BY-4.0`. OpenMRS's [Copyright and DMCA Policy](https://openmrs.atlassian.net/wiki/spaces/docs/pages/26260029) makes original material posted to OpenMRS-operated websites available under CC BY 4.0 unless otherwise noted, and says specifically identified third-party material may require separate permission. The captured page bodies have no explicit alternate licence notice; the snapshots include references to attachments, but the attachment files themselves are not in this corpus.

## Pending scope decisions

| ID | Source file | Decision still needed |
|---|---|---|
| OMRS-WF-01 | `openmrs-esm-laboratory-app/README.md` | Include only if the O3 Lab App is part of the experiment's OpenMRS workflow. |
| OMRS-SCH-02 | `openmrs-esm-patient-chart/packages/esm-patient-orders-app/src/config-schema.ts` | Optional configuration schema; decide whether runtime configuration is part of the modeled artefact scope. |
| OMRS-SCH-03 | `openmrs-esm-patient-chart/packages/esm-patient-tests-app/src/config-schema.ts` | Optional configuration schema; decide whether runtime configuration is part of the modeled artefact scope. |
| OMRS-SCH-04 | `openmrs-esm-laboratory-app/src/config-schema.ts` | Optional configuration schema and dependent on the O3 Lab App scope decision. |

These rows were fetched by the initial inventory. If excluded, remove or reclassify them in `tools/fetch_corpus.py`, rerun the derived build, and log the decision before release.

## Explicitly deferred or excluded

| Candidate | Decision | Reason |
|---|---|---|
| LOINC, SNOMED CT, CIEL, and NLK terminology content | Deferred | The PoC represents bindings to code systems but does not load the terminology catalogues. This keeps the initial experiment focused on system artefacts and avoids a terminology expansion. |
| Healthcare vocabulary layer for extensible enumerations | Deferred | The first run is intended to use base literals so separability of the domain layer can be examined. |
| NVIDIA Auto Ontology | Excluded for now | The runbook says it reads database metadata rather than the selected documents. |
| OpenMRS integration guides, Lab on FHIR implementation code, and Bahmni synchronization code | Held out | Their subject is integration or they contribute to the correspondence/reference answer key; they must not be supplied to construction. See the private held-out inventory. |

Other OpenMRS repository files outside the runbook's candidate inventory are **not screened**, rather than individually rejected.

## Evidence and unresolved validation

The selection rationale is based on the stated lab-loop scope and the runbook inventory. Before freezing the corpus, confirm the four pending decisions, check the pinned version mismatches are represented in metadata, and record any newly screened alternatives in the selection log.
