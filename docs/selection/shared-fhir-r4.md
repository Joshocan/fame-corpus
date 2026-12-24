# Shared FHIR R4 artefact selection

## Purpose and scope

This shared slice is normative background for the lab order-to-result workflow in both OpenMRS and OpenELIS. It uses FHIR R4 4.0.1, the version identified by the runbook, rather than importing the entire FHIR package. The 15 artefacts are a bounded slice, not a claim to represent all of FHIR R4. Package artefacts SHR-FHIR-01 to SHR-FHIR-14 have been copied from the local 4.0.1 package, and SHR-FHIR-15 has been captured from its permanent R4 page; all 15 are registered in `corpus/manifest.csv`.

The selection has two parts: six resource definitions for the main workflow concepts and four pairs of status ValueSet/CodeSystem definitions. One FHIR workflow page supplies higher-level context.

## Selected and planned artefacts

| ID | File | Why selected for this experiment |
|---|---|---|
| SHR-FHIR-01 | `StructureDefinition-Task.json` | Represents workflow execution/tracking around fulfilment of a request. |
| SHR-FHIR-02 | `StructureDefinition-ServiceRequest.json` | Represents the request for a diagnostic/laboratory service. |
| SHR-FHIR-03 | `StructureDefinition-DiagnosticReport.json` | Represents the diagnostic report returned by the laboratory and its relationship to results. |
| SHR-FHIR-04 | `StructureDefinition-Observation.json` | Represents individual observations/results. |
| SHR-FHIR-05 | `StructureDefinition-Specimen.json` | Represents the specimen/sample involved in the laboratory workflow. |
| SHR-FHIR-06 | `StructureDefinition-Patient.json` | Represents the patient who is the subject of the order and results. |
| SHR-FHIR-07 | `ValueSet-request-status.json` | Defines the request lifecycle vocabulary used by request resources such as ServiceRequest. |
| SHR-FHIR-08 | `CodeSystem-request-status.json` | Supplies the code-system definitions behind the request status vocabulary. |
| SHR-FHIR-09 | `ValueSet-task-status.json` | Defines the lifecycle vocabulary for tracked task execution. |
| SHR-FHIR-10 | `CodeSystem-task-status.json` | Supplies the code-system definitions behind Task status. |
| SHR-FHIR-11 | `ValueSet-observation-status.json` | Defines lifecycle states for individual observations/results. |
| SHR-FHIR-12 | `CodeSystem-observation-status.json` | Supplies the code-system definitions behind Observation status. |
| SHR-FHIR-13 | `ValueSet-diagnostic-report-status.json` | Defines lifecycle states for a diagnostic report. |
| SHR-FHIR-14 | `CodeSystem-diagnostic-report-status.json` | Supplies the code-system definitions behind DiagnosticReport status. |
| SHR-FHIR-15 | `workflow-communications.html` | Captured from the permanent FHIR R4 page. Gives workflow communication context for the shared standard, including request-to-lab and result-return patterns. |

The selected artefacts are intended to support the research question about constructing system models and correspondences from system documentation against a common interoperability standard. The runbook currently gives only a brief rationale (“grounds FHIR knowledge with provenance”); this file makes the proposed rationale explicit for review.

## Candidate boundary and exclusions

The candidate universe is the 4.0.1 package plus the named workflow page. The runbook does not record a file-by-file scan of every other package definition, so this is **not an exhaustive list of all unselected package files**. The working exclusion rule is to omit definitions and terminologies that do not directly support the chosen lab order-to-result concepts or their status transitions.

Terminology catalogues such as LOINC, SNOMED CT, CIEL, and NLK are deferred. The experiment includes the fact that system attributes bind to code systems, but not the full clinical code catalogues.

## Dependency and completeness review still required

Before treating the slice as final, inspect the selected StructureDefinitions and their bindings/references for missing definitions needed by the experiment. In particular, decide whether additional status/value-set definitions (for example, a specimen status vocabulary) or other supporting definitions are required by the exact modeling task. If added or excluded, record the decision and reason here and in `docs/SELECTION_LOG.md` before retrieval or evaluation.

This slice was proposed to bound the first experiment; it should not be described as a complete FHIR R4 model or a complete dependency closure until that review is done.
