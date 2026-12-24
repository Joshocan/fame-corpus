#!/usr/bin/env python3
"""Normalise the INPUT artefacts into the files the pipeline may index.

Usage:  python3 extract_corpus.py <domain-corpus-dir>

Reads <domain-corpus-dir>/manifest.csv and input-raw/, writes
  <domain-corpus-dir>/input/<system>/...  normalised files (the ONLY files the pipeline reads)
  <domain-corpus-dir>/index-manifest.csv  one row per normalised file: the SourceArtefact register
                                       (artefact id, uri at the commit, revision, version, group,
                                       kind, coverage, supersedes, amends)
Changes format only, never content. Held-out files are not touched.
Needs: pandoc, python3-lxml.
"""
import csv, hashlib, os, re, shutil, subprocess, sys
from lxml import etree

MANUAL_PARTS = ["PART 4:", "PART 5:", "PART 12:", "PART 13:"]          # OE-MAN-01
LAB_TABLES = {"orders", "test_order", "order_type", "care_setting", "obs", "concept",
              "concept_class", "encounter", "patient", "patient_identifier"}  # OMRS-SCH-01*
TABLE_ATTRS = ("tableName", "baseTableName")

# Version relations between INPUT artefacts, at index-file level (see the selection log).
# Record supersedes only where the newer artefact fully covers the older one.
SUPERSEDES = {"OE-MAN-07": ["OE-MAN-01-P12"]}            # 3.3.0 results page replaces 2024 Part 12
AMENDS = {"OMRS-SCH-01b": ["OMRS-SCH-01"], "OMRS-SCH-01c": ["OMRS-SCH-01"]}  # updates to the snapshot


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def words(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        return len(f.read().split())


def split_manual(src, out_dir, sid):
    """Keep only the selected top-level parts of the OpenELIS 2024 user manual."""
    lines = open(src, encoding="utf-8").read().split("\n")
    heads = [i for i, l in enumerate(lines) if l.startswith("# ")]
    outs = []
    for k, i in enumerate(heads):
        title = re.sub(r"[*#]", "", lines[i]).strip()
        part = next((p for p in MANUAL_PARTS if title.startswith(p)), None)
        if not part:
            continue
        j = heads[k + 1] if k + 1 < len(heads) else len(lines)
        num = re.search(r"PART (\d+)", part).group(1)
        dest = os.path.join(out_dir, f"{sid}-P{int(num):02d}.md")
        # Drop Google Docs conversion alerts (format residue, ~35 words each, not content).
        part_lines = [l for l in lines[i:j] if not l.startswith('<p id="gdcalert')]
        with open(dest, "w", encoding="utf-8") as f:
            f.write("\n".join(part_lines).rstrip() + "\n")
        outs.append((dest, f"split+strip-gd2md-alerts:{title[:40]}"))
    if len(outs) != len(MANUAL_PARTS):
        sys.exit(f"Expected {len(MANUAL_PARTS)} manual parts, found {len(outs)}")
    return outs


def filter_liquibase(src, dest):
    """Keep only changeSets that create or change one of the lab tables."""
    tree = etree.parse(src)
    root = tree.getroot()
    kept = 0
    for cs in list(root):
        if not isinstance(cs.tag, str) or not cs.tag.endswith("changeSet"):
            continue
        hit = any(el.get(a) in LAB_TABLES for el in cs.iter() if isinstance(el.tag, str) for a in TABLE_ATTRS)
        if hit:
            kept += 1
        else:
            root.remove(cs)
    tree.write(dest, encoding="utf-8", xml_declaration=True, pretty_print=True)
    return kept


def main(corpus):
    rows = list(csv.DictReader(open(os.path.join(corpus, "manifest.csv"), encoding="utf-8")))
    shutil.rmtree(os.path.join(corpus, "input"), ignore_errors=True)  # input/ is fully derived: rebuild it
    index = []
    for r in rows:
        if r["role"] != "input":
            continue
        src = os.path.join(corpus, r["file"])
        out_dir = os.path.join(corpus, "input", r["system"])
        os.makedirs(out_dir, exist_ok=True)
        base, ext = os.path.splitext(os.path.basename(src))
        outs = []
        transform = r.get("transform", "")
        if transform == "split_openelis_manual_parts" or (not transform and r["id"] == "OE-MAN-01"):
            outs = split_manual(src, out_dir, r["id"])
        elif transform == "filter_liquibase_lab_tables" or (not transform and r["id"].startswith("OMRS-SCH-01")):
            dest = os.path.join(out_dir, base + ".lab-tables.xml")
            n = filter_liquibase(src, dest)
            outs = [(dest, f"liquibase-filter:{n} changeSets")]
        elif transform == "convert_html_to_markdown" or (not transform and ext in (".xhtml", ".html")):
            dest = os.path.join(out_dir, base + ".md")
            # Generated schema pages (OpenEMR's SchemaSpy export) are mostly layout markup:
            # drop raw HTML so only the table content remains (column, type, size, default, comment).
            target = "gfm-raw_html" if r["id"].startswith("OEMR-SCH") else "gfm"
            subprocess.run(["pandoc", "-f", "html", "-t", target, "--wrap=none", src, "-o", dest], check=True)
            outs = [(dest, f"pandoc:html->{target}")]
        elif transform in ("copy", "copy_as_markdown") or not transform:  # source artefact copied unchanged
            # .mdx is read as Markdown; OpenEMR PHP help text remains inside xlt() calls.
            dest = os.path.join(out_dir, base + (".md" if ext == ".mdx" or transform == "copy_as_markdown" else ext))
            with open(src, "rb") as a, open(dest, "wb") as b:
                b.write(a.read())
            outs = [(dest, "copy")]
        else:
            sys.exit(f"Unsupported transform {transform!r} for {r['id']}")
        split = len(outs) > 1
        for dest, how in outs:
            aid = os.path.splitext(os.path.basename(dest))[0] if split else r["id"]
            index.append({
                "artefact_id": aid, "index_file": os.path.relpath(dest, corpus), "source_id": r["id"],
                "system": r["system"], "kind": r["kind"], "coverage": r.get("coverage", ""),
                "uri": r.get("uri", ""), "revision": r["commit"] or r["ref"],
                "describes_version": r.get("describes_version", ""),
                # parts of one split document are one witness: they share a group
                "source_group": r.get("source_group", "") or (r["id"] if split else ""),
                "supersedes": "", "amends": "",
                "transform": how, "words": words(dest), "sha256": sha256(dest), "notes": r["notes"]})

    ids = {i["artefact_id"] for i in index}
    for i in index:
        for field, rel in (("supersedes", SUPERSEDES), ("amends", AMENDS)):
            targets = [x for x in rel.get(i["artefact_id"], []) if x in ids]
            missing = [x for x in rel.get(i["artefact_id"], []) if x not in ids]
            if missing:
                print(f"warning: {i['artefact_id']} {field} {missing}, not in the index")
            i[field] = " ".join(targets)

    with open(os.path.join(corpus, "index-manifest.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(index[0].keys()), extrasaction="ignore")
        w.writeheader()
        w.writerows(index)
    for s in sorted({i["system"] for i in index}):
        n = sum(int(i["words"]) for i in index if i["system"] == s)
        print(f"{s:9} {sum(i['system'] == s for i in index):3} files  ~{n:,} words")
    print(f"Index manifest: {corpus}/index-manifest.csv")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
