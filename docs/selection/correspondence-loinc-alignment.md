# LOINC alignment for the OpenMRS–OpenELIS case

**Phase:** 9.4  
**Pinned reference release:** LOINC 2.83, released 2026-08-19  
**State:** Release selected; scoped package and local alignments not captured.

## Reference release

Use the official [LOINC 2.83 release](https://loinc.org/downloads) for this experiment's initial alignment. The official page lists 2.83 as current, released 2026-08-19. Record the exact package filename, release date/version, downloaded package checksum, and the checksum of each retained subset file when the package is obtained. The official package download requires a LOINC account.

Use only the official LOINC release files. Do not use a search page, a third-party mirror, or unversioned API responses as the reference dataset. The release may later be superseded; keep this experiment pinned to 2.83 so the same records and decisions can be reproduced.

## Licence and retained subset

LOINC is available under the [LOINC licence](https://loinc.org/kb/license). Keep a copy of the applicable official licence notice with the selected subset and record the release version. The licence permits portions of the LOINC table to be incorporated under its conditions. Retained LOINC content must keep official field values unchanged and associate each extracted LOINC identifier with an official display name. Check any per-code `EXTERNAL_COPYRIGHT_NOTICE` before redistributing a code or name. Do not include the full LOINC package in this corpus.

The minimal likely retained fields are the LOINC number, one official display name, status, and the six-part fields used in review (`COMPONENT`, `PROPERTY`, `TIME_ASPCT`, `SYSTEM`, `SCALE_TYP`, `METHOD_TYP`). Include only codes actually present in reviewed local catalogues or needed to document a reviewed candidate. Preserve the original field values. If a required third-party notice applies, carry it with the record or leave that row out until its terms are handled.

## Alignment order

1. Finish Phase 9.3 and pin both local catalogue snapshots to the actual deployments. Do not infer local codes from names.
2. Record each system's existing LOINC entries independently in `docs/templates/loinc-system-alignment.csv`. Preserve the local ID, local label, active/orderable state, panel composition, specimen/sample constraints, and the code exactly as observed. `existing_loinc_code` stays blank when the local system has no code.
3. Look up observed codes in the pinned LOINC 2.83 release. Record the official display name and six-part values; note retired/deprecated or otherwise non-current status. Do not silently replace a local code with another code.
4. Where a local concept has no code, qualified reviewers may propose candidates using the official release and local context. Record each proposal as `proposed`, its evidence and rationale, and reviewer. Leave it unresolved until adjudicated; similar wording alone is insufficient.
5. Compare the independently reviewed OpenMRS and OpenELIS rows in `docs/templates/loinc-pair-review.csv`. Distinguish exact shared-code cases, panel-to-test or panel-to-multiple-test cases, conflicts, missing codes, and specimen-dependent or other ambiguity. A shared code supports a correspondence candidate but does not by itself prove equivalence.
6. Have a laboratory/domain reviewer adjudicate proposed or conflicting matches. Preserve decisions, rationale, reviewer, date, and evidence IDs. Keep any reference answer crosswalk out of the construction prompt if it is reserved for evaluation.

## Extracting the scoped release rows

After Phase 9.3 catalogue exports have been reviewed, create a UTF-8 text file outside the repository with one LOINC number per line. Include only codes already observed in a local catalogue or explicitly proposed for review from catalogue evidence. Do not generate this list from test names alone. Then run the standard-library extractor against the official 2.83 package's `Loinc.csv`:

```bash
python3 tools/curate_loinc_subset.py \
  --loinc-csv "/path/to/official-loinc-2.83/Loinc.csv" \
  --codes "/path/to/reviewed-loinc-codes.txt" \
  --output "corpus/domains/healthcare/correspondence/openmrs-openelis/input-raw/CORR-LOINC-01__scoped-2.83.csv"
```

The tool writes only requested codes, retains the official code, long common name, status, six-part fields, and `EXTERNAL_COPYRIGHT_NOTICE`, and fails if a requested code is missing or duplicated. It does not choose codes, determine equivalence, or replace reviewer adjudication. Before registration, retain the official licence notice, hash the source package and output, review every external notice, and record the code-list evidence and selection rationale. Do not add the subset or manifest row until those checks are complete.

## Templates and data boundary

The CSV files under `docs/templates/` contain headers only. They contain no local catalogue data, LOINC package rows, or mapping answers. Populate working copies only after approved catalogue exports are available. Keep patient data, patient identifiers, orders, encounters, samples, and results out of these files.

## Current status

No LOINC package is present in this workspace, and the OpenMRS/OpenELIS catalogue exports from Phase 9.3 have not been captured. Therefore there are no code lookups, system-to-LOINC matches, or OpenMRS-to-OpenELIS pair decisions yet. Step 9.4 is prepared but not complete.
