#!/usr/bin/env python3
"""Write NOTICE.md: where every third-party file in the PUBLIC repository comes from, and its licence.

Usage:  python3 make_notice.py <corpus-dir> <output NOTICE.md>

Covers the files the public repository distributes (roles input and input-meta). Held-out and
evaluation files live in the closed repository and are not listed here as distributed.
Licence texts are in <corpus-dir>/licences/ (copied by fetch_corpus.py).
"""
import csv, os, sys


def main(corpus, out):
    rows = list(csv.DictReader(open(os.path.join(corpus, "manifest.csv"), encoding="utf-8")))
    public = [r for r in rows if r["role"] in ("input", "input-meta")]
    gh = {}
    manual = []
    for r in public:
        if r["commit"]:
            gh.setdefault((r["repo"], r["ref"], r["commit"], r["licence"]), []).append(r)
        else:
            manual.append(r)
    lines = ["# Notice: third-party content in this repository", "",
             "This repository redistributes selected files from the sources below, unchanged in "
             "`corpus/domains/<domain>/input-raw/` and converted in format only in "
             "`corpus/domains/<domain>/input/`. Each file keeps the licence of its source. "
             "Licence texts are in `corpus/licences/`. The exact upstream location of every file, at the pinned "
             "commit, is in the `uri` column of `corpus/manifest.csv`.", "",
             "## From GitHub repositories", "",
             "| Repository | Pin | Commit | Licence | Files | Licence text |", "|---|---|---|---|---|---|"]
    for (repo, ref, commit, lic), rs in sorted(gh.items()):
        name = repo.replace("/", "__") + ".txt"
        path = os.path.join(corpus, "licences", name)
        link = os.path.relpath(path, os.path.dirname(os.path.abspath(out))) if os.path.isabs(path) else \
            os.path.relpath(os.path.abspath(path), os.path.dirname(os.path.abspath(out)))
        lt_cell = f"[{name}]({link.replace(os.sep, '/')})" if os.path.exists(path) else "missing"
        lines.append(f"| [{repo}](https://github.com/{repo}) | {ref} | `{commit[:10]}` | {lic} | {len(rs)} | {lt_cell} |")
    if manual:
        lines += ["", "## Fetched by hand (wiki snapshots, FHIR package files, database dumps)", "",
                  "| Id | Source | Revision | Licence |", "|---|---|---|---|"]
        for r in sorted(manual, key=lambda r: r["id"]):
            lines.append(f"| {r['id']} | {r['uri'] or r['repo']} | {r['ref']} | {r['licence']} |")
        if any(r["licence"] in ("", "CHECK") for r in manual):
            lines += ["", "**Some licences are still marked CHECK. Fill them in before the next release.**"]
    lines += ["", "Held-out and evaluation files are kept in a separate, closed repository and are not "
                  "distributed here. `corpus/manifest.csv` lists their names, upstream links and sha256 hashes.", ""]
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"{out}: {len(gh)} repositories, {len(public) - len(manual)} files from GitHub, {len(manual)} fetched by hand")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
