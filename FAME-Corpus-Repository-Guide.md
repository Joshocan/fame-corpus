# Creating the fame-corpus repositories

How to set up, build, release and maintain the FAME corpus on GitHub, with every file and script you need.

Prepared 22 December 2026. The companion document `FAME-PoC-Corpus-Runbook.md` explains *which* artefacts are selected and why. This guide explains *where they live and how to run it*. The scripts here supersede the versions in the runbook's Appendix A.

**What was tested.** The whole setup was run end to end, with two local Git remotes standing in for the GitHub repositories:
- creating both repositories, nesting the closed one, building the corpus and committing;
- the CI checks on a fresh clone without access to the closed repository, including a tampered file, which fails as it should;
- fetching and sealing the evaluation corpus, which stays sealed when the corpus is rebuilt;
- promoting it in a dry run.

The XMI files were loaded with pyecore against an Ecore that mirrors your core metamodel figure.

**What was not tested:** your GitHub account, a real GitHub Actions run, Zenodo, and the steps that need hosts unreachable from the test environment (the FHIR package, the Atlassian wikis, Docker Hub). Those steps are marked as such.

---

## 1. Overview

### Two repositories

| | `fame-corpus` | `fame-corpus-closed` |
|---|---|---|
| Visibility | Public | Private until Paper IV is submitted |
| Contents | Input artefacts (raw and normalised), manifests, corpus model, scripts, docs, upstream licences | Held-out artefacts, held-out corpus model, reference correspondences, sealed evaluation corpus |
| Read by the pipeline | Only `corpus/index-manifest.csv` and what it lists | Never |
| Archived as | One Zenodo DOI per GitHub release (automatic) | Restricted Zenodo upload per release (manual) |

Zenodo's GitHub integration works only for public repositories, so the closed repository is archived by hand.

### How they fit together

The closed repository is cloned **inside** the public one, at `corpus/heldout/`. The public repository ignores that folder. The scripts see one corpus directory, while Git keeps the two parts apart.

```
fame-corpus/                        ← public repository
└── corpus/
    ├── input-raw/ input/ ...       ← tracked in fame-corpus
    └── heldout/                    ← a separate clone of fame-corpus-closed (ignored by fame-corpus)
```

### Life cycle

| Phase | When | What happens | Release |
|---|---|---|---|
| A. Development corpus | Now | OpenMRS + OpenELIS built; held-out files in the closed repository | `corpus-poc-v1` |
| B. Evaluation sealed | Now | OpenEMR and the v2-to-FHIR maps fetched into the closed repository, unread; their names and hashes appear in the public manifest | `corpus-poc-v1` (or a patch release) |
| C. Evaluation opened | After the prototype is frozen | OpenEMR input promoted to the public corpus | `corpus-eval-v1`, cited by Paper IV |
| D. Answer key released | After Paper IV is submitted | Closed repository made public, or its Zenodo record opened | |

---

## 2. Prerequisites

- **git** 2.35 or newer (for `sparse-checkout --no-cone`).
- **Python** 3.8 or newer with `lxml` (`pip install -r tools/requirements.txt`).
- **pandoc** 2 or newer.
- **GitHub CLI** (`gh`), optional; the web interface works too.
- **A Zenodo account** linked to GitHub (log in to Zenodo with GitHub). Try it first on sandbox.zenodo.org: a published Zenodo record cannot be deleted.
- **Docker**, only for the OpenELIS schema dump (runbook Step 4).
- **The nsURI of your core metamodel**: the `nsURI` of the root EPackage in your core `.ecore` file.

Tested with git 2.43, Python 3.13, lxml 6.1 and pandoc 3.1.

---

## 3. Final layout

```
fame-corpus/                                PUBLIC
├── README.md                               what the corpus is, versions, rebuild, rules, citation
├── CITATION.cff                            citation metadata (GitHub and Zenodo read it)
├── LICENSE                                 MIT, for tools and docs written for this repository
├── NOTICE.md                               origin and licence of every third-party file (generated)
├── .gitignore                              ignores corpus/_sources/ and corpus/heldout/
├── .gitattributes                          no line-ending conversion in corpus/ (keeps hashes valid)
├── .github/
│   ├── workflows/check.yml                 CI: nothing held out is tracked; corpus checks; NOTICE up to date
│   └── pull_request_template.md            checklist, including the selection log
├── tools/
│   ├── fetch_corpus.py                     fetch at pinned commits (development, evaluation, promotion)
│   ├── register_manual.py                  register files fetched by hand
│   ├── extract_corpus.py                   normalise; write index-manifest.csv (the citation register)
│   ├── check_corpus.py                     leakage, integrity and citation checks
│   ├── make_corpus_xmi.py                  write the corpus as EMF XMI
│   ├── make_notice.py                      write NOTICE.md
│   └── requirements.txt
├── docs/
│   ├── RUNBOOK.md                          FAME-PoC-Corpus-Runbook.md
│   └── SELECTION_LOG.md                    every decision, one row each
└── corpus/
    ├── manifest.csv                        every file, held-out and sealed ones included (names, links, hashes)
    ├── index-manifest.csv                  what the pipeline may read, with citation fields
    ├── partner-mentions.csv                lines naming another system, with your decisions
    ├── corpus-poc-v1.xmi                   ArtefactCorpus for the input artefacts
    ├── input-raw/{openmrs,openelis,shared}/
    ├── input/{openmrs,openelis,shared}/
    ├── input-meta/openelis/
    ├── licences/                           each upstream repository's licence file
    ├── _sources/                           (ignored) sparse checkouts
    └── heldout/                            (ignored) ← clone of fame-corpus-closed

fame-corpus-closed/                         PRIVATE (cloned at fame-corpus/corpus/heldout/)
├── README.md
├── .gitattributes
├── OPENED.md                               created when the evaluation corpus is opened
├── corpus-poc-v1-heldout.xmi               ArtefactCorpus for the held-out artefacts
├── openmrs/ openelis/ bahmni/              held-out artefacts
├── reference/                              reference correspondences, codebook, expert labels, agreement
└── evaluation/                             sealed evaluation corpus
    ├── input-raw/openemr/                  becomes public input at promotion
    └── heldout/{openemr,shared}/           OpenEMR mapping code; v2-to-FHIR maps
```

---

## 4. Create the repositories

### Step 1. Create both repositories on GitHub

```bash
gh repo create <account>/fame-corpus --public \
  --description "FAME corpus: provenance-tracked OpenMRS and OpenELIS artefacts for trustworthy model construction"
gh repo create <account>/fame-corpus-closed --private \
  --description "FAME corpus, closed part: held-out artefacts, reference set, sealed evaluation corpus"
```

Without `gh`, use **New repository** on GitHub twice. Create both repositories **empty**, with no README, licence or .gitignore, because the files below provide them.

### Step 2. Clone them, the closed one inside the public one

```bash
git clone https://github.com/<account>/fame-corpus.git
cd fame-corpus
git checkout -b main
mkdir -p corpus
git clone https://github.com/<account>/fame-corpus-closed.git corpus/heldout
git -C corpus/heldout checkout -b main
```

### Step 3. Add the files

1. Create the template files from **Appendix A** at the paths shown there. In `CITATION.cff`, replace `<your-account>` and add your ORCID.
2. Save the six scripts from **Appendix B** in `tools/`.
3. Copy `FAME-PoC-Corpus-Runbook.md` to `docs/RUNBOOK.md`.
4. Put the closed repository's `README.md` and `.gitattributes` (Appendix A) into `corpus/heldout/`.

Check that the ignore rule works before you build anything:

```bash
git status --short          # corpus/heldout/ must NOT appear
```

### Step 4. Build the development corpus

```bash
pip install -r tools/requirements.txt
python3 tools/fetch_corpus.py corpus
python3 tools/extract_corpus.py corpus
python3 tools/check_corpus.py corpus
python3 tools/make_corpus_xmi.py corpus --nsuri <your core metamodel nsURI>
python3 tools/make_notice.py corpus NOTICE.md
```

Expected output, in about 15 seconds:

```
138 files: 102 heldout, 35 input, 1 input-meta. Manifest: corpus/manifest.csv
openelis   17 files  ~28,827 words
openmrs    21 files  ~28,548 words
RESULT: PASS (checks 1-3, 5)
corpus/corpus-poc-v1.xmi: 38 artefacts
corpus/heldout/corpus-poc-v1-heldout.xmi: 102 artefacts
NOTICE.md: 7 repositories, 36 files from GitHub, 0 fetched by hand
```

The fetch also copies each upstream repository's licence file into `corpus/licences/`.

### Step 5. Add the artefacts fetched by hand (not tested here)

Follow runbook Steps 2 to 4 for the FHIR R4 slice, the wiki snapshots and the OpenELIS schema dump. Each file is registered with:

```bash
python3 tools/register_manual.py corpus <id> <system> <role> <kind> <coverage> <file> \
                                 <uri> <revision> [describes-version] [notes]
```

| Argument | Values |
|---|---|
| role | `input`, `heldout`, `eval-input`, `eval-heldout` |
| coverage | `system`, `crossCutting`, `normative` (an input cannot be `crossCutting`) |
| file | Must already sit in its role's folder: `input-raw/<system>/`, `heldout/<system>/`, `heldout/evaluation/input-raw/<system>/` or `heldout/evaluation/heldout/<system>/` |

Then rerun `extract_corpus.py`, `check_corpus.py`, `make_corpus_xmi.py` and `make_notice.py`.

### Step 6. Review before the first commit

1. **`corpus/partner-mentions.csv`:** write a decision in the `decision` column of every row. The check keeps your decisions when it runs again.
2. **`corpus/manifest.csv`:** fill in every licence still marked `CHECK`. The fetch filled in the licences for GitHub files.
3. **`docs/SELECTION_LOG.md`:** add a row for each decision you made in Steps 5 and 6.
4. **Scope flags:** decide on the O3 Lab App and the optional configuration schemas (runbook Step 7).

### Step 7. Commit and push, closed repository first

The public manifest records the hashes of the held-out files. Commit the closed repository first, so those files are safely stored before their hashes go public.

```bash
# closed repository
cd corpus/heldout
git add -A
git commit -m "corpus-poc-v1: held-out set"
git push -u origin main
cd ../..

# public repository
git add -A
git status --short | grep -E 'corpus/(heldout|_sources)/' && echo "STOP: held-out or source files staged"
git commit -m "corpus-poc-v1: initial build"
git push -u origin main
```

### Step 8. Protect the main branch

On GitHub, open **fame-corpus → Settings → Branches** and add a rule for `main`:
- require a pull request before merging;
- require the status check `corpus-check` to pass.

The workflow in `.github/workflows/check.yml` runs on every push and pull request. It needs no access to the closed repository.

### Step 9. Release `corpus-poc-v1`

**Public repository:**
1. In Zenodo, open **Account → GitHub** and switch `fame-corpus` on.
2. In `CITATION.cff`, set `version: corpus-poc-v1` and `date-released` to today's date. Commit and push.
3. Create the release:
   ```bash
   gh release create corpus-poc-v1 --title "corpus-poc-v1" \
     --notes "Development corpus: OpenMRS 2.6.17 + OpenELIS 3.3.0, lab order-to-result workflow."
   ```
4. Zenodo archives the release and issues a DOI. Add the DOI to `README.md` (versions table) and `CITATION.cff`. That commit is included in the next release.

**Closed repository**, at the same moment:
```bash
git -C corpus/heldout tag corpus-poc-v1
git -C corpus/heldout push origin corpus-poc-v1
git -C corpus/heldout archive --format=zip -o fame-corpus-closed-corpus-poc-v1.zip corpus-poc-v1
```
Upload the zip to Zenodo as a **new upload with restricted access**, and record its DOI in the closed README. This time-stamps the held-out set without publishing it. Delete the local zip afterwards.

Zenodo's GitHub integration cannot reserve a DOI in advance, so make the release before you need the identifier, for example before submitting a paper.

---

## 5. Changing the corpus

Every change goes in through a pull request:

1. Create a branch, edit the `ARTEFACTS` list or the version relations (`SUPERSEDES`, `AMENDS` in `extract_corpus.py`), or register new files.
2. Rerun the five commands from Step 4.
3. Add a selection-log row.
4. Open the pull request. The template's checklist and the CI check must pass.

**After a release, nothing in that version changes.** A change produces a new version (`corpus-poc-v2`), with a new release, a new DOI, and new XMI files written with `--name corpus-poc-v2`.

---

## 6. The evaluation corpus (OpenEMR)

### 6.1 Seal it now

```bash
python3 tools/fetch_corpus.py corpus --evaluation
python3 tools/extract_corpus.py corpus
python3 tools/check_corpus.py corpus
```

Expected: `247 files: 97 eval-heldout, 12 eval-input, 102 heldout, 35 input, 1 input-meta`.

What changes where:

| Repository | Change |
|---|---|
| Closed | `evaluation/input-raw/openemr/` (12 files), `evaluation/heldout/openemr/` (6 files), `evaluation/heldout/shared/` (91 v2-to-FHIR map files) |
| Public | `corpus/manifest.csv` gains 109 rows with names, upstream links and hashes, plus 2 licence files. Nothing is added to `input/` or `index-manifest.csv`, so the pipeline sees nothing new |

Commit the closed repository, then the public one, as in Step 7. **Do not open the evaluation files.** The public manifest now proves which evaluation files were fixed, and when.

Later rebuilds without `--evaluation` keep these rows: the fetch reports them as kept.

The OpenEMR files sealed by this step:

| Ids | Role at promotion | Kind | What |
|---|---|---|---|
| OEMR-API-01 to 03 | input | apiDoc | `FHIR_README.md`, `API_README.md`, `swagger/openemr-api.yaml` |
| OEMR-SCH-01 to 07 | input | schema | `Documentation/EHI_Export/docs/tables/procedure_*.html` (order, order code, report, result, specimen, type, providers) |
| OEMR-MAN-01, 02 | input | manual | `Documentation/help_files/configure_orders_help.php`, `procedure_provider_help.php` |
| OEMR-HO-01, 02 | held out | sourceCode | `interface/orders/gen_hl7_order.inc.php`, `receive_hl7_results.inc.php` |
| OEMR-HO-03 to 06 | held out | sourceCode | FHIR services for ServiceRequest, DiagnosticReport, Specimen and laboratory Observation |
| V2F-HO-01, 02 | held out | mappingSpec, normative | HL7 v2-to-FHIR `mappings/segments/` and `mappings/messages/` at release 1.0.0 |

Pins: `openemr/openemr` at `v8_6_0` (GPL-3.0), `HL7/v2-to-fhir` at `1.0.0` (Apache-2.0).

If you snapshot OpenEMR wiki pages now, register them with role `eval-input` (or `eval-heldout`) and put them under `heldout/evaluation/...`. Promotion moves them too.

### 6.2 Open it after the prototype is frozen

1. **Freeze the prototype:** tag its repository (for example `fame-poc-frozen`) and push the tag.
2. **Record the opening:** create `OPENED.md` in the closed repository with the date, the prototype tag and who opened the files. Commit it.
3. **Promote:**
   ```bash
   python3 tools/fetch_corpus.py corpus --evaluation --promote
   python3 tools/extract_corpus.py corpus
   python3 tools/check_corpus.py corpus
   python3 tools/make_corpus_xmi.py corpus --nsuri <nsURI> --name corpus-eval-v1
   python3 tools/make_notice.py corpus NOTICE.md
   ```
   Expected: `247 files: 199 heldout, 47 input, 1 input-meta`, and the index gains `openemr 12 files`.
4. **Remove the sealed copies**, which promotion has replaced: `git -C corpus/heldout rm -r evaluation`. From now on, always run the fetch with `--evaluation --promote`.
5. **Decide two things, and log them:**
   - `swagger/openemr-api.yaml` is the whole OpenEMR API (about 28,000 words, two thirds of OpenEMR's input). Restrict it to the lab-related paths, as you did with the OpenELIS manual parts, or keep it whole.
   - Review `partner-mentions.csv` for the new OpenEMR rows.
6. **Release `corpus-eval-v1`** as in Step 9, both repositories. Paper IV cites this version.

How the OpenEMR files are converted:
- **Schema pages** (SchemaSpy exports) are converted to Markdown with the layout markup removed. Every column keeps its type, size, default and comment.
- **PHP help files** are copied unchanged, because their text sits inside PHP translation calls (`xlt(...)`) that a converter would drop.

### 6.3 After Paper IV is submitted

Make `fame-corpus-closed` public, or open its restricted Zenodo records. Then anyone can check the reference set against the hashes published since the first release.

---

## 7. Checks and troubleshooting

| Check | Where | Catches |
|---|---|---|
| Nothing under `corpus/heldout/` tracked | CI, Step 7 | A held-out file committed to the public repository |
| `check_corpus.py` checks 1 to 3 | CI, locally | Indexed held-out files; input identical to a held-out file; files changed, added or missing compared with the manifests |
| `check_corpus.py` check 5 | CI, locally | Missing citation fields; `crossCutting` input; split parts without a shared group; broken or circular `supersedes` and `amends` links |
| `check_corpus.py` check 4 | locally | Lines naming another system: decide each one (never fails) |
| `NOTICE.md` up to date | CI | A licence or source change without a regenerated notice |

| Problem | Cause and fix |
|---|---|
| `MISSING: <id> <repo>@<pin>:<path>` | The path does not exist at the pin. Check the pin and path, and log the change |
| Check 3 reports changed files after a fresh clone | Line endings were converted. `.gitattributes` prevents this; on Windows, also run `git config core.autocrlf false` before cloning |
| `corpus/heldout/` shows up in `git status` | `.gitignore` is missing or was edited. Restore it before committing |
| Zenodo does not list `fame-corpus-closed` | Expected: the integration only sees public repositories. Use the manual restricted upload |
| The held-out XMI file will not load in EMF | Add `sourceCode` (and `mappingSpec` from the evaluation on) to ArtefactKind as the evaluation-only extension |

---

## 8. Things only you can decide

- **The nsURI** of your core metamodel, and whether your Ecore names match the figure. If they differ, change the names at the top of `make_corpus_xmi.py`.
- **The licence for your own files.** The template uses MIT for tools and docs; choose another if HVL prefers one.
- **Wiki licences.** Bahmni's documentation is CC BY-SA 4.0. Check the OpenMRS, UW DIGI and OpenEMR wiki licences before their snapshots leave the closed repository. For a public dataset release, a short check with HVL's library or open-science service is worthwhile.
- **Your ORCID and the repository account** in `CITATION.cff`.
- **The OpenEMR API file's scope** at promotion (Section 6.2).

---

## Appendix A. Template files

### A.1 `fame-corpus/.gitignore`

```gitignore
# Sparse checkouts made by tools/fetch_corpus.py: regenerated on demand, never committed
corpus/_sources/
# The closed repository is cloned here; it must never be committed to the public repository
corpus/heldout/
# Python
__pycache__/
*.pyc
.venv/
```

### A.2 `fame-corpus/.gitattributes`

```text
# Keep every corpus file byte-for-byte: no line-ending conversion, or the sha256 hashes break
corpus/** -text
```

### A.3 `fame-corpus/tools/requirements.txt`

```text
lxml>=5
```

### A.4 `fame-corpus/.github/workflows/check.yml`

```yaml
name: corpus-check
on:
  push:
  pull_request:
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r tools/requirements.txt
      - name: No held-out file is tracked in the public repository
        run: |
          if git ls-files corpus/heldout | grep -q .; then
            echo "Held-out files are tracked in the public repository:"; git ls-files corpus/heldout; exit 1
          fi
      - name: Leakage, integrity and citation checks
        run: python3 tools/check_corpus.py corpus
      - name: NOTICE.md is up to date
        run: |
          python3 tools/make_notice.py corpus NOTICE.check.md
          diff -u NOTICE.md NOTICE.check.md
```

### A.5 `fame-corpus/.github/pull_request_template.md`

```markdown
## What changes

<!-- Which artefacts are added, removed or re-pinned, and why. -->

## Checklist

- [ ] I added an entry to `docs/SELECTION_LOG.md` for every selection decision in this pull request.
- [ ] I re-ran `fetch_corpus.py`, `extract_corpus.py`, `check_corpus.py`, `make_corpus_xmi.py` and `make_notice.py`, and committed their output.
- [ ] No held-out or evaluation file is part of this pull request.
- [ ] If this changes a frozen corpus version, it will be released as a new version (new tag, new DOI).
```

### A.6 `fame-corpus/CITATION.cff`

Validated against the Citation File Format 1.2.0 schema. Set `version`, `date-released`, the repository URL, your ORCID and, after the first release, the DOI.

```yaml
cff-version: 1.2.0
message: "If you use this corpus, please cite it using the metadata below."
type: dataset
title: "FAME corpus: OpenMRS and OpenELIS artefacts for trustworthy model construction under uncertainty"
version: corpus-poc-v1
date-released: 2027-01-15            # set to the release date
authors:
  - family-names: Ocansey
    given-names: Joshua Tetteh
    affiliation: Western Norway University of Applied Sciences
    # orcid: https://orcid.org/0000-0000-0000-0000
repository-code: "https://github.com/<your-account>/fame-corpus"
# doi: 10.5281/zenodo.XXXXXXX        # add after the first Zenodo release (concept DOI)
license:
  - MIT          # tools/ and documentation written for this repository
  - MPL-2.0      # OpenMRS and OpenELIS files (see NOTICE.md)
  - CC0-1.0      # FHIR R4 files (once added)
keywords:
  - model-driven engineering
  - semantic interoperability
  - provenance
  - OpenMRS
  - OpenELIS
  - FHIR
abstract: >-
  Versioned, provenance-tracked artefacts (API documentation, schemas, manuals, requirements) from
  OpenMRS and OpenELIS Global, selected for the lab order-to-result workflow and normalised for
  LLM-assisted model construction in the FAME framework. Every file is pinned to an upstream commit
  and identified by its sha256 hash. Held-out artefacts and reference correspondences are kept
  separately and listed in the manifest by name and hash only.
```

### A.7 `fame-corpus/LICENSE`

MIT for the files written for this repository. Third-party files keep their own licences.

```text
MIT License

Copyright (c) 2026 Joshua Tetteh Ocansey

This licence applies to the tools and documentation written for this repository
(tools/, docs/, README.md, the manifests and the corpus model files). Third-party files
under corpus/input-raw/, corpus/input/ and corpus/input-meta/ keep their own licences:
see NOTICE.md and corpus/licences/.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### A.8 `fame-corpus/README.md`

````markdown
# FAME corpus

Versioned, provenance-tracked artefacts for trustworthy model construction under uncertainty (the FAME framework, PhD project at Western Norway University of Applied Sciences).

The corpus covers the **laboratory order-to-result workflow** in two open-source health information systems: **OpenMRS** (electronic health record) and **OpenELIS Global** (laboratory information system). It is the development corpus of the proof of concept. A third system, OpenEMR, joins as a separate evaluation version once the prototype is frozen.

## Versions

| Version | Contents | Status | DOI |
|---|---|---|---|
| `corpus-poc-v1` | OpenMRS + OpenELIS (development) | current | *added at release* |
| `corpus-eval-v1` | adds OpenEMR (evaluation) | after the prototype is frozen | |

Each GitHub release of this repository is archived on Zenodo with its own DOI. Cite the version you used.

## Layout

```
tools/          scripts that build and check the corpus
docs/           RUNBOOK.md (selection and preparation), SELECTION_LOG.md (every decision)
corpus/
  manifest.csv          every file: upstream repository, pinned commit, sha256, licence, citation fields
  index-manifest.csv    every file the pipeline may read, with its citation fields
  corpus-poc-v1.xmi     the corpus as an EMF model (ArtefactCorpus, one SourceArtefact per file)
  input-raw/<system>/   upstream files, unchanged
  input/<system>/       the same files, converted in format only: what the pipeline reads
  input-meta/           metadata for people, not the pipeline
  licences/             each upstream repository's licence file
NOTICE.md       origin and licence of every third-party file
```

## Rebuild

```bash
pip install -r tools/requirements.txt            # and install pandoc
python3 tools/fetch_corpus.py corpus             # fetch at the pinned commits
python3 tools/extract_corpus.py corpus           # normalise and write the citation register
python3 tools/check_corpus.py corpus             # leakage, integrity and citation checks
python3 tools/make_corpus_xmi.py corpus --nsuri <core metamodel nsURI>
python3 tools/make_notice.py corpus NOTICE.md
```

Rebuilding gives the same files and hashes, because every source is pinned to a commit.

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

Held-out artefacts, the evaluation corpus and the reference correspondences are kept in a separate, closed repository until the evaluation paper is submitted. `corpus/manifest.csv` lists every held-out file by name, upstream link and sha256 hash, so what was held out is fixed and verifiable from the first release.

## Licences

Tools and documentation written for this repository: MIT (see `LICENSE`). Third-party files keep their own licences (MPL-2.0 for OpenMRS and OpenELIS; others as listed in `NOTICE.md`, with full texts in `corpus/licences/`).

## Contact

Joshua Tetteh Ocansey, Western Norway University of Applied Sciences.
````

### A.9 `fame-corpus/docs/SELECTION_LOG.md`

Pre-filled with the decisions made so far.

```markdown
# Selection log

Every decision about which artefacts enter the corpus, how they are classified, and how they are changed. One row per decision. Newest at the bottom.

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
| 2026-12-22 | Corpus split into a public repository (input) and a closed one (held out, reference set, evaluation corpus), cloned inside the public one at `corpus/heldout/` | all | The hold-out is enforced by Git, not by convention |
| 2026-12-22 | Evaluation corpus fetched and sealed: OpenEMR `v8_6_0`, HL7 v2-to-FHIR `1.0.0`; names and hashes published in the manifest, files kept closed | OEMR-*, V2F-* | Fixes what will be evaluated before the prototype is frozen |
| 2026-12-22 | OpenEMR schema pages converted without layout markup; PHP help files copied unchanged | OEMR-SCH-01 to 07, OEMR-MAN-01, 02 | Keeps every column and all help text (R2) |
| 2026-12-22 | Bahmni OpenElis licence recorded as AGPL-3.0-or-later | BAH-HO-01 | Read from its licence file |
| | OpenEMR OpenAPI file: whole or lab paths only: *to decide at promotion* | OEMR-API-03 | |
```

### A.10 `fame-corpus-closed/README.md`

````markdown
# FAME corpus: closed part

**Private repository.** It holds everything the FAME pipeline must not see. Keep it private until the evaluation paper (Paper IV) is submitted.

It is cloned into `corpus/heldout/` inside the public `fame-corpus` repository, which ignores that folder.

## Contents

```
<system>/                     held-out artefacts: mapping code, domain classes, integration notes, wiki snapshots
corpus-poc-v1-heldout.xmi     the held-out artefacts as an EMF model (cited only by the reference set)
reference/                    reference correspondences (XMI), codebook, both experts' labels, agreement
evaluation/                   evaluation corpus (OpenEMR, HL7 v2-to-FHIR maps): fetched and frozen
  input-raw/<system>/         becomes public input when the prototype is frozen
  heldout/<system>/           stays here
OPENED.md                     when the evaluation corpus was first opened, and by whom
```

## Rules

1. **Nothing here is ever indexed, used in a prompt or used as a few-shot example.**
2. **The evaluation corpus stays sealed until the prototype is frozen.** Freezing means tagging the prototype repository. Only after that tag exists may anyone read `evaluation/`. Record the date in `OPENED.md`.
3. **Every freeze is archived.** At each corpus release, upload this repository's state to Zenodo with restricted access. Zenodo's GitHub integration works only for public repositories, so this upload is manual. It time-stamps the held-out set and the reference set without publishing them.
4. **The reference set is the answer key.** It is built only from the files here, by two experts with a codebook, and frozen before the first evaluation run.
````

### A.11 `fame-corpus-closed/.gitattributes`

```text
# Keep every file byte-for-byte: no line-ending conversion, or the sha256 hashes break
* -text
```


---

## Appendix B. Scripts

All six were run in the two-repository simulation on 22 December 2026. `register_manual.py` and the promotion path were tested with a stand-in wiki page.

### B.1 `tools/fetch_corpus.py`

Fetch at pinned commits; `--evaluation` seals the evaluation corpus; `--promote` opens it.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Fetch the FAME corpus at pinned versions.

Usage:  python3 fetch_corpus.py <corpus-dir> [--evaluation] [--promote]

  (no flag)      development corpus: OpenMRS + OpenELIS (input and held out)
  --evaluation   also fetch the evaluation corpus (OpenEMR, HL7 v2-to-FHIR maps) into the closed
                 repository, under heldout/evaluation/. Nothing there is indexed.
  --promote      with --evaluation, after the prototype is frozen: OpenEMR input goes to input-raw/,
                 OpenEMR held-out files and the v2-to-FHIR maps go to heldout/. Moves files registered
                 by hand for the evaluation the same way.

Creates:
  <corpus-dir>/_sources/        sparse git checkouts (reproducibility only, never committed)
  <corpus-dir>/input-raw/       verbatim copies of INPUT artefacts             (public repository)
  <corpus-dir>/input-meta/      metadata for people, not the pipeline           (public repository)
  <corpus-dir>/licences/        each upstream repository's licence file         (public repository)
  <corpus-dir>/heldout/         verbatim copies of HELD-OUT artefacts           (closed repository)
  <corpus-dir>/manifest.csv     one row per file: commit, sha256, licence, citation fields
"""
import argparse, csv, hashlib, os, shutil, subprocess, sys, datetime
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
    # evaluation corpus (fetched only with --evaluation)
    "oemr":        ("openemr/openemr",                      "v8_6_0"),
    "v2fhir":      ("HL7/v2-to-fhir",                       "1.0.0"),
}
# SPDX licence of each repository, read from its licence file on 2026-12-22
LICENCES = {"omrs-core": "MPL-2.0", "omrs-fhir2": "MPL-2.0", "omrs-lof": "MPL-2.0", "omrs-rest": "MPL-2.0",
            "omrs-o3docs": "MPL-2.0", "omrs-chart": "MPL-2.0", "omrs-labapp": "MPL-2.0", "oe": "MPL-2.0",
            "oe-docs": "MPL-2.0", "bahmni-oe": "AGPL-3.0-or-later", "oemr": "GPL-3.0", "v2fhir": "Apache-2.0"}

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

# ---------------------------------------------------------------- evaluation corpus
# Fetched and frozen now, read only after the prototype is frozen. Roles:
#   eval-input   becomes input at promotion     eval-heldout   becomes heldout at promotion
OEMR_EHI = "Documentation/EHI_Export/docs/tables/"
OEMR_FHIR = "src/Services/FHIR/"
EVALUATION = [
    ("OEMR-API-01", "openemr", "eval-input", "apiDoc", "oemr", "FHIR_README.md", ""),
    ("OEMR-API-02", "openemr", "eval-input", "apiDoc", "oemr", "API_README.md", ""),
    ("OEMR-API-03", "openemr", "eval-input", "apiDoc", "oemr", "swagger/openemr-api.yaml", ""),
    ("OEMR-SCH-01", "openemr", "eval-input", "schema", "oemr", OEMR_EHI + "procedure_order.html", ""),
    ("OEMR-SCH-02", "openemr", "eval-input", "schema", "oemr", OEMR_EHI + "procedure_order_code.html", ""),
    ("OEMR-SCH-03", "openemr", "eval-input", "schema", "oemr", OEMR_EHI + "procedure_report.html", ""),
    ("OEMR-SCH-04", "openemr", "eval-input", "schema", "oemr", OEMR_EHI + "procedure_result.html", ""),
    ("OEMR-SCH-05", "openemr", "eval-input", "schema", "oemr", OEMR_EHI + "procedure_specimen.html", ""),
    ("OEMR-SCH-06", "openemr", "eval-input", "schema", "oemr", OEMR_EHI + "procedure_type.html", ""),
    ("OEMR-SCH-07", "openemr", "eval-input", "schema", "oemr", OEMR_EHI + "procedure_providers.html", ""),
    ("OEMR-MAN-01", "openemr", "eval-input", "manual", "oemr", "Documentation/help_files/configure_orders_help.php", ""),
    ("OEMR-MAN-02", "openemr", "eval-input", "manual", "oemr", "Documentation/help_files/procedure_provider_help.php", ""),
    ("OEMR-HO-01", "openemr", "eval-heldout", "sourceCode", "oemr", "interface/orders/gen_hl7_order.inc.php", "OpenEMR to HL7 v2 (orders)"),
    ("OEMR-HO-02", "openemr", "eval-heldout", "sourceCode", "oemr", "interface/orders/receive_hl7_results.inc.php", "HL7 v2 to OpenEMR (results)"),
    ("OEMR-HO-03", "openemr", "eval-heldout", "sourceCode", "oemr", OEMR_FHIR + "FhirServiceRequestService.php", "second route via FHIR"),
    ("OEMR-HO-04", "openemr", "eval-heldout", "sourceCode", "oemr", OEMR_FHIR + "FhirDiagnosticReportService.php", "second route via FHIR"),
    ("OEMR-HO-05", "openemr", "eval-heldout", "sourceCode", "oemr", OEMR_FHIR + "FhirSpecimenService.php", "second route via FHIR"),
    ("OEMR-HO-06", "openemr", "eval-heldout", "sourceCode", "oemr", OEMR_FHIR + "Observation/FhirObservationLaboratoryService.php", "second route via FHIR"),
    ("V2F-HO-01", "shared", "eval-heldout", "mappingSpec", "v2fhir", "mappings/segments/", "whole folder; reference uses the 13 lab segment maps"),
    ("V2F-HO-02", "shared", "eval-heldout", "mappingSpec", "v2fhir", "mappings/messages/", "whole folder"),
]

# ---------------------------------------------------------------- citation fields (SourceArtefact)
# coverage: system | crossCutting | normative. crossCutting = the artefact's subject is the
# connection between the two systems (never input to system-model construction).
CROSS_CUTTING = {"OMRS-HO-01", "OMRS-HO-02", "OMRS-HO-03", "OMRS-HO-04", "OE-HO-01", "BAH-HO-01"}
NORMATIVE = {"V2F-HO-01", "V2F-HO-02"}
# describesVersion: only what the artefact itself states, or the release its code belongs to.
# Empty means "the artefact does not say".
DESCRIBES = {
    "OMRS-SCH-01": "OpenMRS 2.5.x", "OMRS-SCH-01b": "OpenMRS 2.5.x", "OMRS-SCH-01c": "OpenMRS 2.6.x",
    "OE-MAN-04": "OpenELIS 3.3.0", "OE-MAN-05": "OpenELIS 3.3.0", "OE-MAN-06": "OpenELIS 3.3.0",
    "OE-MAN-07": "OpenELIS 3.3.0", "OE-MAN-08": "OpenELIS 3.2.2.0",
    "OE-HO-01": "OpenMRS 3.x with OpenELIS 2.6",
}
DESCRIBES_BY_REPO = {"omrs-lof": "Lab on FHIR 1.5.3", "omrs-fhir2": "FHIR2 2.2.0",
                     "omrs-core": "OpenMRS 2.6.17", "oe": "OpenELIS 3.3.0",
                     "oemr": "OpenEMR 8.6.0"}  # held-out code only
# sourceGroup: artefacts that are not independent witnesses share a group.
GROUP = {"OMRS-SCH-01": "OMRS-SCH", "OMRS-SCH-01b": "OMRS-SCH", "OMRS-SCH-01c": "OMRS-SCH",
         "OE-HO-01": "DUP-01", "BAH-HO-01": "BAH-HO-01", "V2F-HO-01": "V2F", "V2F-HO-02": "V2F"}


def describes(aid, role, kind, key):
    if aid in DESCRIBES:
        return DESCRIBES[aid]
    if role in ("heldout", "eval-heldout") and kind == "sourceCode":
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
    patterns += ["/LICENSE*", "/LICENCE*", "/COPYING*"]  # the repository's own licence file
    run("git", "sparse-checkout", "set", "--no-cone", *patterns, cwd=d)
    run("git", "checkout", "-q", "FETCH_HEAD", cwd=d)
    return d, run("git", "rev-parse", "HEAD", cwd=d)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


# where each role's files go, relative to the corpus directory
DEST = {"input": "input-raw", "input-meta": "input-meta", "heldout": "heldout",
        "eval-input": os.path.join("heldout", "evaluation", "input-raw"),
        "eval-heldout": os.path.join("heldout", "evaluation", "heldout")}
PROMOTED = {"eval-input": "input", "eval-heldout": "heldout"}


def main(corpus, evaluation=False, promote=False):
    src_root = os.path.join(corpus, "_sources")
    today = datetime.date.today().isoformat()
    artefacts = list(ARTEFACTS)
    if evaluation:
        artefacts += [(a[0], a[1], PROMOTED[a[2]] if promote else a[2]) + a[3:] for a in EVALUATION]
    by_repo = {}
    for a in artefacts:
        by_repo.setdefault(a[4], []).append(a)

    rows = []
    for key, items in by_repo.items():
        d, commit = checkout(src_root, key, [a[5] for a in items])
        repo, ref = REPOS[key]
        print(f"{key:12} {repo} @ {ref} -> {commit[:10]}")
        lic = next((n for n in sorted(os.listdir(d)) if n.upper().startswith(("LICENSE", "LICENCE", "COPYING"))
                    and os.path.isfile(os.path.join(d, n))), None)
        if lic:
            os.makedirs(os.path.join(corpus, "licences"), exist_ok=True)
            shutil.copy2(os.path.join(d, lic), os.path.join(corpus, "licences", repo.replace("/", "__") + ".txt"))
        else:
            print(f"  warning: no licence file found in {repo}")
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
            for i, f in enumerate(files):
                rel = os.path.relpath(f, d)
                fid = aid if len(files) == 1 else f"{aid}.{i + 1:02d}"
                dest = os.path.join(corpus, DEST[role], system, f"{fid}__{os.path.basename(f).replace(' ', '_')}")
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copy2(f, dest)
                rows.append({
                    "id": fid, "system": system, "role": role, "kind": kind,
                    "coverage": ("crossCutting" if aid in CROSS_CUTTING else
                                 "normative" if aid in NORMATIVE else "system"),
                    "repo": repo, "ref": ref, "commit": commit, "path": rel,
                    # permanent link: the commit, not the tag, so the citation can never move
                    "uri": f"https://github.com/{repo}/blob/{commit}/{quote(rel)}",
                    "file": os.path.relpath(dest, corpus), "bytes": os.path.getsize(dest),
                    "sha256": sha256(dest), "licence": LICENCES.get(key, "CHECK"), "retrieved": today,
                    "describes_version": describes(aid, role, kind, key),
                    "source_group": GROUP.get(aid, ""), "notes": note,
                })

    # Keep rows this run did not fetch: files registered by hand, and the evaluation corpus when
    # --evaluation is not given. With --promote, hand-registered evaluation files move as well.
    mpath = os.path.join(corpus, "manifest.csv")
    if os.path.exists(mpath):
        fetched = {r["id"] for r in rows}
        kept = []
        for r in csv.DictReader(open(mpath, encoding="utf-8")):
            if r["id"] in fetched or not (r["commit"] == "" or r["role"].startswith("eval")):
                continue
            if promote and r["role"] in PROMOTED and r["commit"] == "":
                new_role = PROMOTED[r["role"]]
                new_file = os.path.join(DEST[new_role], r["system"], os.path.basename(r["file"]))
                old = os.path.join(corpus, r["file"])
                if os.path.exists(old):
                    os.makedirs(os.path.join(corpus, os.path.dirname(new_file)), exist_ok=True)
                    shutil.move(old, os.path.join(corpus, new_file))
                r["role"], r["file"] = new_role, new_file
            kept.append(r)
        rows += kept
        if kept:
            print(f"kept {len(kept)} rows not fetched in this run (registered by hand, or evaluation)")
    with open(mpath, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    count = {}
    for r in rows:
        count[r["role"]] = count.get(r["role"], 0) + 1
    print(f"\n{len(rows)} files: " + ", ".join(f"{n} {k}" for k, n in sorted(count.items()))
          + f". Manifest: {corpus}/manifest.csv")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("corpus")
    ap.add_argument("--evaluation", action="store_true")
    ap.add_argument("--promote", action="store_true")
    a = ap.parse_args()
    if a.promote and not a.evaluation:
        sys.exit("--promote needs --evaluation")
    main(a.corpus, a.evaluation, a.promote)
```

</details>

### B.2 `tools/register_manual.py`

Register a file fetched by hand, with its citation fields.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Register an artefact you fetched by hand (wiki snapshot, FHIR file, database dump).

Usage:
  python3 register_manual.py <corpus-dir> <id> <system> <role> <kind> <coverage> <file> \
                             <uri> <revision> [describes-version] [notes]

  <file>       must already sit in the folder for its role (see DEST below), under <system>/
  role         input | heldout | eval-input | eval-heldout   (eval-*: evaluation corpus, closed until promotion)
  coverage     system | crossCutting | normative
  uri          where a reader can open the original (page URL, package URL)
  revision     the exact copy: Confluence page version, package version, image tag or digest
  describes-version   what the artefact itself says it describes ("" if it does not say)
Appends one row to manifest.csv. Then re-run extract_corpus.py and check_corpus.py.
"""
import csv, datetime, hashlib, os, sys

COVERAGE = {"system", "crossCutting", "normative"}
DEST = {"input": "input-raw", "heldout": "heldout",
        "eval-input": os.path.join("heldout", "evaluation", "input-raw"),
        "eval-heldout": os.path.join("heldout", "evaluation", "heldout")}


def main(corpus, aid, system, role, kind, coverage, path, uri, revision, describes="", notes=""):
    if coverage not in COVERAGE:
        sys.exit(f"coverage must be one of {sorted(COVERAGE)}")
    if role not in DEST:
        sys.exit(f"role must be one of {sorted(DEST)}")
    if role in ("input", "eval-input") and coverage == "crossCutting":
        sys.exit("an input artefact cannot be crossCutting (rule R1): register it as held out")
    rel = os.path.relpath(os.path.abspath(path), os.path.abspath(corpus))
    expected = DEST[role] + os.sep + system + os.sep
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

### B.3 `tools/extract_corpus.py`

Normalise into `input/` and write `index-manifest.csv`, the citation register.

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
        elif ext in (".xhtml", ".html"):  # manual pages, wiki snapshots, FHIR page, OpenEMR schema pages
            dest = os.path.join(out_dir, base + ".md")
            # Generated schema pages (OpenEMR's SchemaSpy export) are mostly layout markup:
            # drop raw HTML so only the table content remains (column, type, size, default, comment).
            target = "gfm-raw_html" if r["id"].startswith("OEMR-SCH") else "gfm"
            subprocess.run(["pandoc", "-f", "html", "-t", target, "--wrap=none", src, "-o", dest], check=True)
            outs = [(dest, f"pandoc:html->{target}")]
        elif r["id"].startswith("OMRS-SCH-01"):
            dest = os.path.join(out_dir, base + ".lab-tables.xml")
            n = filter_liquibase(src, dest)
            outs = [(dest, f"liquibase-filter:{n} changeSets")]
        else:  # .md .mdx .yml .ts .json .sql .php : copy unchanged (mdx is read as Markdown;
               # OpenEMR's PHP help files keep their text inside xlt() calls, which a converter would drop)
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

### B.4 `tools/check_corpus.py`

Leakage, integrity and citation checks.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Leakage and consistency checks before the corpus is frozen.

Usage:  python3 check_corpus.py <corpus-dir>

1. No file the pipeline may index sits under heldout/.
2. No indexed file is byte-identical to a held-out file.
3. Every file in input/ is listed in index-manifest.csv and every file in input-raw/ in manifest.csv,
   and every sha256 still matches.
4. Partner-system mentions in the input (possible integration notes): listed for a human decision.
5. Citation fields: every indexed artefact has an id, uri, revision, kind and coverage; no input is
   crossCutting; parts of one split document share a group; supersedes and amends point at indexed
   artefacts, amendments share their base's group, and neither relation has a cycle.
Exit code 1 if checks 1, 2, 3 or 5 fail. Check 4 never fails; it writes partner-mentions.csv for review.
"""
import csv, hashlib, os, re, sys

PARTNER = {  # mentions of ANOTHER system inside one system's input
    "openmrs": re.compile(r"open\s?elis|\bELIS\b|open\s?emr", re.I),
    "openelis": re.compile(r"open\s?mrs|isant[eé]\s?plus|bahmni|open\s?emr", re.I),
    "openemr": re.compile(r"open\s?mrs|open\s?elis|bahmni", re.I),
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
    raw_listed = {m["file"] for m in man if m["role"] == "input"}
    raw_disk = {os.path.relpath(os.path.join(r, f), corpus)
                for r, _, fs in os.walk(os.path.join(corpus, "input-raw")) for f in fs}
    stray |= raw_disk - raw_listed
    changed += [m["file"] for m in man if m["role"] == "input" and os.path.exists(os.path.join(corpus, m["file"]))
                and sha256(os.path.join(corpus, m["file"])) != m["sha256"]]
    print(f"[3] unlisted files in input/ or input-raw/: {len(stray)}; files changed since fetch or extraction: {len(changed)}")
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
    # keep decisions already written in an earlier run (matched on file and line text)
    ppath = os.path.join(corpus, "partner-mentions.csv")
    if os.path.exists(ppath):
        old = {(r["index_file"], r["text"]): r["decision"] for r in csv.DictReader(open(ppath, encoding="utf-8"))}
        for h in hits:
            h["decision"] = old.get((h["index_file"], h["text"]), "")
    with open(ppath, "w", newline="", encoding="utf-8") as f:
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

### B.5 `tools/make_corpus_xmi.py`

Write the corpus as EMF XMI; the held-out part goes into the closed repository.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Write the artefact corpus as EMF XMI: one ArtefactCorpus with one SourceArtefact per artefact.

Usage:
  python3 make_corpus_xmi.py <corpus-dir> --nsuri <your core nsURI> [--prefix fame] [--name corpus-poc-v1]

Writes
  <corpus-dir>/<name>.xmi           input artefacts (from index-manifest.csv): what system models cite
  <corpus-dir>/heldout/<name>-heldout.xmi   held-out artefacts (from manifest.csv), written into the closed
                                            repository: cited only by the reference set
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
    if not held:
        return
    os.makedirs(os.path.join(a.corpus, "heldout"), exist_ok=True)
    write(os.path.join(a.corpus, "heldout", a.name + "-heldout.xmi"), a.nsuri, a.prefix, a.name + "-heldout", a.name, held)
    kinds = sorted({h["kind"] for h in held} & EVAL_ONLY_KINDS)
    if kinds:
        print(f"note: the held-out corpus uses {kinds}; add these literals to ArtefactKind as the "
              f"evaluation-only extension, or the held-out file will not load.")


if __name__ == "__main__":
    main()
```

</details>

### B.6 `tools/make_notice.py`

Write NOTICE.md.

<details>
<summary>Show the script</summary>

```python
#!/usr/bin/env python3
"""Write NOTICE.md: where every third-party file in the PUBLIC repository comes from, and its licence.

Usage:  python3 make_notice.py <corpus-dir> <output NOTICE.md>

Covers the files the public repository distributes (roles input and input-meta). Held-out and
evaluation files live in the closed repository and are not listed here as distributed.
Licence texts are in <corpus-dir>/licences/ (copied by fetch_corpus.py).
"""
import csv, os, sys


def main(corpus, out):
    rows = list(csv.DictReader(open(os.path.join(corpus, "manifest.csv"), encoding="utf-8")))
    public = [r for r in rows if r["role"] in ("input", "input-meta")]
    gh = {}
    manual = []
    for r in public:
        if r["commit"]:
            gh.setdefault((r["repo"], r["ref"], r["commit"], r["licence"]), []).append(r)
        else:
            manual.append(r)
    lines = ["# Notice: third-party content in this repository", "",
             "This repository redistributes selected files from the sources below, unchanged in `corpus/input-raw/` "
             "and converted in format only in `corpus/input/`. Each file keeps the licence of its source. "
             "Licence texts are in `corpus/licences/`. The exact upstream location of every file, at the pinned "
             "commit, is in the `uri` column of `corpus/manifest.csv`.", "",
             "## From GitHub repositories", "",
             "| Repository | Pin | Commit | Licence | Files | Licence text |", "|---|---|---|---|---|---|"]
    for (repo, ref, commit, lic), rs in sorted(gh.items()):
        name = repo.replace("/", "__") + ".txt"
        path = os.path.join(corpus, "licences", name)
        link = os.path.relpath(path, os.path.dirname(os.path.abspath(out))) if os.path.isabs(path) else \
            os.path.relpath(os.path.abspath(path), os.path.dirname(os.path.abspath(out)))
        lt_cell = f"[{name}]({link.replace(os.sep, '/')})" if os.path.exists(path) else "missing"
        lines.append(f"| [{repo}](https://github.com/{repo}) | {ref} | `{commit[:10]}` | {lic} | {len(rs)} | {lt_cell} |")
    if manual:
        lines += ["", "## Fetched by hand (wiki snapshots, FHIR package files, database dumps)", "",
                  "| Id | Source | Revision | Licence |", "|---|---|---|---|"]
        for r in sorted(manual, key=lambda r: r["id"]):
            lines.append(f"| {r['id']} | {r['uri'] or r['repo']} | {r['ref']} | {r['licence']} |")
        if any(r["licence"] in ("", "CHECK") for r in manual):
            lines += ["", "**Some licences are still marked CHECK. Fill them in before the next release.**"]
    lines += ["", "Held-out and evaluation files are kept in a separate, closed repository and are not "
                  "distributed here. `corpus/manifest.csv` lists their names, upstream links and sha256 hashes.", ""]
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"{out}: {len(gh)} repositories, {len(public) - len(manual)} files from GitHub, {len(manual)} fetched by hand")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
```

</details>

