# FAME proof of concept: preparing the OpenMRS and OpenELIS artefacts

Runbook for getting the two-system corpus ready for the first pipeline run.

Repository setup, the current versions of the scripts and the sealed evaluation corpus (OpenEMR) are covered in `FAME-Corpus-Repository-Guide.md` (22 December 2026). Its scripts supersede those in Appendix A of this runbook.

Prepared 18 December 2026; links and citation fields added 21 December 2026. Every GitHub path and version pin below was checked, and the scripts in Appendix A were run end to end against the live repositories on 21 December 2026 (fetch, normalise, check, corpus model: all passed). **Workspace update, 24 December 2026:** the pinned GitHub fetch, the 14-file FHIR package slice and workflow page, the three public OpenMRS wiki input snapshots and their API sidecars, and the full OpenELIS 3.3.0 `clinlims` schema-only dump are present and registered. OpenMRS wiki and sidecar licences are recorded as CC-BY-4.0 under the policy for original OpenMRS website content; the captured page bodies show no alternate licence notice, and referenced attachments are not included. The OpenELIS schema is recorded as MPL-2.0 and linked to the database image digest. Held-out wiki snapshots are deferred.

---

## 1. Purpose and scope

The proof of concept is the **development set** of the staged plan. It uses two systems and one workflow:

| | System | Role in Figure 1 |
|---|---|---|
| S3 | OpenMRS (with the O3 frontend and the FHIR2 module) | Electronic health record |
| S2 | OpenELIS Global 2 | Laboratory information system |

**Workflow in scope (the lab loop):** a clinician orders a test, the lab registers and prepares the sample, an analyst enters the result, a validator releases it, and the result returns to the record.

**Kept closed until evaluation:** OpenEMR, the HL7 v2-to-FHIR maps and the Norwegian NILAR case. Do not open them while you tune the prototype.

**Deferred:**
- Terminologies (LOINC, SNOMED CT, CIEL, NLK). Only the fact that an attribute is bound to a code system enters the corpus.
- The healthcare vocabulary layer for the extensible enumerations. The first run uses base literals only.
- NVIDIA Auto Ontology, which was dropped.

**Out of scope inside the two systems:** analyser integration, sample storage, EQA, QC, pathology and cytology, billing, lab-to-lab referral messaging.

---

## 2. Rules

**R1. Input or held out: decide by subject.**
- **Input:** an artefact whose main subject is one system (its functions, data, interfaces) or the shared standard (FHIR R4).
- **Held out:** an artefact whose main subject is connecting systems (an integration note), or anything the answer key is built from (mapping code, domain classes).

The pipeline never sees held-out files: no retrieval index, no prompt, no few-shot example.

**R2. Change the format, never the content.** Allowed: converting formats, selecting whole sections that are in scope, and removing conversion residue (for example the Google Docs alerts in the OpenELIS manual). Not allowed: correcting text, merging near-duplicates, removing outdated or contradictory passages. Contradictions and stale pages are the uncertainty FAME is meant to handle.

**R3. Pin versions that run together, not the latest.** Lab on FHIR 1.5.3 builds against FHIR2 2.2.0 and OpenMRS platform 2.6.0, so the pins follow that combination.

**R4. Label versions and status; keep both old and new.** Record which release each artefact describes and whether it is live, a draft or superseded.

**R5. Artefacts that are not independent count as one source.** Near-duplicates, the parts of one split document, and a base artefact with its amendments share a `source_group` (`SourceArtefact.sourceGroup`), so they never count twice for multi-source corroboration.

**R6. A citation must resolve in the original and in the corpus copy.** Each artefact's `uri` is its GitHub link at the exact commit, and `revision` is that commit (or the page, package or image version for artefacts fetched by hand). The pipeline reads the normalised copy, and line numbers differ between the two: in OE-MAN-07 the sentence "In OpenELIS 3.3.0 this is the only Results Entry screen" is on line 19 of the normalised Markdown but line 15 of the raw XHTML. So use locators that mean the same thing in both copies: headings for prose, changeSet ids for Liquibase XML, JSON pointers for YAML and JSON. Use line ranges only for files copied unchanged, and never character offsets.

**R7. The pipeline reads only what `index-manifest.csv` lists.**

**R8. Every quotation is checked.** A provenance link is `quoted` only if its excerpt really appears in the cited section, compared after removing Markdown markup and extra spaces. Otherwise it becomes `inferred`, and the model's wording goes into `rationale`.

---

## 3. Artefact kinds

**Input kinds** (the core metamodel's ArtefactKind, with `integrationGuide` removed): `apiDoc`, `schema`, `requirement`, `manual`, `workflowDoc`, `profile`, `log`.

**Coverage** (`SourceArtefact.coverage`, the closed ArtefactScope):

| Coverage | Meaning | In this corpus |
|---|---|---|
| `system` | Describes one system | All OpenMRS and OpenELIS input; held-out domain classes and FHIR mapping code |
| `crossCutting` | Its subject is the connection between systems | Integration notes (Lab on FHIR README, `deployomrs.md`, the integration wiki pages), Lab on FHIR code, Bahmni sync code. Never input (R1) |
| `normative` | A published standard | The FHIR R4 slice |

An integration note therefore needs no kind of its own: it is a `manual` or `workflowDoc` with coverage `crossCutting`.

**Evaluation-only kinds** (used only by the held-out set and the reference correspondences, never offered to the LLM): `sourceCode`, and later `mappingSpec` for the v2-to-FHIR maps. Add them to ArtefactKind as an extension, or the held-out corpus file will not load.

Artefact kinds per system in the proof of concept:

| Kind | OpenMRS | OpenELIS | Shared |
|---|---|---|---|
| apiDoc | REST API docs, FHIR API page | 3 OpenAPI contracts | |
| schema | Liquibase snapshot and updates (+ config schemas) | data model spec, database dump | |
| requirement | 2 wiki pages | 2 feature specs | |
| manual | 2 frontend READMEs, wiki user guide | 2024 manual (4 parts), 5 pages for 3.3.0, 2 configuration notes | |
| workflowDoc | Lab App README (if in scope) | none | |
| profile | none | none | FHIR R4 slice |
| log | none | none | |

`profile` is filled only by the FHIR slice, which has coverage `normative`; no extra kind is needed for a standard. `log` stays empty; say so in the paper.

---

## 4. Version pins

| Key | Repository | Pin | Resolved commit | Licence |
|---|---|---|---|---|
| omrs-core | [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | [2.6.17](https://github.com/openmrs/openmrs-core/tree/2.6.17) | cdf442b81c | MPL-2.0 |
| omrs-fhir2 | [openmrs/openmrs-module-fhir2](https://github.com/openmrs/openmrs-module-fhir2) | [2.2.0](https://github.com/openmrs/openmrs-module-fhir2/tree/2.2.0) | 4f0bd8d243 | MPL-2.0 |
| omrs-lof | [openmrs/openmrs-module-labonfhir](https://github.com/openmrs/openmrs-module-labonfhir) | [1.5.3](https://github.com/openmrs/openmrs-module-labonfhir/tree/1.5.3) | 9a2c06ecfc | MPL-2.0 |
| omrs-rest | [openmrs/openmrs-contrib-rest-api-docs](https://github.com/openmrs/openmrs-contrib-rest-api-docs) | [commit 8d84cb58 (last change July 2024)](https://github.com/openmrs/openmrs-contrib-rest-api-docs/tree/8d84cb58be0edf75aaf52af63532396c5a93fb44) | 8d84cb58be | MPL-2.0 |
| omrs-o3docs | [openmrs/openmrs-contrib-o3-docs](https://github.com/openmrs/openmrs-contrib-o3-docs) | [commit e61c362e](https://github.com/openmrs/openmrs-contrib-o3-docs/tree/e61c362e8917e48c8b9fa22fe9821c19f2dbfc7b) | e61c362e89 | MPL-2.0 |
| omrs-chart | [openmrs/openmrs-esm-patient-chart](https://github.com/openmrs/openmrs-esm-patient-chart) | [v13.0.1](https://github.com/openmrs/openmrs-esm-patient-chart/tree/v13.0.1) | 45cb44919c | MPL-2.0 |
| omrs-labapp | [openmrs/openmrs-esm-laboratory-app](https://github.com/openmrs/openmrs-esm-laboratory-app) | [v1.6.0](https://github.com/openmrs/openmrs-esm-laboratory-app/tree/v1.6.0) | a836828054 | MPL-2.0 (package.json) |
| oe | [DIGI-UW/OpenELIS-Global-2](https://github.com/DIGI-UW/OpenELIS-Global-2) | [3.3.0](https://github.com/DIGI-UW/OpenELIS-Global-2/tree/3.3.0) | bcead488e7 | MPL-2.0 |
| oe-docs | [DIGI-UW/openelis-docs](https://github.com/DIGI-UW/openelis-docs) | [commit 622e9a0d](https://github.com/DIGI-UW/openelis-docs/tree/622e9a0de084f1d4d7c5c0c0b628f6227d9bacb4) | 622e9a0de0 | MPL-2.0 |
| bahmni-oe | [Bahmni/OpenElis](https://github.com/Bahmni/OpenElis) | [commit 0524eaf6](https://github.com/Bahmni/OpenElis/tree/0524eaf675fe4a44cd40e501dc70b90069fc0eac) | 0524eaf675 | check |

Full hashes are written to `manifest.csv` on every fetch. The frontend and documentation repositories describe newer releases than the pinned backend. That is expected; label it (R4).

---

## 5. Inventory

Word counts are measured after normalisation (Step 5).

### 5.1 OpenMRS, input (from GitHub)

| ID | Kind | Repo @ pin | Path | Words |
|---|---|---|---|---|
| OMRS-API-01 | apiDoc | omrs-rest | [`source/includes/Orders/order.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Orders/order.md) | 1,148 |
| OMRS-API-02 | apiDoc | omrs-rest | [`source/includes/Orders/order_type.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Orders/order_type.md) | 1,034 |
| OMRS-API-03 | apiDoc | omrs-rest | [`source/includes/Observations/obs.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Observations/obs.md) | 1,338 |
| OMRS-API-04 | apiDoc | omrs-rest | [`source/includes/Encounter/encounter.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Encounter/encounter.md) | 2,590 |
| OMRS-API-05 | apiDoc | omrs-rest | [`source/includes/Concepts/concept.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Concepts/concept.md) | 5,697 |
| OMRS-API-06 | apiDoc | omrs-rest | [`source/includes/Concepts/concepts_class.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Concepts/concepts_class.md) | 884 |
| OMRS-API-07 | apiDoc | omrs-rest | [`source/includes/Concepts/concept_source.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Concepts/concept_source.md) (terminology binding) | 1,057 |
| OMRS-API-08 | apiDoc | omrs-rest | [`source/includes/Concepts/concept_map_type.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Concepts/concept_map_type.md) (terminology binding) | 1,110 |
| OMRS-API-09 | apiDoc | omrs-rest | [`source/includes/Concepts/concept_reference_term_type.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Concepts/concept_reference_term_type.md) (terminology binding) | 1,256 |
| OMRS-API-10 | apiDoc | omrs-rest | [`source/includes/Patient/patients.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Patient/patients.md) | 3,329 |
| OMRS-API-11 | apiDoc | omrs-rest | [`source/includes/Patient/patient_identifier_type.md`](https://github.com/openmrs/openmrs-contrib-rest-api-docs/blob/8d84cb58be0edf75aaf52af63532396c5a93fb44/source/includes/Patient/patient_identifier_type.md) | 1,026 |
| OMRS-API-12 | apiDoc | omrs-o3docs | [`content/en-US/docs/backend/fhir-api.mdx`](https://github.com/openmrs/openmrs-contrib-o3-docs/blob/e61c362e8917e48c8b9fa22fe9821c19f2dbfc7b/content/en-US/docs/backend/fhir-api.mdx) | 1,727 |
| OMRS-SCH-01 | schema | omrs-core @2.6.17 | [`api/src/main/resources/org/openmrs/liquibase/snapshots/schema-only/liquibase-schema-only-2.5.x.xml`](https://github.com/openmrs/openmrs-core/blob/2.6.17/api/src/main/resources/org/openmrs/liquibase/snapshots/schema-only/liquibase-schema-only-2.5.x.xml) (filtered to lab tables: 144 changeSets) | 2,735 |
| OMRS-SCH-01b | schema | omrs-core @2.6.17 | [`.../liquibase/updates/liquibase-update-to-latest-2.5.x.xml`](https://github.com/openmrs/openmrs-core/blob/2.6.17/api/src/main/resources/org/openmrs/liquibase/updates/liquibase-update-to-latest-2.5.x.xml) (filtered: 2 changeSets on `orders`, `test_order`) | 144 |
| OMRS-SCH-01c | schema | omrs-core @2.6.17 | [`.../liquibase/updates/liquibase-update-to-latest-2.6.x.xml`](https://github.com/openmrs/openmrs-core/blob/2.6.17/api/src/main/resources/org/openmrs/liquibase/updates/liquibase-update-to-latest-2.6.x.xml) (filtered: 1 changeSet on `patient_identifier`) | 123 |
| OMRS-MAN-01 | manual | omrs-chart @v13.0.1 | [`packages/esm-patient-orders-app/README.md`](https://github.com/openmrs/openmrs-esm-patient-chart/blob/v13.0.1/packages/esm-patient-orders-app/README.md) | 557 |
| OMRS-MAN-02 | manual | omrs-chart @v13.0.1 | [`packages/esm-patient-tests-app/README.md`](https://github.com/openmrs/openmrs-esm-patient-chart/blob/v13.0.1/packages/esm-patient-tests-app/README.md) | 473 |
| OMRS-WF-01 | workflowDoc | omrs-labapp @v1.6.0 | [`README.md`](https://github.com/openmrs/openmrs-esm-laboratory-app/blob/v1.6.0/README.md) (**scope flag**: only if the O3 Lab App is in scope) | 1,074 |
| OMRS-SCH-02 | schema | omrs-chart @v13.0.1 | [`packages/esm-patient-orders-app/src/config-schema.ts`](https://github.com/openmrs/openmrs-esm-patient-chart/blob/v13.0.1/packages/esm-patient-orders-app/src/config-schema.ts) (optional) | 550 |
| OMRS-SCH-03 | schema | omrs-chart @v13.0.1 | [`packages/esm-patient-tests-app/src/config-schema.ts`](https://github.com/openmrs/openmrs-esm-patient-chart/blob/v13.0.1/packages/esm-patient-tests-app/src/config-schema.ts) (optional) | 499 |
| OMRS-SCH-04 | schema | omrs-labapp @v1.6.0 | [`src/config-schema.ts`](https://github.com/openmrs/openmrs-esm-laboratory-app/blob/v1.6.0/src/config-schema.ts) (optional, scope flag) | 197 |

Lab tables kept from the schema: `orders`, `test_order`, `order_type`, `care_setting`, `obs`, `concept`, `concept_class`, `encounter`, `patient`, `patient_identifier`.

At 2.6.17 there is no 2.6 schema snapshot. The schema is the 2.5.x snapshot plus two update files, which is why there are three schema artefacts. Treat this as a finding, not a nuisance: it is evidential uncertainty in a real artefact.

### 5.2 OpenELIS, input (from GitHub)

| ID | Kind | Repo @ pin | Path | Release / status | Words |
|---|---|---|---|---|---|
| OE-MAN-01 | manual | oe @3.3.0 | [`docs/User Manual.md`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/docs/User%20Manual.md), Part 4 (lab orders) | 2024 manual | 1,574 |
| | | | Part 5 (electronic orders) | | 94 |
| | | | Part 12 (results entry) | | 1,397 |
| | | | Part 13 (results validation) | | 1,548 |
| OE-MAN-02 | manual | oe @3.3.0 | [`docs/configuration/test-results-configuration.md`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/docs/configuration/test-results-configuration.md) | | 823 |
| OE-MAN-03 | manual | oe @3.3.0 | [`docs/panel-loinc-terminology-migration.md`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/docs/panel-loinc-terminology-migration.md) (terminology binding) | | 568 |
| OE-REQ-01 | requirement | oe @3.3.0 | [`specs/010-sample-management/spec.md`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/specs/010-sample-management/spec.md) | | 2,622 |
| OE-REQ-02 | requirement | oe @3.3.0 | [`specs/OGC-949-unified-test-catalog/spec.md`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/specs/OGC-949-unified-test-catalog/spec.md) | | 5,359 |
| OE-SCH-01 | schema | oe @3.3.0 | [`specs/010-sample-management/data-model.md`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/specs/010-sample-management/data-model.md) | | 2,649 |
| OE-API-01 | apiDoc | oe @3.3.0 | [`specs/010-sample-management/contracts/add-tests.openapi.yml`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/specs/010-sample-management/contracts/add-tests.openapi.yml) | | 839 |
| OE-API-02 | apiDoc | oe @3.3.0 | [`specs/010-sample-management/contracts/create-aliquot.openapi.yml`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/specs/010-sample-management/contracts/create-aliquot.openapi.yml) | | 877 |
| OE-API-03 | apiDoc | oe @3.3.0 | [`specs/010-sample-management/contracts/search-samples.openapi.yml`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/specs/010-sample-management/contracts/search-samples.openapi.yml) | | 928 |
| OE-MAN-04 | manual | oe-docs | [`docs-manual/publish/order-entry-v5/enter-order.xhtml`](https://github.com/DIGI-UW/openelis-docs/blob/622e9a0de084f1d4d7c5c0c0b628f6227d9bacb4/docs-manual/publish/order-entry-v5/enter-order.xhtml) | 3.3.0; review requested | 2,574 |
| OE-MAN-05 | manual | oe-docs | [`docs-manual/publish/order-entry-v5/prepare-samples.xhtml`](https://github.com/DIGI-UW/openelis-docs/blob/622e9a0de084f1d4d7c5c0c0b628f6227d9bacb4/docs-manual/publish/order-entry-v5/prepare-samples.xhtml) | 3.3.0 | 2,137 |
| OE-MAN-06 | manual | oe-docs | [`docs-manual/publish/order-entry-v4/sample-check.xhtml`](https://github.com/DIGI-UW/openelis-docs/blob/622e9a0de084f1d4d7c5c0c0b628f6227d9bacb4/docs-manual/publish/order-entry-v4/sample-check.xhtml) | 3.3.0; draft for review | 689 |
| OE-MAN-07 | manual | oe-docs | [`docs-manual/publish/results-330/results-entry.xhtml`](https://github.com/DIGI-UW/openelis-docs/blob/622e9a0de084f1d4d7c5c0c0b628f6227d9bacb4/docs-manual/publish/results-330/results-entry.xhtml) | 3.3.0; live | 2,058 |
| OE-MAN-08 | manual | oe-docs | [`docs-manual/publish/validation-v4.xhtml`](https://github.com/DIGI-UW/openelis-docs/blob/622e9a0de084f1d4d7c5c0c0b628f6227d9bacb4/docs-manual/publish/validation-v4.xhtml) | page text says 3.2.2.0; promoted to the End User Manual on 3.3.0 | 2,091 |
| OE-META-01 | (not indexed) | oe-docs | [`docs-manual/contracts.json`](https://github.com/DIGI-UW/openelis-docs/blob/622e9a0de084f1d4d7c5c0c0b628f6227d9bacb4/docs-manual/contracts.json) | metadata for page status and release | |

In `openelis-docs`, the folder names (`order-entry-v4`, `order-entry-v5`) are page revisions, not application versions. Read the status line at the top of each page, and check `contracts.json`. The repository also holds `.before`, `.orig` and `.final` drafts; use only the pages listed.

Left out on purpose: `docs/fhir-access.md` (exists only after 3.3.0, on the development branch), `docs/messages.md` (lab-to-lab referral, an integration note and out of scope), `specs/001-sample-storage/` (out of scope).

### 5.3 Shared input: FHIR R4 slice (Step 2, not tested here)

| IDs | Kind | Files from the [`hl7.fhir.r4.core` 4.0.1 package](https://packages.fhir.org/hl7.fhir.r4.core/4.0.1) |
|---|---|---|
| SHR-FHIR-01 to 06 | profile | `StructureDefinition-` Task, ServiceRequest, DiagnosticReport, Observation, Specimen, Patient |
| SHR-FHIR-07 to 14 | profile | `ValueSet-` and `CodeSystem-` for request-status, task-status, observation-status, diagnostic-report-status |
| SHR-FHIR-15 | profile | [`workflow-communications.html`](https://hl7.org/fhir/R4/workflow-communications.html) from the R4 specification |

One copy serves both systems. It says nothing about either system, so it cannot leak the answer key. The FHIR specification is published under CC0.

### 5.4 OpenMRS wiki pages, input (Step 3, not tested here)

| ID | Kind | Page | Site and page id |
|---|---|---|---|
| OMRS-MAN-W01 | manual | Order Entry End User Guide for Lab Orders | [openmrs.atlassian.net, 26936830](https://openmrs.atlassian.net/wiki/spaces/projects/pages/26936830) |
| OMRS-REQ-W01 | requirement | O3 Lab & Diagnostics Ordering MVP | [openmrs.atlassian.net, 26938220](https://openmrs.atlassian.net/wiki/spaces/projects/pages/26938220) |
| OMRS-REQ-W02 | requirement | Orders App and Lab App Improvements 2026 | [openmrs.atlassian.net, 735772680](https://openmrs.atlassian.net/wiki/spaces/projects/pages/735772680/Orders+App+and+Lab+App+Improvements+2026) |

Without these, OpenMRS has no requirements at all.

### 5.5 OpenELIS database schema, input (Step 4, not tested here)

| ID | Kind | What |
|---|---|---|
| OE-SCH-02 | schema | Full `pg_dump --schema-only` of the `clinlims` schema from a running OpenELIS 3.3.0 |

OpenELIS has no single schema file: its schema is spread over about 670 Liquibase change files.

### 5.6 Held out

From GitHub (fetched by the script):

| IDs | Kind | What | Used for |
|---|---|---|---|
| OMRS-HO-01 | manual, crossCutting | Lab on FHIR [`README.md`](https://github.com/openmrs/openmrs-module-labonfhir/blob/1.5.3/README.md) @1.5.3 | Evidence for reference correspondences |
| OMRS-HO-02 to 04 | sourceCode, crossCutting | Lab on FHIR [`LabOrderHandler`](https://github.com/openmrs/openmrs-module-labonfhir/blob/1.5.3/api/src/main/java/org/openmrs/module/labonfhir/api/LabOrderHandler.java), [`FetchTaskUpdates`](https://github.com/openmrs/openmrs-module-labonfhir/blob/1.5.3/api/src/main/java/org/openmrs/module/labonfhir/api/scheduler/FetchTaskUpdates.java), [`LabOnFhirServiceImpl`](https://github.com/openmrs/openmrs-module-labonfhir/blob/1.5.3/api/src/main/java/org/openmrs/module/labonfhir/api/service/impl/LabOnFhirServiceImpl.java) @1.5.3 | Reference correspondences |
| OMRS-HO-05 to 09 | sourceCode | FHIR2 translators [`ServiceRequest`](https://github.com/openmrs/openmrs-module-fhir2/blob/2.2.0/api/src/main/java/org/openmrs/module/fhir2/api/translators/impl/ServiceRequestTranslatorImpl.java), [`Task`](https://github.com/openmrs/openmrs-module-fhir2/blob/2.2.0/api/src/main/java/org/openmrs/module/fhir2/api/translators/impl/TaskTranslatorImpl.java), [`Observation`](https://github.com/openmrs/openmrs-module-fhir2/blob/2.2.0/api/src/main/java/org/openmrs/module/fhir2/api/translators/impl/ObservationTranslatorImpl.java), [`DiagnosticReport`](https://github.com/openmrs/openmrs-module-fhir2/blob/2.2.0/api/src/main/java/org/openmrs/module/fhir2/api/translators/impl/DiagnosticReportTranslatorImpl.java), [`PatientIdentifier`](https://github.com/openmrs/openmrs-module-fhir2/blob/2.2.0/api/src/main/java/org/openmrs/module/fhir2/api/translators/impl/PatientIdentifierTranslatorImpl.java) @2.2.0 | Reference correspondences |
| OMRS-HO-10 to 14 | sourceCode | OpenMRS [`Order`](https://github.com/openmrs/openmrs-core/blob/2.6.17/api/src/main/java/org/openmrs/Order.java), [`TestOrder`](https://github.com/openmrs/openmrs-core/blob/2.6.17/api/src/main/java/org/openmrs/TestOrder.java), [`Obs`](https://github.com/openmrs/openmrs-core/blob/2.6.17/api/src/main/java/org/openmrs/Obs.java), [`Concept`](https://github.com/openmrs/openmrs-core/blob/2.6.17/api/src/main/java/org/openmrs/Concept.java), [`Encounter`](https://github.com/openmrs/openmrs-core/blob/2.6.17/api/src/main/java/org/openmrs/Encounter.java) @2.6.17 | Bounded reference model (RQ1) |
| OE-HO-01 | manual, crossCutting | [`docs/deployomrs.md`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/docs/deployomrs.md) @3.3.0, source group DUP-01 | Evidence |
| OE-HO-02 to 05 | sourceCode | [`FhirTransformServiceImpl`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/java/org/openelisglobal/dataexchange/fhir/service/FhirTransformServiceImpl.java), [`TaskInterpreterImpl`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/java/org/openelisglobal/dataexchange/fhir/service/TaskInterpreterImpl.java), [`FhirApiWorkFlowServiceImpl`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/java/org/openelisglobal/dataexchange/fhir/service/FhirApiWorkFlowServiceImpl.java), [`DiagnosticReportTransformServiceImpl`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/java/org/openelisglobal/fhir/service/DiagnosticReportTransformServiceImpl.java) @3.3.0 | Reference correspondences |
| OE-HO-06 to 15 | sourceCode | Domain classes [`Sample`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/java/org/openelisglobal/sample/valueholder/Sample.java), [`SampleItem`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/java/org/openelisglobal/sampleitem/valueholder/SampleItem.java), [`Analysis`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/java/org/openelisglobal/analysis/valueholder/Analysis.java), [`Result`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/java/org/openelisglobal/result/valueholder/Result.java), [`Test`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/java/org/openelisglobal/test/valueholder/Test.java) and their [Hibernate mappings](https://github.com/DIGI-UW/OpenELIS-Global-2/tree/3.3.0/src/main/resources/hibernate/hbm) (plus [`TypeOfSample`](https://github.com/DIGI-UW/OpenELIS-Global-2/blob/3.3.0/src/main/resources/hibernate/hbm/TypeOfSample.hbm.xml)) @3.3.0 | Bounded reference model (RQ1) |
| BAH-HO-01.xx | sourceCode, crossCutting | Bahmni [`openelis/src/org/bahmni/feed/openelis/`](https://github.com/Bahmni/OpenElis/tree/0524eaf675fe4a44cd40e501dc70b90069fc0eac/openelis/src/org/bahmni/feed/openelis) (whole folder, 73 files) | Second, independent route (corroboration) |

The other held-out code has coverage `system`.

Wiki pages (Step 3, not tested here), all kind `manual` (OMRS-HO-W02: `workflowDoc`) with coverage `crossCutting`:

| ID | Page | Site and page id |
|---|---|---|
| OMRS-HO-W01 | Integration with LIS: Implementer's Guide | [openmrs.atlassian.net, 587038729](https://openmrs.atlassian.net/wiki/spaces/docs/pages/587038729) |
| OMRS-HO-W02 | Lab Integration Workflow | [openmrs.atlassian.net, 26937569](https://openmrs.atlassian.net/wiki/spaces/docs/pages/26937569/Lab+Integration+Workflow) |
| OMRS-HO-W03 | OpenMRS-OpenELIS Lab Communication Tutorial | [openmrs.atlassian.net, 26937659](https://openmrs.atlassian.net/wiki/spaces/projects/pages/26937659/OpenMRS-OpenELIS+Lab+Communication+Tutorial) |
| OE-HO-W01 | OpenMRS Interoperability (source group DUP-01) | [uwdigi.atlassian.net, 239992838](https://uwdigi.atlassian.net/wiki/spaces/OG/pages/239992838/OpenMRS+Interoperability) |
| OE-HO-W02 | OpenMRS Integrtion: How to Send a Lab Request from OpenMRS and Result in OpenELIS (title as published) | [uwdigi.atlassian.net, 682852353](https://uwdigi.atlassian.net/wiki/spaces/oeg/pages/682852353/OpenMRS+Integrtion+How+to+Send+a+Lab+Request+from+OpenMRS+and+Result+in+OpenELIS) |
| BAH-HO-W01 | Laboratory Module | [bahmni.atlassian.net/wiki/x/_oDoAQ](https://bahmni.atlassian.net/wiki/x/_oDoAQ) (resolve the id in a browser) |
| BAH-HO-W02 | Configure Laboratory Management System (OpenELIS) | [bahmni.atlassian.net/wiki/x/IgCEBg](https://bahmni.atlassian.net/wiki/x/IgCEBg) (resolve the id in a browser) |

---

## 6. Folder layout

```
corpus/
  _sources/             sparse git checkouts at the pins (reproducibility only, never indexed)
  input-raw/<system>/   verbatim copies of input artefacts
  input/<system>/       normalised input: the ONLY files the pipeline may read
  input-meta/           metadata for you, not the pipeline (contracts.json)
  heldout/<system>/     verbatim held-out artefacts: never indexed, never in a prompt
  manifest.csv          every fetched or registered file: source, pin, commit, sha256, licence
  index-manifest.csv    every normalised input file with its citation fields (the SourceArtefact register)
  corpus-poc-v1.xmi     ArtefactCorpus with one SourceArtefact per input file: what system models cite
  corpus-poc-v1-heldout.xmi  the same for held-out files: cited only by the reference set
  partner-mentions.csv  lines in one system's input that name the other system
  SELECTION_LOG.md      every selection decision, with date and reason
```

`<system>` is `openmrs`, `openelis`, `shared` or `bahmni`.

---

## 7. Steps

### Step 0. Prerequisites

- git 2.35 or newer (for `sparse-checkout --no-cone`), Python 3.8 or newer with `lxml`, pandoc 2 or newer, curl.
- Docker, only for Step 4.
- Save the four scripts from Appendix A into a folder such as `corpus-tools/`.

Tested with git 2.43, Python 3.13, lxml 6.1, pandoc 3.1.

### Step 1. Fetch the GitHub artefacts

```bash
python3 corpus-tools/fetch_corpus.py corpus
```

This does a shallow, blob-filtered, sparse fetch of each repository at its pin, so only the listed files are downloaded. It takes about 15 seconds. Expected end of output:

```
138 files: 35 input, 102 held out. Manifest: corpus/manifest.csv
```

The script stops with `MISSING:` if any path no longer exists at its pin. Rerunning it gives the same files and hashes, and keeps any rows you registered by hand in Steps 2 to 4 (the file count then includes them).

### Step 2. Fetch the FHIR R4 slice (registered in this workspace)

```bash
mkdir -p corpus/input-raw/shared/fhir-r4 /tmp/r4 && cd /tmp/r4
curl -L -o r4core.tgz https://packages.fhir.org/hl7.fhir.r4.core/4.0.1
tar -xzf r4core.tgz
cd -
i=1
for f in StructureDefinition-Task StructureDefinition-ServiceRequest StructureDefinition-DiagnosticReport \
         StructureDefinition-Observation StructureDefinition-Specimen StructureDefinition-Patient \
         ValueSet-request-status CodeSystem-request-status ValueSet-task-status CodeSystem-task-status \
         ValueSet-observation-status CodeSystem-observation-status \
         ValueSet-diagnostic-report-status CodeSystem-diagnostic-report-status; do
  id=$(printf "SHR-FHIR-%02d" $i)
  src=/tmp/r4/package/$f.json
  [ -f "$src" ] || { echo "MISSING $f"; i=$((i+1)); continue; }
  cp "$src" "corpus/input-raw/shared/fhir-r4/${id}__$f.json"
  python3 corpus-tools/register_manual.py corpus "$id" shared input profile normative \
    "corpus/input-raw/shared/fhir-r4/${id}__$f.json" https://packages.fhir.org/hl7.fhir.r4.core/4.0.1 4.0.1 "FHIR R4 4.0.1"
  i=$((i+1))
done
curl -L -o corpus/input-raw/shared/SHR-FHIR-15__workflow-communications.html \
  https://hl7.org/fhir/R4/workflow-communications.html
python3 corpus-tools/register_manual.py corpus SHR-FHIR-15 shared input profile normative \
  corpus/input-raw/shared/SHR-FHIR-15__workflow-communications.html \
  https://hl7.org/fhir/R4/workflow-communications.html 4.0.1 "FHIR R4 4.0.1"
```

Then set the `licence` column of these rows to `CC0-1.0` in `manifest.csv`.

The StructureDefinitions are large because each one carries the full element list and an HTML narrative. Chunk them per element (Step 9) and skip the `text` narrative when indexing.

### Step 3. Snapshot the wiki pages (three public input pages fetched; held-out pages pending)

Confluence Cloud serves public pages through its REST API. For each page in 5.4 (input) and 5.6 (held out):

```bash
snap() {  # site  page-id  destination-file  metadata-json-file
  curl --fail --location --silent --show-error \
    "https://$1/wiki/api/v2/pages/$2?body-format=storage" --output "$4"
  python3 - "$3" "$4" <<'EOF'
import json, sys
out = sys.argv[1]
d = json.load(open(sys.argv[2], encoding="utf-8"))
open(out, "w", encoding="utf-8").write("<h1>" + d["title"] + "</h1>\n" + d["body"]["storage"]["value"])
print(d["title"], "| version", d["version"]["number"], "|", d["version"]["createdAt"])
EOF
}

mkdir -p corpus/input-raw/openmrs corpus/input-meta/openmrs corpus/heldout/openmrs corpus/heldout/openelis corpus/heldout/bahmni
snap openmrs.atlassian.net 26936830  corpus/input-raw/openmrs/OMRS-MAN-W01__26936830.html corpus/input-meta/openmrs/OMRS-META-W01__26936830.json
snap openmrs.atlassian.net 26938220  corpus/input-raw/openmrs/OMRS-REQ-W01__26938220.html corpus/input-meta/openmrs/OMRS-META-REQ-W01__26938220.json
snap openmrs.atlassian.net 735772680 corpus/input-raw/openmrs/OMRS-REQ-W02__735772680.html corpus/input-meta/openmrs/OMRS-META-REQ-W02__735772680.json
snap openmrs.atlassian.net 587038729 corpus/heldout/openmrs/OMRS-HO-W01__587038729.html corpus/heldout/openmrs/OMRS-HO-META-W01__587038729.json
snap openmrs.atlassian.net 26937569  corpus/heldout/openmrs/OMRS-HO-W02__26937569.html corpus/heldout/openmrs/OMRS-HO-META-W02__26937569.json
snap openmrs.atlassian.net 26937659  corpus/heldout/openmrs/OMRS-HO-W03__26937659.html corpus/heldout/openmrs/OMRS-HO-META-W03__26937659.json
snap uwdigi.atlassian.net  239992838 corpus/heldout/openelis/OE-HO-W01__239992838.html corpus/heldout/openelis/OE-HO-META-W01__239992838.json
snap uwdigi.atlassian.net  682852353 corpus/heldout/openelis/OE-HO-W02__682852353.html corpus/heldout/openelis/OE-HO-META-W02__682852353.json
# Bahmni: open the two short links in a browser, read the page id from the address bar, then snap.
```

Register each HTML snapshot with the page link as `uri` and the printed version number as `revision`. Register the three public API JSON sidecars with role `input-meta`, kind `-`, and coverage `system`; keep them under `input-meta/openmrs/` so they do not appear as unlisted files under `input-raw/`. Leave `describes-version` empty unless the page states which release it describes. Example registrations:

```bash
python3 tools/register_manual.py corpus OMRS-MAN-W01 openmrs input manual system \
  corpus/input-raw/openmrs/OMRS-MAN-W01__26936830.html \
  https://openmrs.atlassian.net/wiki/spaces/projects/pages/26936830 "Confluence v<N>" "" "user guide"

python3 tools/register_manual.py corpus OMRS-META-W01 openmrs input-meta - system \
  corpus/input-meta/openmrs/OMRS-META-W01__26936830.json \
  https://openmrs.atlassian.net/wiki/spaces/projects/pages/26936830 "Confluence v<N>" "" "API response metadata for OMRS-MAN-W01"
```

The current registration script accepts `input-meta`; the older script in this runbook's Appendix A is superseded by the repository guide. The script refuses an input artefact with coverage `crossCutting` (R1). For the held-out pages, keep their metadata JSON inside the held-out repository. In `manifest.csv`, set `source_group` to `DUP-01` for `OE-HO-W01`, because it is near-identical to `OE-HO-01`.

If the API refuses anonymous access, save each page from the browser (File, then Save Page As, HTML only) and note the version shown in the page history. Menus and footers saved with the page are format residue and may be removed (R2).

Licences: the Bahmni documentation is CC BY-SA 4.0. Original OpenMRS wiki content is CC-BY-4.0 under the [OpenMRS Copyright and DMCA Policy](https://openmrs.atlassian.net/wiki/spaces/docs/pages/26260029), unless a page notes a third-party exception. Check the UW DIGI wiki licences before archiving those pages.

### Step 4. Dump the OpenELIS database schema (not tested here)

1. Check out the 3.3.0 tag of `DIGI-UW/OpenELIS-Global-2`. Its `docker-compose.yml` refers to `:develop` images. Replace those tags with `3.3.0` if Docker Hub has them. Otherwise build the images from the tag with `build.docker-compose.yml`. Running `develop` images would give you a schema newer than the pin.
2. Start the stack with `docker compose up -d` and wait until the database container `openelisglobal-database` is healthy.
3. List the tables, then dump the full schema. Retain the complete dump as the source artefact; document which tables support the lab-loop analysis separately. This avoids an arbitrary boundary in the source snapshot. The database and schema are both called `clinlims`; the password below is the compose default.

```bash
docker exec -e PGPASSWORD=clinlims openelisglobal-database \
  psql -U clinlims -d clinlims -c '\dt clinlims.*' > /tmp/oe-tables.txt

docker exec -e PGPASSWORD=clinlims openelisglobal-database \
  pg_dump -U clinlims -d clinlims --schema-only --no-owner --no-privileges \
  -n clinlims \
  > corpus/input-raw/openelis/OE-SCH-02__clinlims-schema.sql

python3 corpus-tools/register_manual.py corpus OE-SCH-02 openelis input schema system \
  corpus/input-raw/openelis/OE-SCH-02__clinlims-schema.sql \
  "https://hub.docker.com/r/itechuw/openelis-global-2-database/tags?name=3.3.0" \
  "3.3.0; sha256:4a85cb299cfaa769657b91b7a629f49e9987f65f7ffd702582e28bdcfbdc906e" "OpenELIS Global 3.3.0" \
  "pg_dump schema-only, full clinlims schema"
```

The complete schema remains the source artefact. Use `/tmp/oe-tables.txt` to identify and record which tables are relevant to the lab loop; do not remove unrelated schema objects from the retained dump.

### Step 5. Normalise

```bash
python3 tools/extract_corpus.py corpus
```

Run it again after every Step 2 to 4 registration. What it does, by file type:

| Input | Transform |
|---|---|
| OpenELIS `User Manual.md` | keeps Parts 4, 5, 12 and 13 as separate files and removes Google Docs conversion alerts (132 alert lines, about 4,900 words of residue) |
| OpenMRS Liquibase XML | keeps only the changeSets that touch the 10 lab tables |
| `.xhtml` and `.html` (OpenELIS pages, wiki snapshots, FHIR page) | pandoc to GitHub Markdown |
| `.mdx` | copied as `.md` |
| `.md`, `.yml`, `.ts`, `.json`, `.sql` | copied unchanged |

It writes `index-manifest.csv`, which is also the register of citation fields: one row per indexed file with its `artefact_id`, `uri` (GitHub link at the commit), `revision`, `describes_version`, `source_group`, `kind`, `coverage`, `supersedes` and `amends`.

- The four manual parts get their own ids (`OE-MAN-01-P04` to `P13`) and share `source_group = OE-MAN-01`.
- The three OpenMRS schema files share `OMRS-SCH`, with `01b` and `01c` amending `01`.
- `OE-MAN-07` supersedes `OE-MAN-01-P12`.
- `describes_version` holds only what an artefact says about itself, so it is empty for most files.

The version relations come from two short lists at the top of `extract_corpus.py` (`SUPERSEDES` and `AMENDS`). Keep them in step with the selection log, and record `supersedes` only where the newer artefact fully covers the older one.

Expected result for the GitHub part:

```
openelis   17 files  ~28,827 words
openmrs    21 files  ~28,548 words
```

### Step 6. Check for leaks and integrity

```bash
python3 tools/check_corpus.py corpus
```

| Check | Fails the run when |
|---|---|
| 1 | a file listed for indexing sits under `heldout/` |
| 2 | an input file is byte-identical to a held-out file |
| 3 | `input/` holds a file not in the index manifest, or a file changed after extraction |
| 4 | never fails: lists every line in one system's input that names the other system (`partner-mentions.csv`) |
| 5 | a citation field is empty, an input artefact is `crossCutting`, split parts do not share a group, a `supersedes` or `amends` target is missing, an amendment sits outside its base's group, or either relation has a cycle |

For each line in `partner-mentions.csv`, apply R1 and write the decision in the `decision` column. If the document's main subject is the connection, move the whole file to `heldout/` and set its coverage to `crossCutting`. A passing mention stays.

On the GitHub part, check 4 found no mentions. The wiki snapshots are where hits are likely.

### Step 7. Record status, versions and decisions

1. Confirm that every included artefact has a resolved `licence` in `manifest.csv`.
2. Put the release and status of each artefact in `notes`. Use Section 5.2 for the OpenELIS pages and the status line at the top of each page.
3. Decide the two scope flags: the O3 Lab App (`OMRS-WF-01`, `OMRS-SCH-04`) and the optional config schemas (`OMRS-SCH-02` to `04`). To drop one, remove its row from the `ARTEFACTS` list in `tools/fetch_corpus.py` and run Steps 1, 5 and 6 again.
4. Write every decision into `SELECTION_LOG.md` (template in Appendix B).

### Step 8. Generate the artefact corpus model

```bash
python3 corpus-tools/make_corpus_xmi.py corpus --nsuri <nsURI of your core metamodel>
```

This writes two EMF files:

| File | Contents | Cited by |
|---|---|---|
| `corpus-poc-v1.xmi` | One `ArtefactCorpus` with one `SourceArtefact` per row of `index-manifest.csv` | System models (and correspondences) |
| `corpus-poc-v1-heldout.xmi` | The same for every held-out file | The reference set only |

Keeping them in separate files keeps the hold-out visible in the models themselves. A model element cites an artefact by its id, for example `<evidence href="corpus-poc-v1.xmi#OE-MAN-07"/>`. For that to work, `SourceArtefact.id` must be the ID attribute in your Ecore.

Then:

1. Load both files in EMF and validate **every root**, not only the system models. The validator checks only what it can reach, so the corpus invariants (unique ids, version links staying inside the corpus, amendment groups, no cycles) run only when you validate the corpus roots themselves.
2. The held-out file uses the kind `sourceCode`. It loads only after you add the evaluation-only literals to ArtefactKind (Section 3).
3. If your Ecore names differ from the figure (`ArtefactCorpus`, `artefacts`, `SourceArtefact` and its attributes), change the names at the top of the script.

The generated files were checked by loading them with pyecore against an Ecore written to match your figure. For the GitHub part, 38 input and 102 held-out artefacts loaded, and the three version links (one `supersedes`, two `amends`) resolved by id. They have not yet been loaded with your own Ecore.

### Step 9. Chunk and index (pipeline side)

Build the retrieval index only from `index-manifest.csv`. Chunk along each file's own structure. Every chunk stores its `artefact_id`, a locator kind from your closed LocatorKind, the locator value and its text. Choose locators that survive normalisation (R6):

| File type | Chunk per | Locator | Example from this corpus |
|---|---|---|---|
| Prose (manuals, specs, READMEs, API docs, wiki pages, manual parts) | section under a heading | `heading` | `One screen for all result entry` (OE-MAN-07) |
| Liquibase XML | changeSet | `xpath` on the changeSet id | `//*[local-name()='changeSet'][@id='1644357630219-108']` (creates `test_order`) |
| OpenAPI YAML | path and operation | `jsonPointer`, with `/` in keys written as `~1` | `/paths/~1sample-management~1add-tests/post` |
| FHIR JSON | element or concept; skip `text` | `jsonPointer` | `/snapshot/element/12` |
| SQL dump, TypeScript config (copied unchanged) | `CREATE TABLE` statement or top-level option | `lineRange` | `120-148` |

The xpath uses `local-name()` because Liquibase files declare a default namespace. The filter keeps changeSet ids unchanged, so the same xpath finds the changeSet in the filtered copy and in the original on GitHub.

**How a citation is produced.**

1. The LLM answers with chunk ids and a verbatim quote, never with locators of its own.
2. The pipeline builds each `ProvenanceLink` from the chunk: `evidence` is the chunk's artefact, and `locator` and `locatorValue` are the chunk's locator.
3. It checks the quote against the chunk text (R8). If the quote is found, `excerpt` is set and `rationaleKind = quoted`. If not, `rationaleKind = inferred`, and the LLM's wording goes into `rationale`.
4. `currency` starts as `unknown`. Comparing version labels, or a curator, sets it later.

The result looks like this in a system model, with one capability cited twice:

```xml
<provides id="oe-cap-results-entry" name="Results entry" kind="processExecution"
    confidence="0.9" corroborationCount="1" status="validated">
  <justifiedBy role="primary" rationaleKind="quoted" currency="current"
      locator="heading" locatorValue="One screen for all result entry"
      excerpt="In OpenELIS 3.3.0 this is the only Results Entry screen.">
    <evidence href="corpus-poc-v1.xmi#OE-MAN-07"/>
  </justifiedBy>
  <justifiedBy role="contradicting" rationaleKind="quoted" currency="superseded"
      locator="heading" locatorValue="How to enter results by unit"
      excerpt="To enter results by Unit click on By Unit under the Results module"
      rationale="The 2024 manual describes separate By Unit, By Patient and By Order screens">
    <evidence href="corpus-poc-v1.xmi#OE-MAN-01-P12"/>
  </justifiedBy>
</provides>
```

Because OE-MAN-07 supersedes OE-MAN-01-P12, the second link is marked superseded. Its disagreement does not cap confidence, and it does not count towards corroboration.

Check after indexing: the number of indexed source files equals the number of rows in `index-manifest.csv`, and no chunk path contains `heldout`.

### Step 10. Freeze

1. Put `corpus/` (without `_sources/`) under git. Commit, and tag it `corpus-poc-v1`.
2. Archive two deposits on Zenodo **before the first pipeline run**:
   - the input corpus with `manifest.csv`, `index-manifest.csv`, `corpus-poc-v1.xmi`, the selection log and the scripts;
   - the held-out set with `corpus-poc-v1-heldout.xmi`. You can make this one restricted until the paper is submitted, so the answer key is time-stamped but not public.
3. Include the licence texts (MPL-2.0, CC BY-SA 4.0, CC0) and attribution in both deposits.
4. Any change after the freeze gets a new tag (`corpus-poc-v2`), new corpus files from Step 8 with the new version, and a selection-log entry.
5. In the paper, cite the corpus through its Zenodo DOI rather than the individual repositories, so readers get exactly the files your locators point into.

### Step 11. Readiness checklist

- [ ] Step 1 output: 138 files, no `MISSING`.
- [ ] FHIR slice registered: 15 rows, licence CC0-1.0.
- [ ] Wiki pages registered: 3 input, 7 held out, each with its Confluence version as `revision`.
- [x] Register the full OpenELIS schema dump with its image tag and digest.
- [ ] Identify lab-loop-relevant tables for analysis without filtering the retained dump.
- [x] Check the OpenMRS wiki page bodies for alternate licence notices; none found. Referenced attachments are not included.
- [ ] `check_corpus.py` passes (checks 1 to 3 and 5); every row in `partner-mentions.csv` has a decision.
- [ ] `SUPERSEDES` and `AMENDS` in `extract_corpus.py` match the selection log.
- [ ] Both corpus files generated, loaded with your Ecore, and every root validated.
- [ ] Five citations spot-checked: each locator finds the same passage on GitHub and in the corpus copy.
- [ ] No `CHECK` left in the licence column.
- [ ] Scope flags decided and logged.
- [ ] Version and status in `notes` for every OpenELIS page and every wiki snapshot.
- [ ] Index built from `index-manifest.csv` only; every chunk carries its artefact id and locator; chunk count checked.
- [ ] Construction vocabulary holds base literals only (no healthcare terms, no evaluation-only kinds).
- [ ] Corpus tagged and both deposits archived.

---

## 8. Findings from preparing the corpus

These turned up while checking the sources. Each one is real evidential or interpretive uncertainty you can cite.

1. **The OpenMRS 2.6 schema is spread over three files:** a 2.5.x snapshot and two update files.
2. **The OpenELIS schema is spread over about 670 Liquibase change files.** A database dump is the only practical single schema artefact.
3. **The OpenELIS compose file at the 3.3.0 tag points to `develop` images**, so a naive start runs a different version from the pin.
4. **The OpenELIS manual exists in two generations.** The 2024 manual and the 3.3.0 pages describe the same workflow, partly differently. In 3.3.0, results entry became a single worklist that replaced the By Unit, By Patient and By Order screens.
5. **Several 3.3.0 pages are drafts** ("review requested", "draft for review"), and one page describes 3.2.2.0.
6. **The OpenMRS documentation runs ahead of and behind the pin.** The O3 FHIR API page describes a newer FHIR2 than 2.2.0, and the REST API docs were last changed in July 2024.
7. **Each side has its own status vocabulary.** OpenMRS orders carry a `FulfillerStatus` (RECEIVED, IN_PROGRESS, EXCEPTION, and others). OpenELIS results move through states such as *Not started* and *Accepted by technician* before validation. FHIR has its own lists. This is where your C5 question ("when is a result final?") will show up.
8. **The specimen is modelled differently.** OpenELIS has `Sample` and `SampleItem` entities, while a scan of the Lab on FHIR code on the OpenMRS side found no Specimen resource in the exchange.

---

## 9. After the first run

- **Domain vocabulary.** Look at where base literals forced a wrong or lossy choice. Add healthcare terms only there, each with a parent literal and a source. Then rerun and compare. This comparison is your evidence that the domain layer is separable.
- **Reference set.** Build the development reference correspondences from the held-out code and integration notes, as agreed earlier: two experts, a codebook, a calibration round and Cohen's kappa.
- **Keep the evaluation closed.** OpenEMR, the v2-to-FHIR maps and NILAR stay closed until the prototype is frozen.

---

## Appendix A. Scripts

**Superseded:** use the scripts in `FAME-Corpus-Repository-Guide.md`, Appendix B. They write the held-out corpus model into the closed repository and add the evaluation corpus and the notice generator.

All five were run against the live repositories on 21 December 2026. `register_manual.py`, the `.html` and `.json` paths of `extract_corpus.py`, and `make_corpus_xmi.py` were tested with stand-in files, because the real files come from Steps 2 to 4. The XMI was loaded with pyecore against an Ecore written to match the core metamodel figure.

### A.1 `fetch_corpus.py`

Step 1: fetch the GitHub artefacts at the pins, with their citation fields.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Fetch the FAME proof-of-concept corpus (OpenMRS + OpenELIS) at pinned versions.

Usage:  python3 fetch_corpus.py <corpus-dir>

Creates:
  <corpus-dir>/_sources/        sparse git checkouts (reproducibility only, never indexed)
  <corpus-dir>/input-raw/       verbatim copies of INPUT artefacts
  <corpus-dir>/heldout/         verbatim copies of HELD-OUT artefacts (never indexed)
  <corpus-dir>/manifest.csv     one row per file, with commit and sha256
"""
import csv, hashlib, os, shutil, subprocess, sys, datetime
from urllib.parse import quote

# ---------------------------------------------------------------- pins
REPOS = {
    # key: (GitHub repo, pinned ref: tag or full commit)
    "omrs-core":   ("openmrs/openmrs-core",                 "2.6.17"),
    "omrs-fhir2":  ("openmrs/openmrs-module-fhir2",         "2.2.0"),
    "omrs-lof":    ("openmrs/openmrs-module-labonfhir",     "1.5.3"),
    "omrs-rest":   ("openmrs/openmrs-contrib-rest-api-docs", "8d84cb58be0edf75aaf52af63532396c5a93fb44"),
    "omrs-o3docs": ("openmrs/openmrs-contrib-o3-docs",      "e61c362e8917e48c8b9fa22fe9821c19f2dbfc7b"),
    "omrs-chart":  ("openmrs/openmrs-esm-patient-chart",    "v13.0.1"),
    "omrs-labapp": ("openmrs/openmrs-esm-laboratory-app",   "v1.6.0"),
    "oe":          ("DIGI-UW/OpenELIS-Global-2",            "3.3.0"),
    "oe-docs":     ("DIGI-UW/openelis-docs",                "622e9a0de084f1d4d7c5c0c0b628f6227d9bacb4"),
    "bahmni-oe":   ("Bahmni/OpenElis",                      "0524eaf675fe4a44cd40e501dc70b90069fc0eac"),
}

# ---------------------------------------------------------------- artefacts
# (id, system, role, kind, repo-key, path in repo ['/' at end = whole folder], note)
#   role: input | heldout
#   kind: ArtefactKind for input; evaluation-only kind for held out
RD = "source/includes/"
OE_FHIR = "src/main/java/org/openelisglobal/dataexchange/fhir/service/"
FHIR2_TR = "api/src/main/java/org/openmrs/module/fhir2/api/translators/impl/"
LOF = "api/src/main/java/org/openmrs/module/labonfhir/api/"
OE_VH = "src/main/java/org/openelisglobal/"
OE_HBM = "src/main/resources/hibernate/hbm/"

ARTEFACTS = [
    # ---- OpenMRS, input
    ("OMRS-API-01", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Orders/order.md", ""),
    ("OMRS-API-02", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Orders/order_type.md", ""),
    ("OMRS-API-03", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Observations/obs.md", ""),
    ("OMRS-API-04", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Encounter/encounter.md", ""),
    ("OMRS-API-05", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Concepts/concept.md", ""),
    ("OMRS-API-06", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Concepts/concepts_class.md", ""),
    ("OMRS-API-07", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Concepts/concept_source.md", "terminology binding"),
    ("OMRS-API-08", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Concepts/concept_map_type.md", "terminology binding"),
    ("OMRS-API-09", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Concepts/concept_reference_term_type.md", "terminology binding"),
    ("OMRS-API-10", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Patient/patients.md", ""),
    ("OMRS-API-11", "openmrs", "input", "apiDoc", "omrs-rest", RD + "Patient/patient_identifier_type.md", ""),
    ("OMRS-API-12", "openmrs", "input", "apiDoc", "omrs-o3docs", "content/en-US/docs/backend/fhir-api.mdx", "describes current FHIR2, newer than pinned 2.2.0"),
    # At 2.6.17 the schema is a 2.5.x snapshot plus two update files; all three are needed.
    ("OMRS-SCH-01", "openmrs", "input", "schema", "omrs-core", "api/src/main/resources/org/openmrs/liquibase/snapshots/schema-only/liquibase-schema-only-2.5.x.xml", "base snapshot; filter to lab tables"),
    ("OMRS-SCH-01b", "openmrs", "input", "schema", "omrs-core", "api/src/main/resources/org/openmrs/liquibase/updates/liquibase-update-to-latest-2.5.x.xml", "changes orders, test_order; filter"),
    ("OMRS-SCH-01c", "openmrs", "input", "schema", "omrs-core", "api/src/main/resources/org/openmrs/liquibase/updates/liquibase-update-to-latest-2.6.x.xml", "changes patient_identifier; filter"),
    ("OMRS-MAN-01", "openmrs", "input", "manual", "omrs-chart", "packages/esm-patient-orders-app/README.md", ""),
    ("OMRS-MAN-02", "openmrs", "input", "manual", "omrs-chart", "packages/esm-patient-tests-app/README.md", ""),
    ("OMRS-WF-01",  "openmrs", "input", "workflowDoc", "omrs-labapp", "README.md", "SCOPE FLAG: only if O3 Lab App is in scope"),
    ("OMRS-SCH-02", "openmrs", "input", "schema", "omrs-chart", "packages/esm-patient-orders-app/src/config-schema.ts", "optional"),
    ("OMRS-SCH-03", "openmrs", "input", "schema", "omrs-chart", "packages/esm-patient-tests-app/src/config-schema.ts", "optional"),
    ("OMRS-SCH-04", "openmrs", "input", "schema", "omrs-labapp", "src/config-schema.ts", "optional; SCOPE FLAG"),
    # ---- OpenELIS, input
    ("OE-MAN-01", "openelis", "input", "manual", "oe", "docs/User Manual.md", "2024 manual; extract Parts 4, 5, 12, 13"),
    ("OE-MAN-02", "openelis", "input", "manual", "oe", "docs/configuration/test-results-configuration.md", ""),
    ("OE-MAN-03", "openelis", "input", "manual", "oe", "docs/panel-loinc-terminology-migration.md", "terminology binding"),
    ("OE-REQ-01", "openelis", "input", "requirement", "oe", "specs/010-sample-management/spec.md", ""),
    ("OE-REQ-02", "openelis", "input", "requirement", "oe", "specs/OGC-949-unified-test-catalog/spec.md", ""),
    ("OE-SCH-01", "openelis", "input", "schema", "oe", "specs/010-sample-management/data-model.md", ""),
    ("OE-API-01", "openelis", "input", "apiDoc", "oe", "specs/010-sample-management/contracts/add-tests.openapi.yml", ""),
    ("OE-API-02", "openelis", "input", "apiDoc", "oe", "specs/010-sample-management/contracts/create-aliquot.openapi.yml", ""),
    ("OE-API-03", "openelis", "input", "apiDoc", "oe", "specs/010-sample-management/contracts/search-samples.openapi.yml", ""),
    ("OE-MAN-04", "openelis", "input", "manual", "oe-docs", "docs-manual/publish/order-entry-v5/enter-order.xhtml", "3.3.0 page; check status in contracts.json"),
    ("OE-MAN-05", "openelis", "input", "manual", "oe-docs", "docs-manual/publish/order-entry-v5/prepare-samples.xhtml", "3.3.0 page; check status"),
    ("OE-MAN-06", "openelis", "input", "manual", "oe-docs", "docs-manual/publish/order-entry-v4/sample-check.xhtml", "3.3.0 page; check status"),
    ("OE-MAN-07", "openelis", "input", "manual", "oe-docs", "docs-manual/publish/results-330/results-entry.xhtml", "3.3.0 page; live"),
    ("OE-MAN-08", "openelis", "input", "manual", "oe-docs", "docs-manual/publish/validation-v4.xhtml", "3.3.0 page; End User Manual"),
    ("OE-META-01", "openelis", "input-meta", "-", "oe-docs", "docs-manual/contracts.json", "metadata for page status/version; NOT indexed"),
    # ---- OpenMRS, held out
    ("OMRS-HO-01", "openmrs", "heldout", "manual", "omrs-lof", "README.md", "integration note (coverage crossCutting)"),
    ("OMRS-HO-02", "openmrs", "heldout", "sourceCode", "omrs-lof", LOF + "LabOrderHandler.java", "reference correspondences"),
    ("OMRS-HO-03", "openmrs", "heldout", "sourceCode", "omrs-lof", LOF + "scheduler/FetchTaskUpdates.java", "reference correspondences"),
    ("OMRS-HO-04", "openmrs", "heldout", "sourceCode", "omrs-lof", LOF + "service/impl/LabOnFhirServiceImpl.java", "reference correspondences"),
    ("OMRS-HO-05", "openmrs", "heldout", "sourceCode", "omrs-fhir2", FHIR2_TR + "ServiceRequestTranslatorImpl.java", "reference correspondences"),
    ("OMRS-HO-06", "openmrs", "heldout", "sourceCode", "omrs-fhir2", FHIR2_TR + "TaskTranslatorImpl.java", "reference correspondences"),
    ("OMRS-HO-07", "openmrs", "heldout", "sourceCode", "omrs-fhir2", FHIR2_TR + "ObservationTranslatorImpl.java", "reference correspondences"),
    ("OMRS-HO-08", "openmrs", "heldout", "sourceCode", "omrs-fhir2", FHIR2_TR + "DiagnosticReportTranslatorImpl.java", "reference correspondences"),
    ("OMRS-HO-09", "openmrs", "heldout", "sourceCode", "omrs-fhir2", FHIR2_TR + "PatientIdentifierTranslatorImpl.java", "reference correspondences"),
    ("OMRS-HO-10", "openmrs", "heldout", "sourceCode", "omrs-core", "api/src/main/java/org/openmrs/Order.java", "RQ1 reference model"),
    ("OMRS-HO-11", "openmrs", "heldout", "sourceCode", "omrs-core", "api/src/main/java/org/openmrs/TestOrder.java", "RQ1 reference model"),
    ("OMRS-HO-12", "openmrs", "heldout", "sourceCode", "omrs-core", "api/src/main/java/org/openmrs/Obs.java", "RQ1 reference model"),
    ("OMRS-HO-13", "openmrs", "heldout", "sourceCode", "omrs-core", "api/src/main/java/org/openmrs/Concept.java", "RQ1 reference model"),
    ("OMRS-HO-14", "openmrs", "heldout", "sourceCode", "omrs-core", "api/src/main/java/org/openmrs/Encounter.java", "RQ1 reference model"),
    # ---- OpenELIS, held out
    ("OE-HO-01", "openelis", "heldout", "manual", "oe", "docs/deployomrs.md", "integration note (coverage crossCutting); near-duplicate of the UW DIGI wiki page"),
    ("OE-HO-02", "openelis", "heldout", "sourceCode", "oe", OE_FHIR + "FhirTransformServiceImpl.java", "reference correspondences"),
    ("OE-HO-03", "openelis", "heldout", "sourceCode", "oe", OE_FHIR + "TaskInterpreterImpl.java", "reference correspondences"),
    ("OE-HO-04", "openelis", "heldout", "sourceCode", "oe", OE_FHIR + "FhirApiWorkFlowServiceImpl.java", "reference correspondences"),
    ("OE-HO-05", "openelis", "heldout", "sourceCode", "oe", "src/main/java/org/openelisglobal/fhir/service/DiagnosticReportTransformServiceImpl.java", "reference correspondences"),
    ("OE-HO-06", "openelis", "heldout", "sourceCode", "oe", OE_VH + "sample/valueholder/Sample.java", "RQ1 reference model"),
    ("OE-HO-07", "openelis", "heldout", "sourceCode", "oe", OE_VH + "sampleitem/valueholder/SampleItem.java", "RQ1 reference model"),
    ("OE-HO-08", "openelis", "heldout", "sourceCode", "oe", OE_VH + "analysis/valueholder/Analysis.java", "RQ1 reference model"),
    ("OE-HO-09", "openelis", "heldout", "sourceCode", "oe", OE_VH + "result/valueholder/Result.java", "RQ1 reference model"),
    ("OE-HO-10", "openelis", "heldout", "sourceCode", "oe", OE_VH + "test/valueholder/Test.java", "RQ1 reference model"),
    ("OE-HO-11", "openelis", "heldout", "sourceCode", "oe", OE_HBM + "Sample.hbm.xml", "RQ1 reference model"),
    ("OE-HO-12", "openelis", "heldout", "sourceCode", "oe", OE_HBM + "SampleItem.hbm.xml", "RQ1 reference model"),
    ("OE-HO-13", "openelis", "heldout", "sourceCode", "oe", OE_HBM + "Analysis.hbm.xml", "RQ1 reference model"),
    ("OE-HO-14", "openelis", "heldout", "sourceCode", "oe", OE_HBM + "Result.hbm.xml", "RQ1 reference model"),
    ("OE-HO-15", "openelis", "heldout", "sourceCode", "oe", OE_HBM + "TypeOfSample.hbm.xml", "RQ1 reference model"),
    # ---- Bahmni, held out (second, independent integration route)
    ("BAH-HO-01", "bahmni", "heldout", "sourceCode", "bahmni-oe", "openelis/src/org/bahmni/feed/openelis/", "whole folder; older fork, corroboration route"),
]

LICENCE = "MPL-2.0"  # every repo above, checked 2026-12-18

# ---------------------------------------------------------------- citation fields (SourceArtefact)
# coverage: system | crossCutting | normative. crossCutting = the artefact's subject is the
# connection between the two systems (never input to system-model construction).
CROSS_CUTTING = {"OMRS-HO-01", "OMRS-HO-02", "OMRS-HO-03", "OMRS-HO-04", "OE-HO-01", "BAH-HO-01"}
# describesVersion: only what the artefact itself states, or the release its code belongs to.
# Empty means "the artefact does not say".
DESCRIBES = {
    "OMRS-SCH-01": "OpenMRS 2.5.x", "OMRS-SCH-01b": "OpenMRS 2.5.x", "OMRS-SCH-01c": "OpenMRS 2.6.x",
    "OE-MAN-04": "OpenELIS 3.3.0", "OE-MAN-05": "OpenELIS 3.3.0", "OE-MAN-06": "OpenELIS 3.3.0",
    "OE-MAN-07": "OpenELIS 3.3.0", "OE-MAN-08": "OpenELIS 3.2.2.0",
    "OE-HO-01": "OpenMRS 3.x with OpenELIS 2.6",
}
DESCRIBES_BY_REPO = {"omrs-lof": "Lab on FHIR 1.5.3", "omrs-fhir2": "FHIR2 2.2.0",
                     "omrs-core": "OpenMRS 2.6.17", "oe": "OpenELIS 3.3.0"}  # held-out code only
# sourceGroup: artefacts that are not independent witnesses share a group.
GROUP = {"OMRS-SCH-01": "OMRS-SCH", "OMRS-SCH-01b": "OMRS-SCH", "OMRS-SCH-01c": "OMRS-SCH",
         "OE-HO-01": "DUP-01", "BAH-HO-01": "BAH-HO-01"}


def describes(aid, role, kind, key):
    if aid in DESCRIBES:
        return DESCRIBES[aid]
    if role == "heldout" and kind == "sourceCode":
        return DESCRIBES_BY_REPO.get(key, "")
    return ""


def run(*args, cwd=None):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def checkout(src_root, key, paths):
    repo, ref = REPOS[key]
    d = os.path.join(src_root, key)
    if not os.path.isdir(os.path.join(d, ".git")):
        os.makedirs(d, exist_ok=True)
        run("git", "init", "-q", cwd=d)
        run("git", "remote", "add", "origin", f"https://github.com/{repo}.git", cwd=d)
    run("git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", ref, cwd=d)
    patterns = ["/" + p + ("*" if p.endswith("/") else "") for p in paths]
    run("git", "sparse-checkout", "set", "--no-cone", *patterns, cwd=d)
    run("git", "checkout", "-q", "FETCH_HEAD", cwd=d)
    return d, run("git", "rev-parse", "HEAD", cwd=d)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def main(corpus):
    src_root = os.path.join(corpus, "_sources")
    today = datetime.date.today().isoformat()
    by_repo = {}
    for a in ARTEFACTS:
        by_repo.setdefault(a[4], []).append(a)

    rows = []
    for key, items in by_repo.items():
        d, commit = checkout(src_root, key, [a[5] for a in items])
        repo, ref = REPOS[key]
        print(f"{key:12} {repo} @ {ref} -> {commit[:10]}")
        for aid, system, role, kind, _, path, note in items:
            src = os.path.join(d, path)
            files = []
            if path.endswith("/"):
                for root, _, names in os.walk(src):
                    files += [os.path.join(root, n) for n in sorted(names)]
            else:
                files = [src]
            if not files or not all(os.path.isfile(f) for f in files):
                sys.exit(f"MISSING: {aid} {repo}@{ref}:{path}")
            top = {"input": "input-raw", "input-meta": "input-meta", "heldout": "heldout"}[role]
            for i, f in enumerate(files):
                rel = os.path.relpath(f, d)
                fid = aid if len(files) == 1 else f"{aid}.{i + 1:02d}"
                dest = os.path.join(corpus, top, system, f"{fid}__{os.path.basename(f).replace(' ', '_')}")
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copy2(f, dest)
                rows.append({
                    "id": fid, "system": system, "role": role, "kind": kind,
                    "coverage": "crossCutting" if aid in CROSS_CUTTING else "system",
                    "repo": repo, "ref": ref, "commit": commit, "path": rel,
                    # permanent link: the commit, not the tag, so the citation can never move
                    "uri": f"https://github.com/{repo}/blob/{commit}/{quote(rel)}",
                    "file": os.path.relpath(dest, corpus), "bytes": os.path.getsize(dest),
                    "sha256": sha256(dest), "licence": LICENCE, "retrieved": today,
                    "describes_version": describes(aid, role, kind, key),
                    "source_group": GROUP.get(aid, ""), "notes": note,
                })

    # Keep rows registered by hand (register_manual.py) when the fetch is re-run.
    mpath = os.path.join(corpus, "manifest.csv")
    if os.path.exists(mpath):
        fetched = {r["id"] for r in rows}
        kept = [r for r in csv.DictReader(open(mpath, encoding="utf-8"))
                if r["commit"] == "" and r["id"] not in fetched]
        rows += kept
        if kept:
            print(f"kept {len(kept)} hand-registered rows from the previous manifest")
    with open(mpath, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    n_in = sum(r["role"] == "input" for r in rows)
    n_ho = sum(r["role"] == "heldout" for r in rows)
    print(f"\n{len(rows)} files: {n_in} input, {n_ho} held out. Manifest: {corpus}/manifest.csv")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
```

</details>

### A.2 `register_manual.py`

Steps 2 to 4: register a file fetched by hand, with its citation fields.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Register an artefact you fetched by hand (wiki snapshot, FHIR file, database dump).

Usage:
  python3 register_manual.py <corpus-dir> <id> <system> <role> <kind> <coverage> <file> \
                             <uri> <revision> [describes-version] [notes]

  <file>       must already sit under <corpus-dir>/input-raw/<system>/ or <corpus-dir>/heldout/<system>/
  role         input | heldout
  coverage     system | crossCutting | normative
  uri          where a reader can open the original (page URL, package URL)
  revision     the exact copy: Confluence page version, package version, image tag or digest
  describes-version   what the artefact itself says it describes ("" if it does not say)
Appends one row to manifest.csv. Then re-run extract_corpus.py and check_corpus.py.
"""
import csv, datetime, hashlib, os, sys

COVERAGE = {"system", "crossCutting", "normative"}


def main(corpus, aid, system, role, kind, coverage, path, uri, revision, describes="", notes=""):
    if coverage not in COVERAGE:
        sys.exit(f"coverage must be one of {sorted(COVERAGE)}")
    if role == "input" and coverage == "crossCutting":
        sys.exit("an input artefact cannot be crossCutting (rule R1): register it as heldout")
    rel = os.path.relpath(os.path.abspath(path), os.path.abspath(corpus))
    expected = ("input-raw" if role == "input" else "heldout") + os.sep + system + os.sep
    if not rel.startswith(expected):
        sys.exit(f"{path} must be under {corpus}/{expected}")
    mpath = os.path.join(corpus, "manifest.csv")
    rows = list(csv.DictReader(open(mpath, encoding="utf-8")))
    if any(r["id"] == aid for r in rows):
        sys.exit(f"id {aid} already in manifest")
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    rows.append({"id": aid, "system": system, "role": role, "kind": kind, "coverage": coverage,
                 "repo": uri, "ref": revision, "commit": "", "path": "", "uri": uri,
                 "file": rel, "bytes": os.path.getsize(path), "sha256": digest, "licence": "CHECK",
                 "retrieved": datetime.date.today().isoformat(), "describes_version": describes,
                 "source_group": "", "notes": notes})
    with open(mpath, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"registered {aid}: {rel}  (licence set to CHECK: fill it in)")


if __name__ == "__main__":
    if len(sys.argv) not in (10, 11, 12):
        sys.exit(__doc__)
    main(*sys.argv[1:])
```

</details>

### A.3 `extract_corpus.py`

Step 5: normalise into input/ and write index-manifest.csv, the citation register.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Normalise the INPUT artefacts into the files the pipeline may index.

Usage:  python3 extract_corpus.py <corpus-dir>

Reads <corpus-dir>/manifest.csv and <corpus-dir>/input-raw/, writes
  <corpus-dir>/input/<system>/...      normalised files (the ONLY files the pipeline reads)
  <corpus-dir>/index-manifest.csv      one row per normalised file: the SourceArtefact register
                                       (artefact id, uri at the commit, revision, version, group,
                                       kind, coverage, supersedes, amends)
Changes format only, never content. Held-out files are not touched.
Needs: pandoc, python3-lxml.
"""
import csv, hashlib, os, re, shutil, subprocess, sys
from lxml import etree

MANUAL_PARTS = ["PART 4:", "PART 5:", "PART 12:", "PART 13:"]          # OE-MAN-01
LAB_TABLES = {"orders", "test_order", "order_type", "care_setting", "obs", "concept",
              "concept_class", "encounter", "patient", "patient_identifier"}  # OMRS-SCH-01*
TABLE_ATTRS = ("tableName", "baseTableName")

# Version relations between INPUT artefacts, at index-file level (see the selection log).
# Record supersedes only where the newer artefact fully covers the older one.
SUPERSEDES = {"OE-MAN-07": ["OE-MAN-01-P12"]}            # 3.3.0 results page replaces 2024 Part 12
AMENDS = {"OMRS-SCH-01b": ["OMRS-SCH-01"], "OMRS-SCH-01c": ["OMRS-SCH-01"]}  # updates to the snapshot


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def words(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        return len(f.read().split())


def split_manual(src, out_dir, sid):
    """Keep only the selected top-level parts of the OpenELIS 2024 user manual."""
    lines = open(src, encoding="utf-8").read().split("\n")
    heads = [i for i, l in enumerate(lines) if l.startswith("# ")]
    outs = []
    for k, i in enumerate(heads):
        title = re.sub(r"[*#]", "", lines[i]).strip()
        part = next((p for p in MANUAL_PARTS if title.startswith(p)), None)
        if not part:
            continue
        j = heads[k + 1] if k + 1 < len(heads) else len(lines)
        num = re.search(r"PART (\d+)", part).group(1)
        dest = os.path.join(out_dir, f"{sid}-P{int(num):02d}.md")
        # Drop Google Docs conversion alerts (format residue, ~35 words each, not content).
        part_lines = [l for l in lines[i:j] if not l.startswith('<p id="gdcalert')]
        with open(dest, "w", encoding="utf-8") as f:
            f.write("\n".join(part_lines).rstrip() + "\n")
        outs.append((dest, f"split+strip-gd2md-alerts:{title[:40]}"))
    if len(outs) != len(MANUAL_PARTS):
        sys.exit(f"Expected {len(MANUAL_PARTS)} manual parts, found {len(outs)}")
    return outs


def filter_liquibase(src, dest):
    """Keep only changeSets that create or change one of the lab tables."""
    tree = etree.parse(src)
    root = tree.getroot()
    kept = 0
    for cs in list(root):
        if not isinstance(cs.tag, str) or not cs.tag.endswith("changeSet"):
            continue
        hit = any(el.get(a) in LAB_TABLES for el in cs.iter() if isinstance(el.tag, str) for a in TABLE_ATTRS)
        if hit:
            kept += 1
        else:
            root.remove(cs)
    tree.write(dest, encoding="utf-8", xml_declaration=True, pretty_print=True)
    return kept


def main(corpus):
    rows = list(csv.DictReader(open(os.path.join(corpus, "manifest.csv"), encoding="utf-8")))
    shutil.rmtree(os.path.join(corpus, "input"), ignore_errors=True)  # input/ is fully derived: rebuild it
    index = []
    for r in rows:
        if r["role"] != "input":
            continue
        src = os.path.join(corpus, r["file"])
        out_dir = os.path.join(corpus, "input", r["system"])
        os.makedirs(out_dir, exist_ok=True)
        base, ext = os.path.splitext(os.path.basename(src))
        outs = []
        if r["id"] == "OE-MAN-01":
            outs = split_manual(src, out_dir, r["id"])
        elif ext in (".xhtml", ".html"):  # openelis-docs pages, wiki snapshots, FHIR narrative pages
            dest = os.path.join(out_dir, base + ".md")
            subprocess.run(["pandoc", "-f", "html", "-t", "gfm", "--wrap=none", src, "-o", dest], check=True)
            outs = [(dest, "pandoc:html->gfm")]
        elif r["id"].startswith("OMRS-SCH-01"):
            dest = os.path.join(out_dir, base + ".lab-tables.xml")
            n = filter_liquibase(src, dest)
            outs = [(dest, f"liquibase-filter:{n} changeSets")]
        else:  # .md .mdx .yml .ts .json .sql : copy unchanged (mdx is read as Markdown)
            dest = os.path.join(out_dir, base + (".md" if ext == ".mdx" else ext))
            with open(src, "rb") as a, open(dest, "wb") as b:
                b.write(a.read())
            outs = [(dest, "copy")]
        split = len(outs) > 1
        for dest, how in outs:
            aid = os.path.splitext(os.path.basename(dest))[0] if split else r["id"]
            index.append({
                "artefact_id": aid, "index_file": os.path.relpath(dest, corpus), "source_id": r["id"],
                "system": r["system"], "kind": r["kind"], "coverage": r.get("coverage", ""),
                "uri": r.get("uri", ""), "revision": r["commit"] or r["ref"],
                "describes_version": r.get("describes_version", ""),
                # parts of one split document are one witness: they share a group
                "source_group": r.get("source_group", "") or (r["id"] if split else ""),
                "supersedes": "", "amends": "",
                "transform": how, "words": words(dest), "sha256": sha256(dest), "notes": r["notes"]})

    ids = {i["artefact_id"] for i in index}
    for i in index:
        for field, rel in (("supersedes", SUPERSEDES), ("amends", AMENDS)):
            targets = [x for x in rel.get(i["artefact_id"], []) if x in ids]
            missing = [x for x in rel.get(i["artefact_id"], []) if x not in ids]
            if missing:
                print(f"warning: {i['artefact_id']} {field} {missing}, not in the index")
            i[field] = " ".join(targets)

    with open(os.path.join(corpus, "index-manifest.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(index[0].keys()), extrasaction="ignore")
        w.writeheader()
        w.writerows(index)
    for s in sorted({i["system"] for i in index}):
        n = sum(int(i["words"]) for i in index if i["system"] == s)
        print(f"{s:9} {sum(i['system'] == s for i in index):3} files  ~{n:,} words")
    print(f"Index manifest: {corpus}/index-manifest.csv")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
```

</details>

### A.4 `check_corpus.py`

Step 6: leakage, integrity and citation-field checks.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Leakage and consistency checks before the corpus is frozen.

Usage:  python3 check_corpus.py <corpus-dir>

1. No file the pipeline may index sits under heldout/.
2. No indexed file is byte-identical to a held-out file.
3. Every file in input/ is listed in index-manifest.csv, and every sha256 still matches.
4. Partner-system mentions in the input (possible integration notes): listed for a human decision.
5. Citation fields: every indexed artefact has an id, uri, revision, kind and coverage; no input is
   crossCutting; parts of one split document share a group; supersedes and amends point at indexed
   artefacts, amendments share their base's group, and neither relation has a cycle.
Exit code 1 if checks 1, 2, 3 or 5 fail. Check 4 never fails; it writes partner-mentions.csv for review.
"""
import csv, hashlib, os, re, sys

PARTNER = {  # mentions of the OTHER system inside one system's input
    "openmrs": re.compile(r"open\s?elis|\bELIS\b", re.I),
    "openelis": re.compile(r"open\s?mrs|isant[eé]\s?plus|bahmni", re.I),
}


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main(corpus):
    ok = True
    idx = list(csv.DictReader(open(os.path.join(corpus, "index-manifest.csv"), encoding="utf-8")))
    man = list(csv.DictReader(open(os.path.join(corpus, "manifest.csv"), encoding="utf-8")))

    # 1
    bad = [i["index_file"] for i in idx if i["index_file"].startswith("heldout")]
    print(f"[1] indexed files under heldout/: {len(bad)}")
    ok &= not bad

    # 2
    held = {m["sha256"]: m["id"] for m in man if m["role"] == "heldout"}
    clash = [(i["index_file"], held[i["sha256"]]) for i in idx if i["sha256"] in held]
    print(f"[2] indexed files identical to a held-out file: {len(clash)}")
    for c in clash:
        print("    ", c)
    ok &= not clash

    # 3
    listed = {i["index_file"] for i in idx}
    on_disk = {os.path.relpath(os.path.join(r, f), corpus)
               for r, _, fs in os.walk(os.path.join(corpus, "input")) for f in fs}
    stray, changed = on_disk - listed, [i["index_file"] for i in idx if sha256(os.path.join(corpus, i["index_file"])) != i["sha256"]]
    print(f"[3] unlisted files in input/: {len(stray)}; files changed since extraction: {len(changed)}")
    for s in sorted(stray) + changed:
        print("    ", s)
    ok &= not stray and not changed

    # 4
    hits = []
    for i in idx:
        pat = PARTNER.get(i["system"])
        if not pat:
            continue
        for n, line in enumerate(open(os.path.join(corpus, i["index_file"]), encoding="utf-8", errors="ignore"), 1):
            if pat.search(line):
                hits.append({"index_file": i["index_file"], "line": n, "text": line.strip()[:200], "decision": ""})
    with open(os.path.join(corpus, "partner-mentions.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["index_file", "line", "text", "decision"])
        w.writeheader()
        w.writerows(hits)
    files = sorted({h["index_file"] for h in hits})
    print(f"[4] partner mentions to review: {len(hits)} lines in {len(files)} files -> partner-mentions.csv")
    for fl in files:
        print(f"     {sum(h['index_file'] == fl for h in hits):3}  {fl}")

    # 5
    problems = []
    by_id = {}
    for i in idx:
        if i["artefact_id"] in by_id:
            problems.append(f"duplicate artefact id {i['artefact_id']}")
        by_id[i["artefact_id"]] = i
        for f in ("artefact_id", "uri", "revision", "kind", "coverage"):
            if not i.get(f):
                problems.append(f"{i['artefact_id'] or i['index_file']}: empty {f}")
        if i.get("coverage") == "crossCutting":
            problems.append(f"{i['artefact_id']}: input artefact is crossCutting (rule R1)")
    for sid in {i["source_id"] for i in idx}:
        parts = [i for i in idx if i["source_id"] == sid]
        if len(parts) > 1 and (len({p["source_group"] for p in parts}) != 1 or not parts[0]["source_group"]):
            problems.append(f"{sid}: split parts do not share one source_group")
    rel = {f: {i["artefact_id"]: i[f].split() for i in idx if i.get(f)} for f in ("supersedes", "amends")}
    for f, edges in rel.items():
        for a, targets in edges.items():
            for b in targets:
                if b not in by_id:
                    problems.append(f"{a} {f} {b}: target not indexed")
                elif f == "amends" and (not by_id[a]["source_group"] or by_id[a]["source_group"] != by_id[b]["source_group"]):
                    problems.append(f"{a} amends {b}: not in the same source_group")
        def reach(start, seen=None):
            seen = set() if seen is None else seen
            for n in edges.get(start, []):
                if n not in seen:
                    seen.add(n)
                    reach(n, seen)
            return seen
        for a in edges:
            if a in reach(a):
                problems.append(f"{f} cycle through {a}")
    print(f"[5] citation-field problems: {len(problems)}")
    for pr in problems:
        print("    ", pr)
    ok &= not problems

    print("\nRESULT:", "PASS (checks 1-3, 5)" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
```

</details>

### A.5 `make_corpus_xmi.py`

Step 8: write the artefact corpus as EMF XMI.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Write the artefact corpus as EMF XMI: one ArtefactCorpus with one SourceArtefact per artefact.

Usage:
  python3 make_corpus_xmi.py <corpus-dir> --nsuri <your core nsURI> [--prefix fame] [--name corpus-poc-v1]

Writes
  <corpus-dir>/<name>.xmi           input artefacts (from index-manifest.csv): what system models cite
  <corpus-dir>/<name>-heldout.xmi   held-out artefacts (from manifest.csv): cited only by the reference set
Class, reference and attribute names follow the core metamodel figure:
  ArtefactCorpus(id, version) --artefacts--> SourceArtefact(id, uri, describesVersion, revision,
  sourceGroup, kind, coverage, supersedes, amends). Rename below if your Ecore differs.
Cross-references use the artefact id, so SourceArtefact.id must be the Ecore ID attribute.
Models cite an artefact as  <evidence href="<name>.xmi#<artefact id>"/>.
"""
import argparse, csv, os, sys
from xml.sax.saxutils import quoteattr

CORPUS, REF, ART = "ArtefactCorpus", "artefacts", "SourceArtefact"
FIELDS = [("id", "artefact_id"), ("uri", "uri"), ("describesVersion", "describes_version"),
          ("revision", "revision"), ("sourceGroup", "source_group"), ("kind", "kind"),
          ("coverage", "coverage"), ("supersedes", "supersedes"), ("amends", "amends")]
EVAL_ONLY_KINDS = {"sourceCode", "mappingSpec"}


def write(path, ns, prefix, corpus_id, version, rows):
    ids = {r["artefact_id"] for r in rows}
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           f'<{prefix}:{CORPUS} xmi:version="2.0" xmlns:xmi="http://www.omg.org/XMI" '
           f'xmlns:{prefix}={quoteattr(ns)} id={quoteattr(corpus_id)} version={quoteattr(version)}>']
    for r in rows:
        for f in ("supersedes", "amends"):
            bad = [x for x in r.get(f, "").split() if x not in ids]
            if bad:
                sys.exit(f"{r['artefact_id']} {f} {bad}: not in this corpus")
        attrs = " ".join(f"{a}={quoteattr(r[c])}" for a, c in FIELDS if r.get(c))
        out.append(f"  <{REF} {attrs}/>")
    out.append(f"</{prefix}:{CORPUS}>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print(f"{path}: {len(rows)} artefacts")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("corpus")
    ap.add_argument("--nsuri", required=True, help="nsURI of your core metamodel package")
    ap.add_argument("--prefix", default="fame")
    ap.add_argument("--name", default="corpus-poc-v1")
    a = ap.parse_args()

    idx = list(csv.DictReader(open(os.path.join(a.corpus, "index-manifest.csv"), encoding="utf-8")))
    write(os.path.join(a.corpus, a.name + ".xmi"), a.nsuri, a.prefix, a.name, a.name, idx)

    held = []
    for r in csv.DictReader(open(os.path.join(a.corpus, "manifest.csv"), encoding="utf-8")):
        if r["role"] != "heldout":
            continue
        held.append({"artefact_id": r["id"], "uri": r.get("uri", ""), "describes_version": r.get("describes_version", ""),
                     "revision": r["commit"] or r["ref"], "source_group": r.get("source_group", ""),
                     "kind": r["kind"], "coverage": r.get("coverage", ""), "supersedes": "", "amends": ""})
    write(os.path.join(a.corpus, a.name + "-heldout.xmi"), a.nsuri, a.prefix, a.name + "-heldout", a.name, held)
    kinds = sorted({h["kind"] for h in held} & EVAL_ONLY_KINDS)
    if kinds:
        print(f"note: the held-out corpus uses {kinds}; add these literals to ArtefactKind as the "
              f"evaluation-only extension, or the held-out file will not load.")


if __name__ == "__main__":
    main()
```

</details>

---

## Appendix B. Selection log template (`SELECTION_LOG.md`)

Pre-filled with the decisions made so far.

| Date | Decision | Artefacts | Reason |
|---|---|---|---|
| 2026-12-03 | Development pair is OpenMRS + OpenELIS; OpenEMR, v2-to-FHIR maps and NILAR kept for evaluation | all | Avoid tuning on evaluation data |
| 2026-12-18 | Integration guides held out; `integrationGuide` removed from ArtefactKind. Since 21 December they are `manual` or `workflowDoc` with coverage `crossCutting` | OMRS-HO-01, OE-HO-01, wiki integration pages | They record correspondences already made, so reading them turns construction into copying |
| 2026-12-18 | Pins follow Lab on FHIR 1.5.3 (FHIR2 2.2.0, OpenMRS 2.6) | omrs-* | Reference must describe a combination that runs |
| 2026-12-18 | OpenMRS schema taken from the 2.5.x snapshot plus the 2.5.x and 2.6.x updates | OMRS-SCH-01, 01b, 01c | No 2.6 snapshot exists at 2.6.17 |
| 2026-12-18 | OpenELIS manual: Parts 4, 5, 12, 13 only; conversion alerts removed | OE-MAN-01 | Lab loop scope; alerts are format residue |
| 2026-12-18 | Only finished pages from openelis-docs; drafts kept and labelled | OE-MAN-04 to 08 | R2, R4 |
| 2026-12-18 | Excluded `docs/fhir-access.md`, `docs/messages.md`, `specs/001-sample-storage/` | | After the pin; referral integration; out of scope |
| 2026-12-18 | Terminologies deferred; terminology-binding pages added | OMRS-API-07 to 09, OE-MAN-03 | Model needs the binding, not the codes |
| 2026-12-18 | FHIR R4 slice added as shared input | SHR-FHIR-01 to 15 | Grounds FHIR knowledge with provenance |
| 2026-12-18 | First run uses base literals only | vocabulary | Tests that the domain layer is separable |
| 2026-12-18 | NVIDIA Auto Ontology dropped for now | | Reads database metadata only, not documents |
| 2026-12-21 | `uri` is the GitHub link at the commit; `revision` is the commit, or the page, package or image version | all | Citations must never move (R6) |
| 2026-12-21 | Locators chosen to survive normalisation: heading, changeSet xpath, JSON pointer; line ranges only for unchanged files | all | Line numbers differ between original and corpus copy (R6) |
| 2026-12-21 | Every quotation verified against the chunk; unverified quotes become `inferred` | all | Stops invented quotes looking like evidence (R8) |
| 2026-12-21 | Manual parts share `source_group` OE-MAN-01; schema files share OMRS-SCH, with 01b and 01c amending 01 | OE-MAN-01-P04 to P13, OMRS-SCH-01, 01b, 01c | Not independent witnesses (R5) |
| 2026-12-21 | OE-MAN-07 supersedes OE-MAN-01-P12 | | The 3.3.0 page replaces the 2024 results-entry screens |
| 2026-12-21 | Lab on FHIR code and Bahmni sync code have coverage `crossCutting` | OMRS-HO-02 to 04, BAH-HO-01 | Their subject is the connection between the systems |
| 2026-12-21 | Added a UW DIGI integration how-to as a held-out integration note | OE-HO-W02 | Its subject is connecting the two systems |
| | O3 Lab App in or out of scope: *to decide* | OMRS-WF-01, OMRS-SCH-04 | |
| | Optional config schemas in or out: *to decide* | OMRS-SCH-02 to 04 | |
