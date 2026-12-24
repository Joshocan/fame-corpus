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
| 2026-12-23 | Captured three public OpenMRS wiki pages as input snapshots; stored Confluence API responses as curator metadata with the page revisions and timestamps | OMRS-MAN-W01, OMRS-REQ-W01, OMRS-REQ-W02 and OMRS-META-* | The user guide and two requirements pages cover order entry and lab workflow requirements; metadata preserves page status/version for review |
| 2026-12-23 | Added the FHIR R4 workflow communications page to the shared slice | SHR-FHIR-15 | Supplies narrative workflow context for ServiceRequest and Task states, including a blood-test example |
| 2026-12-24 | Retain the complete OpenELIS 3.3.0 `clinlims` schema-only dump as one source artefact; identify lab-loop tables during analysis | OE-SCH-02 | Preserves structural context and avoids an arbitrary table cutoff; dump contains no clinical row data |
| 2026-12-24 | Register the OpenELIS schema dump against database image 3.3.0 and record MPL-2.0 | OE-SCH-02 | Pinned to image digest `sha256:4a85cb299cfaa769657b91b7a629f49e9987f65f7ffd702582e28bdcfbdc906e`; the 3.3.0 source repository carries MPL-2.0 |
| 2026-12-24 | Record CC-BY-4.0 for three original OpenMRS wiki pages and their API response sidecars | OMRS-MAN-W01, OMRS-REQ-W01, OMRS-REQ-W02, OMRS-META-* | OpenMRS Copyright and DMCA Policy applies CC BY 4.0 to original material on OpenMRS-operated websites unless otherwise noted; captured bodies show no alternate licence notice, and referenced attachments are not included |
