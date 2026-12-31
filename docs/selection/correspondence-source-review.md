# OpenMRS–OpenELIS correspondence source review

**Review date:** 2026-12-31  
**Purpose:** Decide which documents can enter the correspondence-construction evidence set. This review does not add the listed web pages to a model input or assert any correspondence mapping.

## Source decisions

| Provisional source ID | Source and role | Revision evidence | Licence/reuse basis | Decision and next action |
|---|---|---|---|---|
| `CORR-OE-INT-01` | [DIGI OpenMRS–OpenELIS integration guide](https://uwdigi.atlassian.net/wiki/spaces/oeg/pages/1777467400); primary pair workflow | Page says “Updated Dec 10”; describes OpenELIS 3.2+, OpenMRS 3.x/O3 and Lab on FHIR 1.5.x. No immutable page version was exposed in the accessible view. | No licence statement found on the page. | **URL-only for now.** Do not copy into the public corpus until its reuse basis is clear. If approved, capture the exact Confluence version and timestamp. |
| `CORR-OMRS-LIS-01` | [OpenMRS Integration with LIS: Implementer's Guide](https://openmrs.atlassian.net/wiki/spaces/docs/pages/587038729/Integration%2Bwith%2BLIS%2BImplementer%2Bs%2BGuide); general EMR–LIS workflow and catalogue crosswalk guidance | Captured Confluence page version 6; API timestamp `2026-12-27T19:00:21.281Z`; page UI displays “Updated Dec 28”. | OpenMRS documentation site policy indicates CC BY 4.0; no page-specific notice was present in the captured body. | **Captured and registered as a curated copy.** Five worked FHIR code payloads were omitted because synthetic status was not verified. The guide remains general guidance, not proof of the current pair's implementation. |
| `CORR-OE-IG-01` | [OpenELIS Global FHIR Implementation Guide](https://digi-uw.github.io/openelis-global2-fhir-ig/en/index.html); seven relevant profiles and the EMR order/result workflow | Captured v0.2.2 CI-build pages generated 2026-10-14. Each page is pinned by its snapshot SHA-256. The guide says it describes OpenELIS Global 3.x checked against `OpenELIS-Global-2` `develop` commit `f863283`; that SHA is not the IG repository commit. | IG repository `LICENSE.md` states CC0; retain the guide's HL7 FHIR and terminology-specific notices. | **Eight pages captured, hashed, registered, and normalized.** These are implementation-specific correspondence evidence, not shared normative FHIR artefacts. The guide reflects a development revision and is not verified against the user's database-only OpenELIS 3.3.0 deployment. |
| `CORR-EXAMPLE-01` | [DIGI Example FHIR Resources by Step](https://uwdigi.atlassian.net/wiki/spaces/oeg/pages/1829863430/OpenMRS%2BOpenELIS%2BExample%2BFHIR%2BResources%2Bby%2BStep); field-level exchange examples | Search result shows the examples were updated around 2026-12-10; exact page version was not exposed. | No licence statement found in the accessible page view. | **URL-only for now.** Do not copy pending reuse terms and exact page version; review the example identifiers/names before any capture. |
| `CORR-OMRS-LIS-HIST-01` | [2020 iSantéPlus OpenMRS–OpenELIS tutorial](https://openmrs.atlassian.net/wiki/spaces/docs/pages/26937659/OpenMRS-OpenELIS%2BLab%2BCommunication%2BTutorial); historical comparison only | 2020 tutorial; older integration generation. | OpenMRS website documentation default is CC BY 4.0 unless otherwise noted; confirm page-specific notices before capture. | **Not selected as current construction evidence.** It may be cited as historical context but cannot substantiate the frozen current workflow. |

## Capture boundary and attribution

The OpenMRS site policy and the OpenELIS IG repository licence support reuse of their respective original documentation, subject to attribution and any page-specific or embedded third-party terms. A page being publicly readable, or its host system being open source, is not by itself a reuse licence for the page.

The user supplied the OpenMRS guide body and its Confluence version-list output; version 6 is captured as a curated copy, hashed, registered, and normalized in this stage. The seven selected OpenELIS profile pages and the workflow page were downloaded from the v0.2.2 CI build, hashed, registered, and normalized separately. Phase 9.2 selected guide captures are complete; pair-specific DIGI Confluence sources remain URL-only because their reuse basis is unclear. The existing three OpenMRS wiki snapshots in `corpus/domains/healthcare/input-raw/openmrs/` remain system evidence; they are not copied or relabelled as correspondence evidence. Keep all correspondence rows in this stage's `manifest.csv`, not the system-model manifests.

Suggested correspondence-stage file paths after capture:

```text
corpus/domains/healthcare/correspondence/openmrs-openelis/
  manifest.csv
  input-raw/
    CORR-OMRS-LIS-01__implementer-guide.html
    CORR-OE-IG-P01__lab-order-request-task.html
    CORR-OE-IG-P02__lab-order-request-service-request.html
    CORR-OE-IG-P03__openelis-order-task.html
    CORR-OE-IG-P04__openelis-service-request.html
    CORR-OE-IG-P05__openelis-specimen.html
    CORR-OE-IG-P06__openelis-observation.html
    CORR-OE-IG-P07__openelis-diagnostic-report.html
    CORR-OE-IG-W01__workflows.html
```

Do not use web-search extracts as source snapshots or hashes.

## Attribution records to carry into the manifest

- OpenMRS guide: title, OpenMRS Wiki page URI, page author/attribution as shown on the page, page version and last-updated date, CC BY 4.0 notice, and a link to the OpenMRS copyright policy.
- OpenELIS IG: title, DIGI-UW repository, v0.2.2 CI build and generated date, CC0 `LICENSE.md`, generated guide's HL7 FHIR licence notice, applicable third-party terminology notices, and the distinction between the IG snapshot and OpenELIS application commit `f863283`.
- Any permitted DIGI Confluence capture: title, author, page ID, immutable page version, retrieval time, explicit licence/permission record, and source group. If terms remain unclear, keep it as a locator only.
