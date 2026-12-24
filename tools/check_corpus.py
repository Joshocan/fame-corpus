#!/usr/bin/env python3
"""Leakage and consistency checks before the corpus is frozen.

Usage:  python3 check_corpus.py <domain-corpus-dir> [--heldout-manifest <private-path>]

1. No file the pipeline may index sits under heldout/.
2. No indexed file is byte-identical to a held-out file.
3. Every file in input/ is listed in index-manifest.csv and every file in input-raw/ in manifest.csv,
   and every sha256 still matches.
4. Partner-system mentions in the input (possible integration notes): listed for a human decision.
5. Citation fields: every indexed artefact has an id, uri, revision, kind and coverage; no input is
   crossCutting; parts of one split document share a group; supersedes and amends point at indexed
   artefacts, amendments share their base's group, and neither relation has a cycle.
Exit code 1 if checks 1, 2, 3 or 5 fail. Check 4 never fails; it writes partner-mentions.csv for review.
"""
import argparse, csv, hashlib, os, re, sys

PARTNER = {  # mentions of ANOTHER system inside one system's input
    "openmrs": re.compile(r"open\s?elis|\bELIS\b|open\s?emr", re.I),
    "openelis": re.compile(r"open\s?mrs|isant[eé]\s?plus|bahmni|open\s?emr", re.I),
    "openemr": re.compile(r"open\s?mrs|open\s?elis|bahmni", re.I),
}


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main(corpus, heldout_manifest=None):
    ok = True
    idx = list(csv.DictReader(open(os.path.join(corpus, "index-manifest.csv"), encoding="utf-8")))
    man = list(csv.DictReader(open(os.path.join(corpus, "manifest.csv"), encoding="utf-8")))
    heldout_rows = []
    if heldout_manifest:
        heldout_rows = list(csv.DictReader(open(heldout_manifest, encoding="utf-8")))

    # 1
    bad = [i["index_file"] for i in idx if i["index_file"].startswith("heldout")]
    print(f"[1] indexed files under heldout/: {len(bad)}")
    ok &= not bad

    # 2
    held = {m["sha256"]: m["id"] for m in heldout_rows if m.get("role") == "heldout"}
    clash = [(i["index_file"], held[i["sha256"]]) for i in idx if i["sha256"] in held]
    print(f"[2] indexed files identical to a held-out file: {len(clash)}")
    for c in clash:
        print("    ", c)
    ok &= not clash

    # 3
    listed = {i["index_file"] for i in idx}
    on_disk = {os.path.relpath(os.path.join(r, f), corpus)
               for r, _, fs in os.walk(os.path.join(corpus, "input")) for f in fs}
    stray, changed = on_disk - listed, [i["index_file"] for i in idx if sha256(os.path.join(corpus, i["index_file"])) != i["sha256"]]
    raw_listed = {m["file"] for m in man if m["role"] == "input"}
    raw_disk = {os.path.relpath(os.path.join(r, f), corpus)
                for r, _, fs in os.walk(os.path.join(corpus, "input-raw")) for f in fs}
    stray |= raw_disk - raw_listed
    changed += [m["file"] for m in man if m["role"] == "input" and os.path.exists(os.path.join(corpus, m["file"]))
                and sha256(os.path.join(corpus, m["file"])) != m["sha256"]]
    print(f"[3] unlisted files in input/ or input-raw/: {len(stray)}; files changed since fetch or extraction: {len(changed)}")
    for s in sorted(stray) + changed:
        print("    ", s)
    ok &= not stray and not changed

    # 4
    hits = []
    for i in idx:
        pat = PARTNER.get(i["system"])
        if not pat:
            continue
        for n, line in enumerate(open(os.path.join(corpus, i["index_file"]), encoding="utf-8", errors="ignore"), 1):
            if pat.search(line):
                hits.append({"index_file": i["index_file"], "line": n, "text": line.strip()[:200], "decision": ""})
    # keep decisions already written in an earlier run (matched on file and line text)
    ppath = os.path.join(corpus, "partner-mentions.csv")
    if os.path.exists(ppath):
        old = {(r["index_file"], r["text"]): r["decision"] for r in csv.DictReader(open(ppath, encoding="utf-8"))}
        for h in hits:
            h["decision"] = old.get((h["index_file"], h["text"]), "")
    with open(ppath, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["index_file", "line", "text", "decision"])
        w.writeheader()
        w.writerows(hits)
    files = sorted({h["index_file"] for h in hits})
    print(f"[4] partner mentions to review: {len(hits)} lines in {len(files)} files -> partner-mentions.csv")
    for fl in files:
        print(f"     {sum(h['index_file'] == fl for h in hits):3}  {fl}")

    # 5
    problems = []
    by_id = {}
    for i in idx:
        if i["artefact_id"] in by_id:
            problems.append(f"duplicate artefact id {i['artefact_id']}")
        by_id[i["artefact_id"]] = i
        for f in ("artefact_id", "uri", "revision", "kind", "coverage"):
            if not i.get(f):
                problems.append(f"{i['artefact_id'] or i['index_file']}: empty {f}")
        if i.get("coverage") == "crossCutting":
            problems.append(f"{i['artefact_id']}: input artefact is crossCutting (rule R1)")
    for sid in {i["source_id"] for i in idx}:
        parts = [i for i in idx if i["source_id"] == sid]
        if len(parts) > 1 and (len({p["source_group"] for p in parts}) != 1 or not parts[0]["source_group"]):
            problems.append(f"{sid}: split parts do not share one source_group")
    rel = {f: {i["artefact_id"]: i[f].split() for i in idx if i.get(f)} for f in ("supersedes", "amends")}
    for f, edges in rel.items():
        for a, targets in edges.items():
            for b in targets:
                if b not in by_id:
                    problems.append(f"{a} {f} {b}: target not indexed")
                elif f == "amends" and (not by_id[a]["source_group"] or by_id[a]["source_group"] != by_id[b]["source_group"]):
                    problems.append(f"{a} amends {b}: not in the same source_group")
        def reach(start, seen=None):
            seen = set() if seen is None else seen
            for n in edges.get(start, []):
                if n not in seen:
                    seen.add(n)
                    reach(n, seen)
            return seen
        for a in edges:
            if a in reach(a):
                problems.append(f"{f} cycle through {a}")
    print(f"[5] citation-field problems: {len(problems)}")
    for pr in problems:
        print("    ", pr)
    ok &= not problems

    print("\nRESULT:", "PASS (checks 1-3, 5)" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus", help="domain corpus directory")
    parser.add_argument("--heldout-manifest", help="private manifest used to check held-out hashes")
    args = parser.parse_args()
    main(args.corpus, args.heldout_manifest)
