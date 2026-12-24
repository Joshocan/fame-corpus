# Artefact selection records

These records explain why files are included in the FAME development corpus, what was considered but excluded or deferred, and what remains undecided. They complement `corpus/manifest.csv`: the manifest records provenance and hashes; these files record the research selection rationale.

## Candidate boundary

The records cover the candidate inventories named in `docs/RUNBOOK.md` and the explicit exclusions recorded there. They are **not a claim that every file in the upstream repositories has been examined**. If additional candidates are screened, add them with a decision and reason. Use these decision labels:

- **Selected**: included in the development corpus.
- **Planned**: selected in the design but not yet downloaded or registered.
- **Pending**: present in the initial fetch but awaiting a scope decision.
- **Excluded**: considered and deliberately left out, with a reason.
- **Not screened**: outside the documented candidate inventory; no file-level decision has been made.

## Records

- [OpenMRS](openmrs.md)
- [OpenELIS](openelis.md)
- [Shared FHIR R4 slice](shared-fhir-r4.md)

Held-out integration material and the later OpenEMR evaluation corpus are outside these public development-corpus records. They need separate private/evaluation selection records if and when that scope is opened.
