# OpenMRS–OpenELIS deployment baseline record

**Purpose:** Record the deployed versions used by the correspondence experiment. Values labelled `target` come from source selection and are not runtime confirmation.

## Baseline status

| Component | Selected target | Observed deployment version | Evidence required | Status |
|---|---|---|---|---|
| OpenMRS O3 application | OpenMRS 3.x / O3 | `qa` image tags, ARM64; backend, database, and frontend healthy; gateway up on 2026-12-30 | Full image digests recorded below; application-reported release still needed | Running; app version pending |
| OpenMRS platform/core | Not yet confirmed; the corpus's `openmrs-core` 2.6.17 is only a source pin | Not confirmed | Runtime system information or deployment release metadata | Pending |
| OpenMRS FHIR2 module | 2.2.0 source target | 4.3.0 (confirmed in the running instance by the user on 2026-12-31) | User confirmation; save System Information/module-viewer evidence for the final record | Runtime version confirmed; source target differs |
| OpenMRS Open Concept Lab module | Not previously scoped | 4.0.0 (reported from the running instance) | User-reported installed module version; capture System Information evidence for the final record | Runtime version reported; assess relevance to concept catalogue |
| OpenMRS O3 Forms module | Not previously scoped | 2.3.0 (reported from the running instance) | User-reported installed module version; capture System Information evidence for the final record | Runtime version reported; ancillary unless selected workflow depends on forms |
| OpenMRS Lab on FHIR module | 1.5.3 source target | Not installed; no matching `.omod` found under `/openmrs/data/modules` in the running backend on 2026-12-31 | User-run `docker exec fame-openmrs-backend-1` module-directory check; local distro configuration also omits `omod.labonfhir` | Runtime absence confirmed |
| OpenELIS Global | 3.3.0 target | 3.3.0 webapp image; container running and `/api/OpenELIS-Global/health` returned `{"status":"UP"}` on 2026-12-31 | Runtime image reference and immutable image digest below | Confirmed from running image and health endpoint |
| OpenELIS database | `clinlims` schema target | 3.3.0 database image; container running and healthy | Image digest and latest Liquibase entry below | Confirmed; latest recorded entry is order 1454 |
| OpenELIS FHIR server | FHIR R4 4.0.1 target | 3.3.0 FHIR image running; CapabilityStatement request over HTTPS failed with a LibreSSL read error | Successful `/fhir/metadata` response with `fhirVersion` | Image confirmed; runtime FHIR version pending |

## Environment check performed

The assistant workspace could not query the Docker daemon (`permission denied` for the Docker socket). User-provided host output from 2026-12-30 confirms that the OpenMRS Compose checkout exists on the user's Mac and that the O3 QA images were pulled for `linux/arm64`. The initial output showed `health: starting`; a later project-scoped `docker compose ps -a` showed the O3 backend, database, and frontend healthy after 19 minutes. The runtime platform/core and module versions have not yet been read from OpenMRS System Information.

The user confirmed that the running OpenMRS instance has FHIR2 `4.3.0` on 2026-12-31. A saved System Information screenshot/export or equivalent version endpoint output is still needed as durable evidence. The user also reported Open Concept Lab `4.0.0` and O3 Forms `2.3.0`; retain those as reported observations until the same evidence is captured. FHIR2 is directly in scope for the FHIR interface; Open Concept Lab may affect terminology/concept catalogue context; O3 Forms is ancillary unless selected order-entry workflow evidence depends on forms. The user checked `/openmrs/data/modules` in the running backend and found no `labonfhir` module file; record Lab on FHIR as not installed. The local O3 distro's `distro/distro.properties` also omits `omod.labonfhir`. The FHIR2 runtime version differs from the earlier `2.2.0` source target, so reconcile the source pin with the deployment represented before correspondence evidence is frozen.

The supplied O3 image inspection provides these immutable image digests:

| O3 service | Image reference | Platform | Image ID / RepoDigest |
|---|---|---|---|
| Backend | `openmrs/openmrs-reference-application-3-backend:qa` | `linux/arm64` | `sha256:f25c69ae8e5d995324464efdf13c610bf25220abd38fcd69d36c17a70290bed9` |
| Frontend | `openmrs/openmrs-reference-application-3-frontend:qa` | `linux/arm64` | `sha256:90f2304878af455a270e5b1abac7db63ef6b78e6bdb916e17944ff4319acd623` |
| Gateway | `openmrs/openmrs-reference-application-3-gateway:qa` | `linux/arm64` | `sha256:8877a8cbe36149317a52518c72249549d8920c360bbc034b1f605dd928ff2eb8` |

The O3 MariaDB image was `mariadb:10.11.7` on `linux/arm64`; its full image digest remains to be recorded. The O3 platform/core and Lab on FHIR module versions are still unknown. FHIR2 `4.3.0` is confirmed by the user but still needs durable saved evidence.

The user subsequently downloaded and extracted the OpenELIS 3.3.0 deployment package and started its services using an override that reuses the existing database network and key volumes. On 2026-12-31, Compose reported the webapp, FHIR API, frontend, proxy, and analyzer bridge all `Up`; `openelisglobal-database` was also running. The webapp health endpoint at `https://localhost:8443/api/OpenELIS-Global/health` returned `{"status":"UP"}`. The webapp, FHIR, frontend, proxy, and database image tags are all `3.3.0`. The analyzer bridge image is `3.4.1`; the certificate initializer is `certgen:main`.

The runtime image IDs and repository digests supplied by the user are:

| Service | Image reference | Platform | Image ID / RepoDigest |
|---|---|---|---|
| Database | `itechuw/openelis-global-2-database:3.3.0` | `linux/amd64` | `sha256:4a85cb299cfaa769657b91b7a629f49e9987f65f7ffd702582e28bdcfbdc906e` |
| Webapp | `itechuw/openelis-global-2:3.3.0` | `linux/amd64` | `sha256:b69b2cb7f75642f6be97896ad368767ac5c6383d718a3189be0580eeb2b5171e` |
| FHIR API | `itechuw/openelis-global-2-fhir:3.3.0` | `linux/amd64` | `sha256:d224b8dec7f3bfa5d176b1409e9d4d24025356a82069eaa5adbd3cf966411b95` |
| Frontend | `itechuw/openelis-global-2-frontend:3.3.0` | `linux/amd64` | `sha256:2e9a288a493788d7de1437153c760f6321217325dbe44e4fdd49a69b4de48c20` |
| Proxy | `itechuw/openelis-global-2-proxy:3.3.0` | `linux/amd64` | `sha256:1cdb0a5aa8529c6ddb88ff5fe634c3ca206c9599deb7a0a4decb8d1d6d33185a` |
| Analyzer bridge | `itechuw/openelis-analyzer-bridge:3.4.1` | `linux/amd64` | `sha256:1e12c82d6046bc078e4f51ad0b851a340f3ba48a3583d67fb5c008e5644b669a` |
| Certificate initializer | `itechuw/certgen:main` | `linux/amd64` | `sha256:9575a467f19d61e7326872e47944efee9bdea1a37a78ab99d7e57dd089d5059c` |

The database has `clinlims.databasechangelog` and `clinlims.databasechangeloglock`. Its latest recorded Liquibase entry, queried on 2026-12-31, is `orderexecuted=1454`, `id=1`, `author=csteele`, filename `liquibase/2.8.x.x/panel_item_fix.xml`, executed `2026-12-30 22:12:01.736285`. The preceding entries were also recorded; no clinical table rows were queried for this migration check.

The user's HTTPS request to `https://localhost:8444/fhir/metadata` failed with a LibreSSL read error, so the runtime FHIR version remains unconfirmed. The FHIR container itself is running the 3.3.0 image. Retry the metadata request over the published HTTP port (`http://localhost:8081/fhir/metadata`) or inspect the endpoint once HTTPS is resolved.

The selected source pins remain experiment targets until the following observations are recorded from the actual running services.

## Capture procedure

Run these from the relevant deployment directories on the machine where Docker is available. Do not include passwords or environment files in the version record.

### OpenMRS O3

```bash
docker compose -p fame-openmrs ps -a
docker compose -p fame-openmrs images
docker compose -p fame-openmrs config --images
```

Record the backend and frontend image references, image digests, and the version numbers shown by the running OpenMRS system-information/module administration screen. Record FHIR2 and Lab on FHIR module versions individually. A mutable tag such as `qa` is not a sufficient pin; save the immutable image digest and the date observed.

The first supplied O3 status was `health: starting`; wait for startup to finish before recording the runtime version. The image IDs shown by `docker compose images` were abbreviated, so inspect the full image IDs/digests before treating them as the pin.

### OpenELIS Global

```bash
docker compose ps -a
docker compose images
docker compose config --images
docker inspect openelisglobal-webapp --format='image={{.Config.Image}} image_id={{.Image}}'
docker inspect openelisglobal-database --format='image={{.Config.Image}} image_id={{.Image}}'
```

For the current deployment, use the release package's Compose file and the local override used to attach the app services to the existing database network and key volumes. Record the runtime container image references and image IDs, the webapp health result, and the latest Liquibase entry. Do not query clinical tables for this version check.

To locate the Compose project that created the running database without changing it, inspect its Compose labels:

```bash
docker inspect openelisglobal-database --format='project={{index .Config.Labels "com.docker.compose.project"}} working_dir={{index .Config.Labels "com.docker.compose.project.working_dir"}} config_files={{index .Config.Labels "com.docker.compose.project.config_files"}} service={{index .Config.Labels "com.docker.compose.service"}}'
```

If the labels point to a Compose file that no longer exists, use the version-matched OpenELIS deployment distribution/installer rather than running `docker compose` from the `OpenELIS-Global-2` application source checkout.

## Deployment record fields

For each observation, add the date/time and timezone, host role (local demo/test; no hostnames or credentials required), service/container, image reference, immutable digest, application/module version, database migration marker if applicable, and the command or screen used as evidence. Keep this record separate from the local catalogue exports.

**Ready when:** every component in the baseline table has a runtime version and immutable image/source reference where available, and the actual deployment is confirmed to contain the modules and catalogue configuration required by the experiment. If the deployed versions differ from the selected targets, update the scope record before Phase 9.2 or 9.3 proceeds.
