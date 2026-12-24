#!/usr/bin/env python3
"""Register an artefact you fetched by hand (wiki snapshot, FHIR file, database dump).

Usage:
  python3 register_manual.py <corpus-dir> <id> <system> <role> <kind> <coverage> <file> \
                             <uri> <revision> [describes-version] [notes]

  <file>       must already sit in the folder for its role (see DEST below), under <system>/
  role         input | input-meta | heldout | eval-input | eval-heldout
               (eval-*: evaluation corpus, closed until promotion)
  coverage     system | crossCutting | normative
  uri          where a reader can open the original (page URL, package URL)
  revision     the exact copy: Confluence page version, package version, image tag or digest
  describes-version   what the artefact itself says it describes ("" if it does not say)
Appends one row to manifest.csv. Then re-run extract_corpus.py and check_corpus.py.
"""
import csv, datetime, hashlib, os, sys

COVERAGE = {"system", "crossCutting", "normative"}
DEST = {"input": "input-raw", "input-meta": "input-meta", "heldout": "heldout",
        "eval-input": os.path.join("heldout", "evaluation", "input-raw"),
        "eval-heldout": os.path.join("heldout", "evaluation", "heldout")}


def main(corpus, aid, system, role, kind, coverage, path, uri, revision, describes="", notes=""):
    if coverage not in COVERAGE:
        sys.exit(f"coverage must be one of {sorted(COVERAGE)}")
    if role not in DEST:
        sys.exit(f"role must be one of {sorted(DEST)}")
    if role in ("input", "eval-input") and coverage == "crossCutting":
        sys.exit("an input artefact cannot be crossCutting (rule R1): register it as held out")
    rel = os.path.relpath(os.path.abspath(path), os.path.abspath(corpus))
    expected = DEST[role] + os.sep + system + os.sep
    if not rel.startswith(expected):
        sys.exit(f"{path} must be under {corpus}/{expected}")
    mpath = os.path.join(corpus, "manifest.csv")
    rows = list(csv.DictReader(open(mpath, encoding="utf-8")))
    if any(r["id"] == aid for r in rows):
        sys.exit(f"id {aid} already in manifest")
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    rows.append({"id": aid, "system": system, "role": role, "kind": kind, "coverage": coverage,
                 "repo": uri, "ref": revision, "commit": "", "path": "", "uri": uri,
                 "file": rel, "bytes": os.path.getsize(path), "sha256": digest, "licence": "CHECK",
                 "retrieved": datetime.date.today().isoformat(), "describes_version": describes,
                 "source_group": "", "notes": notes})
    with open(mpath, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"registered {aid}: {rel}  (licence set to CHECK: fill it in)")


if __name__ == "__main__":
    if len(sys.argv) not in (10, 11, 12):
        sys.exit(__doc__)
    main(*sys.argv[1:])
