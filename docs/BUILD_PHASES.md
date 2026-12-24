# FAME-Corpus build phases

This roadmap combines the repository setup guide with the source-selection and preparation runbook. It describes the public development corpus. Work involving `fame-corpus-closed` is called out as a dependency and can be deferred, but a complete reproducible release needs that private side in place.

## Phase 1 — Repository foundation

Add the public README, citation metadata, MIT licence, ignore and attributes files, GitHub workflow, pull request template, Python requirements, runbook and selection log.

**Ready when:** the account and ORCID are filled into `CITATION.cff`, the runbook is present, the licence and repository metadata are settled, and the starter files are committed. The core metamodel `nsURI` is required later for XMI generation, not for this setup phase.

## Phase 2 — Build tools and local prerequisites

Add the current scripts from Appendix B of `FAME-Corpus-Repository-Guide.md` to `tools/`. Install Git, Python with `lxml`, and Pandoc. Install Docker for the OpenELIS database snapshot. Keep the scripts from Appendix A of `docs/RUNBOOK.md` as historical reference only; the repository guide says its versions supersede them.

**Ready when:** all scripts are present and the local prerequisites needed for each source are available.

## Phase 3 — Pin and fetch the GitHub development sources

Run the pinned fetch from the repository guide. Its baseline output is 138 fetched files: 35 input files, 102 held-out files, and one input metadata file. The runbook explains the source pins, file inventory, and why the selected files describe the lab order-to-result workflow.

The fetch writes held-out material under `corpus/heldout/`, which is ignored by the public repository and belongs to `fame-corpus-closed`. Since that repository is deferred, do not push or stage this directory in the public repository. A full combined fetch and release is gated on a private destination being available.

**Ready when:** all pinned paths resolve, expected hashes are recorded, and public versus private files are separated.

## Phase 4 — Add manually retrieved public inputs

Follow `docs/RUNBOOK.md` for the 15-file FHIR R4 slice, the three OpenMRS input wiki snapshots, and the full OpenELIS 3.3.0 schema-only dump. Use `docs/selection/` to document why each artefact is included and which alternatives were excluded, deferred, or remain undecided. Register each file with `register_manual.py`, record its source revision and licence, and retain the complete OpenELIS schema dump.

Wiki snapshots and other held-out pages in the runbook belong in the private repository and can wait. All 15 shared FHIR files, the three public OpenMRS wiki input pages, and the full OpenELIS 3.3.0 schema dump are collected and registered. The OpenMRS wiki snapshots and their API sidecars are recorded as CC-BY-4.0 under OpenMRS's published policy for original website content; the captured page bodies show no alternate licence notice, and referenced attachments are not included. The OpenELIS schema is recorded as MPL-2.0 from the pinned 3.3.0 project licence.

**Ready when:** each included public source has a registered ID, source URI, revision, role, kind, coverage, and resolved licence. Phase 4 is complete in this workspace.

## Phase 5 — Normalize and validate the corpus

Run extraction to produce `corpus/input/` and `corpus/index-manifest.csv`. The runbook specifies the allowed transformations: split selected OpenELIS manual parts, filter OpenMRS Liquibase changeSets to the chosen lab tables, convert HTML to Markdown, and copy other content unchanged.

Run `check_corpus.py`. Decide every partner-system mention, label versions and page status, and update `docs/SELECTION_LOG.md`. For the full OpenELIS schema, identify lab-loop-relevant tables for analysis without filtering the retained source dump. Decide whether the O3 Lab App and optional configuration schemas are in scope. Keep version relations in the extraction script aligned with the selection log.

**Ready when:** checks 1–3 and 5 pass, every partner mention has a decision, no licence remains `CHECK`, and scope choices are logged.

## Phase 6 — Generate and validate the corpus model

Use `metamodel/core.ecore` and its `nsURI` (`http://fame/core/2.0`) to generate `corpus-poc-v1.xmi` from `index-manifest.csv`. Validate the root and every `SourceArtefact` against that Ecore. Generate and validate held-out XMI only when the private repository work resumes; its `sourceCode` kind requires the evaluation-only metamodel extension.

Spot-check citations and locators against both the upstream sources and normalized files, using headings, Liquibase changeSet IDs, JSON pointers, or line ranges only for unchanged content as specified by R6.

**Ready when:** the input corpus model loads with the project metamodel, all artefact IDs and version links match `index-manifest.csv`, and locator spot checks resolve correctly. The input XMI has been generated and structurally validated; locator spot checks remain to be done alongside correspondence work.

## Phase 7 — Build and inspect the FAME retrieval index

Build the index only from `corpus/index-manifest.csv`. Chunk each file by its structure and retain its artefact ID and stable locator. Skip FHIR JSON narrative text as specified in the runbook. Check that every index row has the expected source chunks and that no held-out path or content is included.

**Ready when:** chunk counts are reconciled, every chunk has provenance and a stable locator, and no private artefact is readable by the pipeline.

## Phase 8 — Freeze and release the development corpus

Commit the public corpus without `corpus/_sources/` or tracked `corpus/heldout/` content, run CI, protect `main`, and freeze the version as `corpus-poc-v1`. The complete guide’s release procedure also requires the private held-out corpus to be committed and archived separately. Publish the public GitHub release, register its Zenodo DOI in the citation metadata and README, and preserve the exact released files.

**Ready when:** CI passes, the corpus version is immutable, the public DOI is recorded, and the held-out deposit is safely sealed in the private repository. Until the private repository is established, this phase is not a complete release.

## Deferred evaluation phases

After the prototype is frozen, the repository guide covers sealing and promoting OpenEMR and the v2-to-FHIR maps. The runbook additionally keeps NILAR closed until evaluation. These steps remain out of the current public build scope.
