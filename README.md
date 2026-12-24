# FAME corpus

Versioned, provenance-tracked artefacts for trustworthy model construction under uncertainty (the FAME framework, PhD project at Western Norway University of Applied Sciences).

The planned corpus covers the **laboratory order-to-result workflow** in two open-source health information systems: **OpenMRS** (electronic health record) and **OpenELIS Global** (laboratory information system). It is intended to be the development corpus of the proof of concept. A third system, OpenEMR, is planned for a separate evaluation version once the prototype is frozen.

> **Build status:** healthcare inputs are catalogued and checked in. The multi-domain build command is available; library remains an empty planned catalogue until that domain is scoped.

## Versions

| Version | Contents | Status | DOI |
|---|---|---|---|
| `corpus-poc-v1` | OpenMRS + OpenELIS (development) | planned | *added at release* |
| `corpus-eval-v1` | adds OpenEMR (evaluation) | after the prototype is frozen | |

Each GitHub release of this repository is intended to be archived on Zenodo with its own DOI. Cite the version you used.

## Layout

```
tools/          scripts that build and check the corpus
metamodel/      core.ecore used to validate the public corpus XMI
docs/           RUNBOOK.md (selection and preparation), SELECTION_LOG.md (decision history),
                BUILD_PHASES.md, selection/ (per-corpus inclusion and exclusion rationale)
corpus/
  catalog/<domain>.yaml                 selected artefacts, pinned sources and build rules
  manifest.csv                          aggregate provenance register, including held-out hashes
  domains/<domain>/manifest.csv         domain source register
  domains/<domain>/index-manifest.csv   allowlist of files the pipeline may read
  domains/<domain>/corpus-poc-v1.xmi    domain corpus as an EMF model
  domains/<domain>/input-raw/<system>/  source snapshots
  domains/<domain>/input/<system>/      normalised pipeline inputs
  domains/<domain>/input-meta/          curation metadata, not pipeline input
  licences/             each upstream repository's licence file
NOTICE.md       origin and licence of every third-party file
```

## Rebuild

Rebuild the configured healthcare corpus from snapshots already present locally:

```bash
pip install -r tools/requirements.txt  # and install pandoc
python3 tools/build_corpus.py corpus --domain healthcare --no-fetch
python3 tools/make_notice.py corpus NOTICE.md
```

Omit `--no-fetch` to fetch Git sources at the exact commits in the catalogue. Manual snapshots must be downloaded or dumped separately and match their catalogue hashes. The framework selects a domain using its per-domain `index-manifest.csv` and `input/` directory.

## Rules

1. **Input or held out is decided by subject.** Artefacts about one system or a shared standard are input. Artefacts about connecting systems (integration notes), and everything the answer key is built from, are held out.
2. **Format may change, content never.**
3. **Versions are pinned so that they run together**, not to the latest release.
4. **Every artefact records the version it describes and its status.** Old and new versions are both kept.
5. **Artefacts that are not independent share a source group.**
6. **Citations resolve in the original and in the corpus copy.** Each `uri` is a GitHub link at the exact commit, and locators survive format conversion.
7. **The pipeline reads only what `index-manifest.csv` lists.**
8. **Every quotation is checked** against the cited section.

Details are in `docs/RUNBOOK.md`.

## What is not here

Held-out artefacts, the evaluation corpus and the reference correspondences are planned for a separate, closed repository until the evaluation paper is submitted. The manifest is intended to list held-out files by name, upstream link and sha256 hash so what was held out is fixed and verifiable from the first release.

## Licences

Tools and documentation written for this repository: MIT (see `LICENSE`). Third-party files keep their source licences: OpenMRS software and OpenELIS source artefacts use MPL-2.0; the three original OpenMRS wiki pages and their API sidecars use CC-BY-4.0 under the community policy; other files retain the licences recorded in `corpus/manifest.csv` and `corpus/licences/`.

## Contact

Joshua Tetteh Ocansey, Western Norway University of Applied Sciences.
