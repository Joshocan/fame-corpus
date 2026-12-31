# OpenMRS–OpenELIS correspondence evidence

This directory is a separate evidence stage. Pair-specific integration evidence, reviewed catalogue exports, and any scoped LOINC subset belong here after their provenance and reuse terms are recorded. Keep these artefacts out of `corpus/domains/healthcare/manifest.csv` and the system-model `index-manifest.csv`.

`manifest.csv` records captured correspondence sources with their provenance and hashes. Add a row only when its source file is present and its revision, licence basis, retrieval date, byte count, and SHA-256 are known. Document any source-derived redactions in the row notes. Do not create empty or guessed catalogue rows. Captured or curated source files belong in `input-raw/`; normalized files and `index-manifest.csv` are derived by `tools/extract_corpus.py`.

When the manifest has real rows and matching files, build and validate this stage separately:

```bash
python3 tools/extract_corpus.py corpus/domains/healthcare/correspondence/openmrs-openelis
python3 tools/check_correspondence_corpus.py corpus/domains/healthcare/correspondence/openmrs-openelis
python3 tools/make_corpus_xmi.py corpus/domains/healthcare/correspondence/openmrs-openelis \
  --nsuri http://fame/core/2.0 --prefix famecore \
  --name openmrs-openelis-correspondence --input-only
python3 tools/validate_corpus_xmi.py corpus/domains/healthcare/correspondence/openmrs-openelis \
  --ecore metamodel/core.ecore --name openmrs-openelis-correspondence
```

The path separation supports stage-specific indexing. The FAME framework must still be configured to keep this directory out of system-model prompts and admit it only for correspondence construction. Do not place patient data, patient identifiers, orders, encounters, samples, or results here.

## Current Phase 9.5 build

The currently captured guide/profile set has 9 source rows and 9 normalized artefacts. Extraction and `check_correspondence_corpus.py` pass, and `openmrs-openelis-correspondence.xmi` validates against `metamodel/core.ecore` with all 9 IDs matching `index-manifest.csv`. This is a partial build: the Phase 9.3 live catalogue exports and Phase 9.4 scoped LOINC subset are not included. The framework-side stage-access and retrieval check still needs to run before Phase 9.5 is complete.
