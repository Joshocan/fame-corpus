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

Run extraction to produce `corpus/domains/healthcare/input/` and `corpus/domains/healthcare/index-manifest.csv`. The runbook specifies the allowed transformations: split selected OpenELIS manual parts, filter OpenMRS Liquibase changeSets to the chosen lab tables, convert HTML to Markdown, and copy other content unchanged. The Phase 7 builder now orchestrates this step from the healthcare YAML catalogue.

Run `check_corpus.py`. Decide every partner-system mention, label versions and page status, and update `docs/SELECTION_LOG.md`. For the full OpenELIS schema, identify lab-loop-relevant tables for analysis without filtering the retained source dump. Decide whether the O3 Lab App and optional configuration schemas are in scope. Keep version relations in the extraction script aligned with the selection log.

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

**Ready when:** the healthcare build is reproducible from its catalogue, a second domain can be added without healthcare-specific code changes, and the framework consumes a pinned corpus revision with provenance intact.

## Phase 8 — Freeze and release the development corpus

Commit the public corpus without `corpus/_sources/` or tracked `corpus/heldout/` content, run CI, protect `main`, and freeze the version as `corpus-poc-v1`. The complete guide’s release procedure also requires the private held-out corpus to be committed and archived separately. Publish the public GitHub release, register its Zenodo DOI in the citation metadata and README, and preserve the exact released files.

**Ready when:** CI passes, the corpus version is immutable, the public DOI is recorded, and the held-out deposit is safely sealed in the private repository. Until the private repository is established, this phase is not a complete release.

## Automation boundary

Pinned downloads, hashes, manifest generation, deterministic normalization, corpus checks, XMI generation, and XMI validation can run as scripts. A single build command can orchestrate these steps and report failures. Sources that require a live service or a database can also be scripted when access and credentials are available; for example, the OpenELIS schema dump can be wrapped around a version-pinned Docker Compose database. The YAML catalogue describes configured decisions; it does not invent selection rationale or resolve licence exceptions.

Human decisions remain necessary for selecting artefacts, deciding scope, documenting inclusion and exclusion rationales, resolving licence exceptions, judging partner-system mentions, and reviewing whether extracted evidence supports a correspondence. Automation can flag these items and enforce that decisions are recorded, but cannot supply research justification on its own.

## Deferred evaluation phases

After the prototype is frozen, the repository guide covers sealing and promoting OpenEMR and the v2-to-FHIR maps. The runbook additionally keeps NILAR closed until evaluation. These steps remain out of the current public build scope.
