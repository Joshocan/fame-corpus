# FAME-Corpus build phases

This roadmap combines the repository setup guide with the source-selection and preparation runbook. It describes the public development corpus. Work involving `fame-corpus-closed` is called out as a dependency and can be deferred, but a complete reproducible release needs that private side in place.

## Phase 1 — Repository foundation

Add the public README, citation metadata, MIT licence, ignore and attributes files, GitHub workflow, pull request template, Python requirements, runbook and selection log.

**Ready when:** the account and ORCID are filled into `CITATION.cff`, the runbook is present, the licence and repository metadata are settled, and the starter files are committed. The core metamodel `nsURI` is required later for XMI generation, not for this setup phase.

## Phase 2 — Build tools and local prerequisites

The public build scripts are in `tools/`. Install Git, Python dependencies from `tools/requirements.txt`, and Pandoc. Docker is needed only when regenerating the OpenELIS database snapshot. The YAML catalogue and `tools/build_corpus.py` are the current public build path.

**Ready when:** all scripts are present and the local prerequisites needed for each source are available.

## Phase 3 — Pin and fetch the GitHub development sources

The healthcare YAML catalogue pins public development inputs. The held-out source inventory and evaluation fetch plan are kept out of this public repository. Public selection records explain why the development artefacts fit the lab order-to-result workflow.

Private evaluation files and their manifest must stay in the separate private workspace; they are not part of the public build.

**Ready when:** all pinned paths resolve, expected hashes are recorded, and public versus private files are separated.

## Phase 4 — Add manually retrieved public inputs

The healthcare catalogue records the 15-file FHIR R4 slice, three OpenMRS input wiki snapshots, and full OpenELIS 3.3.0 schema-only dump. Use `docs/selection/` for their public inclusion rationale. Keep source revisions and licences in the catalogue and manifests.

Wiki snapshots and other held-out pages in the runbook belong in the private repository and can wait. All 15 shared FHIR files, the three public OpenMRS wiki input pages, and the full OpenELIS 3.3.0 schema dump are collected and registered. The OpenMRS wiki snapshots and their API sidecars are recorded as CC-BY-4.0 under OpenMRS's published policy for original website content; the captured page bodies show no alternate licence notice, and referenced attachments are not included. The OpenELIS schema is recorded as MPL-2.0 from the pinned 3.3.0 project licence.

**Ready when:** each included public source has a registered ID, source URI, revision, role, kind, coverage, and resolved licence. Phase 4 is complete in this workspace.

## Phase 5 — Normalize and validate the corpus

Run extraction to produce `corpus/domains/healthcare/input/` and `corpus/domains/healthcare/index-manifest.csv`. The runbook specifies the allowed transformations: split selected OpenELIS manual parts, filter OpenMRS Liquibase changeSets to the chosen lab tables, convert HTML to Markdown, and copy other content unchanged. The Phase 7 builder now orchestrates this step from the healthcare YAML catalogue.

Run `check_corpus.py`. Decide every partner-system mention, label versions and page status, and update the relevant public selection record. For the full OpenELIS schema, identify lab-loop-relevant tables for analysis without filtering the retained source dump. Decide whether the O3 Lab App and optional configuration schemas are in scope. Keep version relations in the extraction script aligned with the selection records.

**Ready when:** checks 1–3 and 5 pass, every partner mention has a decision, no licence remains `CHECK`, and scope choices are logged.

## Phase 6 — Generate and validate the corpus model

Use `metamodel/core.ecore` and its `nsURI` (`http://fame/core/2.0`) to generate `corpus/domains/healthcare/corpus-poc-v1.xmi` from `corpus/domains/healthcare/index-manifest.csv`. Validate the root and every `SourceArtefact` against that Ecore. Generate and validate held-out XMI only when the private repository work resumes; its `sourceCode` kind requires the evaluation-only metamodel extension.

Spot-check citations and locators against both the upstream sources and normalized files, using headings, Liquibase changeSet IDs, JSON pointers, or line ranges only for unchanged content as specified by R6.

**Ready when:** the input corpus model loads with the project metamodel, all artefact IDs and version links match `index-manifest.csv`, and locator spot checks resolve correctly. The input XMI has been generated and structurally validated; locator spot checks remain to be done alongside correspondence work.

## Phase 7 — Automate a domain-aware corpus build and hand it to the framework

Create a YAML source catalogue with a top-level `domain` and per-artefact fields for ID, system, role, kind, coverage, source URI, pinned revision, licence, expected hash, and normalization rule. Start with `healthcare`; adding `library` should mean adding another domain catalogue and its artefacts, not changing healthcare-specific build code. Human selection and licensing decisions must be explicit in the catalogue or selection records; the builder must stop when required decisions are unresolved.

The framework selects the domain. Keep each domain's catalogue, raw files, normalized files, and index manifest separate; the framework points at the selected domain's index manifest and input directory. A combined manifest can be generated only when a multi-domain framework run needs one. The current core Ecore 2.0 therefore needs no `domain` feature for this setup: each generated XMI represents the selected domain's artefacts.

```text
corpus/
  catalog/
    healthcare.yaml
    library.yaml
  domains/
    healthcare/
      manifest.csv
      index-manifest.csv
      input-raw/<system>/
      input/<system>/
    library/                    created when its catalogue has artefacts
      manifest.csv
      index-manifest.csv
      input-raw/<system>/
      input/<system>/
  manifest.csv                 aggregate provenance register
  heldout/                     private/local evaluation material; never indexed
```

`tools/build_corpus.py` reads the YAML catalogue, verifies or fetches pinned Git snapshots, checks local/manual snapshots against recorded hashes, writes the domain and aggregate manifests, normalises inputs, checks the corpus, and generates and validates domain XMI. Run one selected domain with `python3 tools/build_corpus.py corpus --domain healthcare`; use `--no-fetch` to rebuild from already-present raw files. The planned library catalogue is an empty template until its artefacts and scope are selected. OpenELIS schema dumps and other manual downloads still need to be captured and hash-pinned in the catalogue before a build can reproduce them.

Keep chunking, embeddings, and retrieval-index construction in the FAME pipeline repository. Add this repository to the framework as a Git submodule pinned to a reviewed corpus tag or commit. Have the framework's domain setting select `corpus/domains/<domain>/index-manifest.csv` and normalized files under `corpus/domains/<domain>/input/`. Verify that its existing chunking preserves artefact IDs and locators and cannot read held-out content.

For correspondence construction, use a stage-specific evidence allowlist. The system-model stage reads system-scoped material; the correspondence stage may additionally read cross-cutting and normative evidence. Keep the selected correspondence evidence and its manifest separate from the system-model input list. See `docs/CORRESPONDENCE_EVIDENCE.md` for evidence types and provenance rules. Do not expose any source reserved for held-out evaluation to construction.

**Ready when:** the healthcare build is reproducible from its catalogue, a second domain can be added without healthcare-specific code changes, and the framework consumes a pinned corpus revision with provenance intact.

## Phase 8 — Curate OpenMRS–OpenELIS correspondence evidence and align LOINC

This phase prepares evidence for the correspondence-model stage after the two system models are frozen. Pair-specific evidence must be accessible to correspondence construction only. Any material reserved as an evaluation answer key remains private and is not used as construction input.

**Progress:** the scope and target versions are recorded; candidate sources are reviewed; the correspondence-stage directory, empty source manifest, and LOINC 2.83 alignment templates are prepared; and `ArtefactKind.terminology` is added. External snapshots, live deployment catalogue exports, the scoped LOINC subset, reviewer-adjudicated matches, and framework-side stage access are still outstanding.

### 8.1 Confirm the correspondence task

- Use the frozen target versions, workflow boundary, and open correspondence questions in `docs/selection/correspondence-openmrs-openelis.md`. The selected case is OpenMRS O3 on an OpenMRS 3.x deployment, with FHIR2 2.2.0 and Lab on FHIR 1.5.3 as target module versions, OpenELIS Global 3.3.0, and FHIR R4 4.0.1. The corpus's `openmrs-core` 2.6.17 ref is a source pin, not proof of an assembled runtime combination; capture the exact deployed platform and modules before collecting runtime evidence.
- Treat the shared FHIR server and OpenHIM as mediation context for this first case, not as additional system models. Claims must describe the FHIR-mediated exchange accurately; do not imply direct system-to-system calls.
- Separate development evidence from evaluation evidence. A source used to construct a correspondence cannot independently serve as the held-out answer key for that same correspondence.

### 8.2 Select and capture correspondence-stage documents

The reviewed source decisions and current capture limits are recorded in `docs/selection/correspondence-source-review.md`. Capture only sources whose reuse basis is recorded, pin an immutable version, and preserve attribution.

| Candidate source | Use in correspondence construction | Caution |
|---|---|---|
| [DIGI's current OpenMRS–OpenELIS integration guide](https://uwdigi.atlassian.net/wiki/spaces/oeg/pages/1777467400) | Primary pair-specific evidence for workflow, Task lifecycle, shared FHIR server, identifiers, and LOINC matching | URL-only pending a clear reuse basis and immutable Confluence page version |
| OpenMRS [Integration with LIS: Implementer's Guide](https://openmrs.atlassian.net/wiki/spaces/docs/pages/587038729/Integration%2Bwith%2BLIS%2BImplementer%2Bs%2BGuide) | General minimum dataset, catalogue crosswalk, and identifier guidance | Selected for capture; CC BY 4.0 is the OpenMRS website default, subject to checking the exact page for exceptions |
| OpenELIS Global [FHIR Implementation Guide](https://digi-uw.github.io/openelis-global2-fhir-ig/en/index.html) | OpenELIS profiles, identifiers, and mappings to OpenELIS concepts | Selected for scoped capture from its source repository; retain CC0, HL7, and terminology notices and record the development-commit mismatch |
| DIGI [Example FHIR Resources by Step](https://uwdigi.atlassian.net/wiki/spaces/oeg/pages/1829863430/OpenMRS%2BOpenELIS%2BExample%2BFHIR%2BResources%2Bby%2BStep) | Concrete Task, ServiceRequest, Patient, and result examples | URL-only pending reuse terms, exact page version, and synthetic-data review |

The 2020 [iSantéPlus tutorial](https://openmrs.atlassian.net/wiki/spaces/docs/pages/26937659/OpenMRS-OpenELIS%2BLab%2BCommunication%2BTutorial) is historical context only; it does not describe the current version combination and is not current implementation evidence.

For each captured artefact, record the exact page version or commit, URI, licence, retrieval date, byte count, SHA-256, normalization rule, source group, and stable section/profile locator. Use `workflowDoc` for prose guides and `profile` for FHIR profiles. Apply `crossCutting` coverage to pair-specific exchange material. Classify OpenELIS-only profile content by its actual subject rather than by the guide's title. Keep this evidence in a correspondence-stage manifest, not the system-model `index-manifest.csv`.

The source workspace had no network access during this step, so the external sources remain uncaptured and must not yet be treated as local evidence. Do not use web-search extracts as source snapshots or hashes.

### 8.3 Capture the local catalogues without patient data

- Follow `docs/selection/correspondence-catalogue-capture.md` and review its read-only queries against the deployed schema before running them.
- From the pinned OpenMRS deployment, export the configured in-scope orderable concepts and panels with stable concept UUIDs, names, classes, active status, existing mappings, and panel membership.
- From the pinned OpenELIS deployment, export in-scope orderable tests and panels with stable IDs, names, active status, existing terminology mappings, sample/specimen requirements, and panel membership.
- Record the software versions, module versions, export method, and hashes for both snapshots. Exclude patient records and patient identifiers; this is terminology/catalogue metadata only.
- Keep the exact local mapping values as observed. Do not fill missing codes by guessing from similar names.

The current public corpus documents the mapping mechanisms, including OpenELIS's legacy `panel.loinc` field and the newer mapping store, but it does not contain a complete live OpenMRS orderable catalogue or OpenELIS test/panel catalogue. Consequently, it does not yet establish the exact code pair for each local test. Schema snapshots can guide query design but cannot substitute for deployment exports.

### 8.4 Align the scoped catalogue to LOINC

- Follow `docs/selection/correspondence-loinc-alignment.md`. The initial reference is official LOINC 2.83 (2026-08-19); retain its licence notice and package/file hashes. Include only reviewed codes relevant to the selected tests, panels, and results rather than the entire LOINC package.
- For each OpenMRS concept and OpenELIS test or panel, record existing LOINC mappings independently before comparing the two systems.
- Use the header-only templates in `docs/templates/loinc-system-alignment.csv` and `docs/templates/loinc-pair-review.csv`; do not fill missing local values from names or assumed equivalence.
- Match codes only where source mappings or qualified human review support the match. Review component, property, timing, specimen/system, scale, method, and panel composition when names or codes appear ambiguous.
- Preserve distinct cases: exact shared code, one panel to several tests, one code matching multiple OpenELIS tests, missing code, conflicting code, and specimen-dependent ambiguity. Do not collapse all of these into `sameAs`.
- Have a domain/laboratory reviewer adjudicate proposed additions or conflicts. Record reviewer, rationale, evidence IDs, and decision status. Leave unresolved rows unresolved.
- Keep the resulting crosswalk separate from the model prompt if it is the reference answer set. If the framework is intended to consume an existing operational crosswalk as evidence, document that choice and reserve an independent set for evaluation.

The OpenMRS–OpenELIS guide requires matching LOINC codes for orderable tests and panels, and the OpenELIS FHIR profile uses the incoming LOINC-coded `ServiceRequest` to select an OpenELIS test or panel. This makes a scoped LOINC subset relevant to correspondences, but the LOINC table alone does not prove that two local concepts are equivalent.

### 8.5 Register, build, and verify the stage-specific evidence

- Use the separate correspondence-stage manifest, extractor, checker, and XMI path under `corpus/domains/healthcare/correspondence/openmrs-openelis/`. `ArtefactKind.terminology` is now value 8; existing values are preserved. Validate the literal in generated XMI before registering the scoped LOINC artefact.
- Store pair-specific evidence under `corpus/domains/healthcare/correspondence/openmrs-openelis/`; keep shared normative material under the existing shared area. Generate a separate correspondence evidence index and XMI or another typed model input as required by the framework contract.
- Configure the framework so system-model prompts read system-scoped inputs, while correspondence prompts can additionally read the approved `crossCutting` evidence and selected `normative` evidence. Preserve artefact IDs and locators in every retrieved chunk and output warrant.
- Group duplicate or dependent sources so the same guide, example bundle, and derived code do not count as independent corroboration.
- Validate every quoted warrant against its source, verify all LOINC IDs and display names, report missing or ambiguous mappings, and confirm the framework's held-out evaluation allowlist is inaccessible to construction. The framework repository must enforce which stage can read each corpus path; this corpus repository's directory split does not by itself enforce framework access.

**Ready when:** the correspondence task, source-selection rules, patient-free export procedures, LOINC review method, and separate stage-specific corpus path are documented. The remaining evidence capture and framework integration move to Phase 9.

## Phase 9 — Complete and validate correspondence evidence

This is the execution phase for the OpenMRS–OpenELIS correspondence evidence plan in Phase 8. It depends on access to the selected deployments and approved source snapshots. Do not claim deployment-specific correspondences until the catalogue exports and evidence review are complete.

### 9.1 Confirm the actual deployment baseline

- Follow `docs/selection/correspondence-deployment-baseline.md` and record the observed versions separately from selected target versions.
- Record the exact OpenMRS platform, O3 frontend/application, FHIR2 module, and Lab on FHIR module versions from the deployment used in the experiment.
- Record the exact OpenELIS Global release and database migration state.
- Pin image digests or source commits where available. A moving `qa`, `demo`, or `develop` image tag is not a reproducible version pin.
- If the intended OpenMRS lab module or catalogue configuration is absent, install/configure it or document that this deployment cannot represent the selected case. Do not silently substitute the repo's source pins for runtime versions.

### 9.2 Capture approved integration evidence

- Capture the OpenMRS LIS implementer guide and scoped OpenELIS FHIR Implementation Guide with immutable versions, attribution/licence records, retrieval dates, byte counts, hashes, and stable section/profile locators.
- Capture the pair-specific DIGI guide and example FHIR messages only if their reuse basis is established. Otherwise keep a URL-only reference and rely on sources whose reuse terms are clear.
- Use synthetic exchange examples only. Exclude real patients, patient identifiers, credentials, and production payloads.
- Store approved files under `corpus/domains/healthcare/correspondence/openmrs-openelis/input-raw/` and register them only in that stage's `manifest.csv`.

### 9.3 Export and review local catalogues

- Run the queries documented in `docs/selection/correspondence-catalogue-capture.md` against read-only accounts on the pinned deployments; the SQL scripts also wrap their reads in read-only transactions.
- Record the O3 `orderTypes` array shown in Implementer Tools and check the runtime JSON configuration source if available. `orderableConceptSets` is nested inside each array item, so the observed `orderTypes: []` has no nested set values to display. Export the backend order-type/class mapping and active mapped concepts from OpenMRS, plus panel membership; distinguish backend orderability from frontend sets configured in O3.
- Export OpenELIS orderable tests, panels, membership, existing code mappings, and relevant sample-type constraints. If `panel_terminology_mapping` exists, inspect its live schema and export its actual mappings.
- Export only catalogue metadata. Review the files for patient identifiers or other runtime records before placing them in the repository. Record deployment versions, query revision, export date, output bytes, and SHA-256.
- Register the reviewed files as separate correspondence-stage inputs. Do not put them in the system-model manifest.

### 9.4 Curate and adjudicate the LOINC alignment

- Obtain official LOINC 2.83 and retain its licence notice and package checksum. Create a scoped subset only from codes actually needed for the captured catalogues and reviewed candidate matches.
- Record each OpenMRS and OpenELIS existing LOINC mapping independently before comparing the systems. Preserve the local IDs, code values, display names, panel structure, specimen constraints, and evidence locators.
- Have a qualified laboratory/domain reviewer assess proposed mappings, conflicts, and specimen-dependent or panel-level ambiguity. Record reviewer, rationale, date, source IDs, and status. Leave unsupported mappings unresolved.
- Keep an adjudicated crosswalk separate from correspondence prompt inputs whenever it is the evaluation answer key. The development prompt may use only evidence explicitly approved for construction.

### 9.5 Build and verify stage-specific inputs

- Use the separate manifest, normalized input directory, checker, and XMI path under `corpus/domains/healthcare/correspondence/openmrs-openelis/`. Include scoped LOINC material as `kind=terminology` only when its licence, subset, hash, and provenance are recorded.
- Verify every evidence ID, locator, version, hash, source group, and mapping display name. Report unresolved or contradictory cases rather than resolving them by name similarity.
- In the FAME framework repository, configure system-model prompts to exclude this correspondence directory. Allow correspondence prompts to read the trusted system models and only the approved `crossCutting`/`normative` evidence. Keep held-out evaluation paths inaccessible.
- Run corpus and XMI validation with the project dependencies installed, then verify framework retrieval preserves artefact IDs and locators and obeys the stage allowlists.

**Current progress:** the captured guide/profile stage has 9 manifest rows; extraction and the correspondence checker pass; and `openmrs-openelis-correspondence.xmi` validates against `metamodel/core.ecore` with all 9 artefact IDs matching the index manifest. Live catalogue and scoped LOINC inputs are deferred, so they are absent from this partial build. The framework-side stage-access/retrieval check remains to be run.

**Ready when:** actual deployment versions are pinned; approved integration evidence and patient-free catalogue exports are separately manifested and hashed; the scoped LOINC alignment has reviewed and unresolved states recorded; generated correspondence XMI validates; and framework checks demonstrate that correspondence evidence is limited to correspondence prompts and held-out data remains inaccessible to construction.

## Phase 10 — Freeze and release the development corpus

Commit the public corpus without `corpus/_sources/` or private evaluation files, run CI, protect `main`, and freeze the version as `corpus-poc-v1`. Publish the public GitHub release, register its Zenodo DOI in the citation metadata and README, and preserve the exact released files. Prepare and archive the evaluation corpus separately in the private workspace.

**Ready when:** CI passes, the public corpus version is immutable, and the public DOI is recorded. The private evaluation deposit is managed separately and does not block this public release.

## Automation boundary

Pinned downloads, hashes, manifest generation, deterministic normalization, corpus checks, XMI generation, and XMI validation can run as scripts. A single build command can orchestrate these steps and report failures. Sources that require a live service or a database can also be scripted when access and credentials are available; for example, the OpenELIS schema dump can be wrapped around a version-pinned Docker Compose database. The YAML catalogue describes configured decisions; it does not invent selection rationale or resolve licence exceptions.

Human decisions remain necessary for selecting artefacts, deciding scope, documenting inclusion and exclusion rationales, resolving licence exceptions, judging partner-system mentions, and reviewing whether extracted evidence supports a correspondence. Automation can flag these items and enforce that decisions are recorded, but cannot supply research justification on its own.

## Deferred evaluation phases

After the prototype is frozen, a separate private evaluation process can seal and later use its reserved corpus. These steps remain outside the current public build scope.
