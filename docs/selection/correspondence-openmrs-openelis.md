# OpenMRS–OpenELIS correspondence scope

**Decision status:** Frozen as the first correspondence-construction case. This fixes the target versions, questions, and workflow boundary; it does not assert the LOINC mappings or correspondence answers.

## Version baseline

| Component | Baseline for this case | Version note |
|---|---|---|
| OpenMRS | O3 application on an OpenMRS 3.x deployment | The `openmrs-core` 2.6.17 pin in the corpus is a source-repository revision; by itself it does not establish the exact assembled runtime platform. Record the deployed platform version when capturing runtime evidence. |
| OpenMRS FHIR2 module | 2.2.0 target | Keep its module version distinct from the platform version and verify the deployed module before capturing runtime evidence. |
| OpenMRS Lab on FHIR module | 1.5.3 target | The current integration guide says 1.5.x; verify the exact deployed module version before capturing runtime evidence. |
| OpenELIS Global | 3.3.0 | Matches the public corpus source and schema-dump baseline. |
| FHIR | R4 4.0.1 | Shared normative baseline already represented by the corpus FHIR slice. |
| Shared FHIR server / OpenHIM | Mediation context | The first case does not model these as additional system endpoints. The exchange is described as mediated through a shared FHIR server, with OpenHIM in the reference deployment; do not describe it as a direct OpenMRS-to-OpenELIS API call. Their exact deployment versions are not frozen here. |

If a captured integration source describes a different release, record the mismatch in its metadata and use it only for claims that remain valid across the mismatch. Do not silently treat it as evidence for the baseline above.

This is a source-selection target, not a claim that these components have already been assembled and tested together. Record the exact OpenMRS platform and module versions from the actual deployment before treating runtime behavior as evidence.

## Workflow boundary

The case follows one outpatient laboratory order-to-result loop:

1. A clinician creates an order in OpenMRS.
2. OpenMRS represents and sends the order through the FHIR workflow to the shared server.
3. OpenELIS discovers and imports the incoming order, resolves the test or panel, and handles accessioning and specimen/sample requirements.
4. The laboratory enters and validates results in OpenELIS.
5. OpenELIS publishes result resources and completion status; OpenMRS reads them into the patient chart.

Patient identity, ordering context, test/panel identity, specimen requirements, and Task/order status are in scope when they affect this exchange. They are not separate correspondence targets unless the evidence establishes a distinct relationship worth modelling.

Out of scope: analyzer interfaces, lab-to-lab referrals, billing, broader patient-record synchronization, OpenEMR, Bahmni, and a full model of OpenHIM or the shared FHIR server.

## Correspondence questions

These are questions for evidence-backed construction, not predetermined answers:

1. Which OpenMRS orderable concepts or panels correspond to which OpenELIS tests or panels? Does a shared LOINC code support the relation, and is the relation one-to-one, panel-to-tests, or ambiguous?
2. How do OpenMRS order, `ServiceRequest`, and `Task` elements relate to the incoming OpenELIS order and its workflow state?
3. Which patient identifier and ordering-context facts must survive the exchange for OpenELIS to associate the order with the correct patient and requester?
4. How do OpenELIS result `Observation` and `DiagnosticReport` resources relate to the result information OpenMRS stores and displays?
5. What specimen/sample information is sent, inferred, or resolved inside OpenELIS? Do not assume OpenMRS and OpenELIS have equivalent specimen objects when the exchange evidence does not show that.
6. Which status transitions communicate acceptance, rejection, cancellation, completion, and result availability across the boundary?

Relation kinds and cardinalities remain open until supported by source evidence. A matching label or FHIR resource type alone does not establish equivalence.

## Evidence boundary

Pair-specific integration documents belong to the correspondence-construction evidence set. System-specific artefacts remain the evidence for each system model; the shared FHIR R4 slice remains normative evidence available to the correspondence stage. No source reserved as the evaluation answer key may be used to construct these correspondences.

The current corpus documents some OpenELIS LOINC storage behavior but does not contain the full local OpenMRS orderable catalogue or OpenELIS test/panel catalogue. Exact test/panel matches are therefore unresolved until those catalogues and their existing mappings are captured and reviewed in Phase 9.
