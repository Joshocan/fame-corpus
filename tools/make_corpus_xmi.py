#!/usr/bin/env python3
"""Write the artefact corpus as EMF XMI: one ArtefactCorpus with one SourceArtefact per artefact.

Usage:
  python3 make_corpus_xmi.py <corpus-dir> --nsuri <your core nsURI> [--prefix fame] [--name corpus-poc-v1] [--input-only]

Writes
  <corpus-dir>/<name>.xmi           input artefacts (from index-manifest.csv): what system models cite
  <corpus-dir>/heldout/<name>-heldout.xmi   held-out artefacts (from manifest.csv), written into the closed
                                            repository: cited only by the reference set
  --input-only                       skip held-out XMI generation (for a public-repository-only build)
Class, reference and attribute names follow the core metamodel figure:
  ArtefactCorpus(id, version) --artefacts--> SourceArtefact(id, uri, describesVersion, revision,
  sourceGroup, kind, coverage, supersedes, amends). Rename below if your Ecore differs.
Cross-references use the artefact id, so SourceArtefact.id must be the Ecore ID attribute.
Models cite an artefact as  <evidence href="<name>.xmi#<artefact id>"/>.
"""
import argparse, csv, os, sys
from xml.sax.saxutils import quoteattr

CORPUS, REF, ART = "ArtefactCorpus", "artefacts", "SourceArtefact"
FIELDS = [("id", "artefact_id"), ("uri", "uri"), ("describesVersion", "describes_version"),
          ("revision", "revision"), ("sourceGroup", "source_group"), ("kind", "kind"),
          ("coverage", "coverage"), ("supersedes", "supersedes"), ("amends", "amends")]
EVAL_ONLY_KINDS = {"sourceCode", "mappingSpec"}


def write(path, ns, prefix, corpus_id, version, rows):
    ids = {r["artefact_id"] for r in rows}
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           f'<{prefix}:{CORPUS} xmi:version="2.0" xmlns:xmi="http://www.omg.org/XMI" '
           f'xmlns:{prefix}={quoteattr(ns)} id={quoteattr(corpus_id)} version={quoteattr(version)}>']
    for r in rows:
        for f in ("supersedes", "amends"):
            bad = [x for x in r.get(f, "").split() if x not in ids]
            if bad:
                sys.exit(f"{r['artefact_id']} {f} {bad}: not in this corpus")
        attrs = " ".join(f"{a}={quoteattr(r[c])}" for a, c in FIELDS if r.get(c))
        out.append(f"  <{REF} {attrs}/>")
    out.append(f"</{prefix}:{CORPUS}>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print(f"{path}: {len(rows)} artefacts")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("corpus")
    ap.add_argument("--nsuri", required=True, help="nsURI of your core metamodel package")
    ap.add_argument("--prefix", default="fame")
    ap.add_argument("--name", default="corpus-poc-v1")
    ap.add_argument("--input-only", action="store_true", help="write only the public input corpus XMI")
    a = ap.parse_args()

    idx = list(csv.DictReader(open(os.path.join(a.corpus, "index-manifest.csv"), encoding="utf-8")))
    write(os.path.join(a.corpus, a.name + ".xmi"), a.nsuri, a.prefix, a.name, a.name, idx)

    if a.input_only:
        return

    held = []
    for r in csv.DictReader(open(os.path.join(a.corpus, "manifest.csv"), encoding="utf-8")):
        if r["role"] != "heldout":
            continue
        held.append({"artefact_id": r["id"], "uri": r.get("uri", ""), "describes_version": r.get("describes_version", ""),
                     "revision": r["commit"] or r["ref"], "source_group": r.get("source_group", ""),
                     "kind": r["kind"], "coverage": r.get("coverage", ""), "supersedes": "", "amends": ""})
    if not held:
        return
    os.makedirs(os.path.join(a.corpus, "heldout"), exist_ok=True)
    write(os.path.join(a.corpus, "heldout", a.name + "-heldout.xmi"), a.nsuri, a.prefix, a.name + "-heldout", a.name, held)
    kinds = sorted({h["kind"] for h in held} & EVAL_ONLY_KINDS)
    if kinds:
        print(f"note: the held-out corpus uses {kinds}; add these literals to ArtefactKind as the "
              f"evaluation-only extension, or the held-out file will not load.")


if __name__ == "__main__":
    main()
