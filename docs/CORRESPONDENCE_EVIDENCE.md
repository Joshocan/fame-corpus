# Evidence for correspondence construction

## Purpose

System artefacts support models of individual systems. Correspondence evidence supports claims about how two systems relate, where their concepts differ, and what conditions an exchange must satisfy. The framework can propose a correspondence from model structure, then use evidence and warrants to decide whether it is supported, contradicted, or still a candidate.

## Evidence types for the healthcare workflow

| Type | Examples of questions it can support |
|---|---|
| Shared normative material | Do both systems use a FHIR concept or profile for this part of the lab workflow? The existing FHIR R4 slice is available for this role. |
| Integration specifications | How does an order or result travel between the EHR and LIS? Which responsibilities and steps cross the boundary? |
| Mapping and transformation rules | Which source fields or concepts map to which target fields or FHIR elements? Are values copied, transformed, combined, or omitted? |
| Identity and exchange policies | Which patient, order, or specimen identifiers must be preserved? Which fields or relationships are required for an exchange? |
| Decision and operational records | Why was a mapping or boundary chosen? Do incidents or defect records show that an apparently plausible match failed in practice? |

Existing adapters, integration code, configuration, and data migration rules can provide useful evidence. They also encode earlier design choices, so the study must say whether they are allowed during correspondence construction or reserved for evaluation. Use an appropriate artefact kind for code or mappings; do not label them as manuals merely to fit the current enum.

## Stage access

Use stage-specific allowlists:

| Pipeline stage | Allowed corpus scopes |
|---|---|
| System-model construction | `system`; optionally `normative` when the experiment explicitly uses a shared standard to model a system |
| Correspondence construction | `crossCutting` and `normative`, alongside the already-built trusted system models |

The `coverage` field in `core.ecore` describes what an artefact is about. It does not itself grant a pipeline stage access. The framework configuration must enforce the allowlist. Keep correspondence-only files out of the system-model input list and make their IDs available only to the correspondence stage.

The FHIR R4 sources already in the healthcare corpus have `normative` coverage and can be used as shared evidence in the correspondence stage. A selected integration specification, mapping source, or identifier policy would be registered separately with its own ID, URI, pinned revision, licence, hash, normalization rule, and source group. Retain locators through chunking so each warrant resolves to the original evidence.

## LOINC and local test catalogues

The integration guide requires matching LOINC codes for the OpenMRS orderable test concept and the OpenELIS test or panel. That makes LOINC relevant to test/panel correspondences. It does not mean that the whole LOINC release must be placed in each system-model prompt.

For this use case:

1. Freeze the versions of the OpenMRS and OpenELIS deployments represented in the experiment.
2. Capture their in-scope local orderable concepts, tests, and panels without patient records. Preserve stable local IDs, display names, concept class or panel membership, active status, existing code-system mappings, and specimen/sample constraints relevant to a match.
3. Extract existing LOINC mappings from each system independently. The OpenELIS panel migration note documents the `panel.loinc` and `panel_terminology_mapping` storage mechanisms, but the schema/migration documentation does not provide a complete live catalogue of codes. The current corpus does not contain both systems' full local catalogues.
4. Use the official LOINC 2.83 release pinned for this experiment in `docs/selection/correspondence-loinc-alignment.md`. Build a small scoped slice only after the local catalogues are captured; preserve the LOINC identifier and official display name and comply with the LOINC licence.
5. Review proposed matches for test-versus-panel scope, specimen, method, timing, scale, and ambiguous or multiple matches. Do not infer a mapping from similar names alone. Record missing, conflicting, or unresolved mappings explicitly.

Keep the observed system catalogues, the scoped normative LOINC artefacts, and any newly curated crosswalk as distinct records. If the new crosswalk is the reference answer set, keep it out of the model prompt and private from the construction run. If an operational crosswalk is intentionally used as construction evidence, reserve independent evidence for evaluation. The OpenELIS FHIR guide also shows why ambiguity matters: an incoming LOINC match can identify multiple tests or sample types, and a missing specimen may leave the order waiting for a choice.

The `ArtefactKind` enum now includes `terminology` at value 8. A terminology release or scoped terminology subset can use that kind. Existing literal values remain unchanged. The correspondence corpus uses its own manifest, normalized input directory, and XMI so correspondence-only evidence does not enter the system-model index.

## Evidence and trust

Keep each correspondence claim traceable to its evidence:

- A quoted mapping or policy statement should carry a stable locator and a verbatim excerpt.
- A structural similarity argument should be marked as inferred and should not be counted as an independent documentary witness.
- Conflicting sources should remain visible as contradictory evidence; record their revisions and source groups.
- Near-duplicates or multiple files from one mapping implementation should share a `source_group` so they do not inflate corroboration counts.

Reserve separate sources for held-out evaluation. Evidence used to construct a correspondence cannot also serve as an independent evaluation answer key for that same correspondence.

## Current status

The public healthcare corpus includes normative FHIR material and an OpenELIS panel LOINC-migration note. LOINC 2.83 is selected as the pinned reference release, but the package and scoped codes are not yet captured. The corpus also lacks a separate correspondence-stage integration set and both live local test catalogues. Add these only after deciding their research role, licence, scope, and whether any curated crosswalk is development evidence or evaluation evidence. Keep held-out inventories and answer mappings in the private evaluation workspace.
