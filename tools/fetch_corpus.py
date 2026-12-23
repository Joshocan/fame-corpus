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
