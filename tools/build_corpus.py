#!/usr/bin/env python3
"""Build one or all configured domain corpora from their YAML catalogues."""
import argparse
import csv
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml


DOMAIN_FIELDS = ["id", "system", "role", "kind", "coverage", "repo", "ref", "commit", "path",
                 "uri", "file", "bytes", "sha256", "licence", "retrieved", "describes_version",
                 "source_group", "notes", "transform"]
ROOT_FIELDS = ["domain"] + DOMAIN_FIELDS


def fail(message):
    raise SystemExit(f"build stopped: {message}")


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as source:
        for chunk in iter(lambda: source.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_catalog(path):
    with open(path, encoding="utf-8") as source:
        catalog = yaml.safe_load(source)
    if not isinstance(catalog, dict) or catalog.get("schema_version") != 1:
        fail(f"{path}: unsupported or missing schema_version")
    domain = catalog.get("domain")
    if not isinstance(domain, str) or not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", domain):
        fail(f"{path}: invalid domain slug {domain!r}")
    if catalog.get("status") == "planned":
        return catalog
    artifacts = catalog.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts:
        fail(f"{path}: no artefacts configured")
    seen = set()
    for artifact in artifacts:
        aid = artifact.get("id")
        if not aid or aid in seen:
            fail(f"{path}: missing or duplicate artefact id {aid!r}")
        seen.add(aid)
        for field in ("system", "role", "kind", "coverage", "file", "expected_sha256", "licence", "transform"):
            if artifact.get(field) in (None, ""):
                fail(f"{path}: {aid} has no {field}")
        if artifact["licence"] == "CHECK":
            fail(f"{path}: {aid} has unresolved licence")
        if artifact.get("decision") in ("pending", "undecided"):
            fail(f"{path}: {aid} has unresolved scope decision")
        relative = Path(artifact["file"])
        if relative.is_absolute() or ".." in relative.parts:
            fail(f"{path}: unsafe file path for {aid}: {relative}")
        source = artifact.get("source") or {}
        if source.get("type") not in ("git", "manual"):
            fail(f"{path}: {aid} source.type must be 'git' or 'manual'")
        if source["type"] == "git" and not all(source.get(k) for k in ("repo", "commit", "path")):
            fail(f"{path}: {aid} git source needs repo, commit, and path")
    return catalog


def git_source_bytes(corpus_root, domain, artifact):
    source = artifact["source"]
    repo = source["repo"]
    cache_name = repo.replace("/", "__")
    cache = os.path.join(corpus_root, "_sources", domain, cache_name)
    os.makedirs(cache, exist_ok=True)
    if not os.path.isdir(os.path.join(cache, ".git")):
        subprocess.run(["git", "init", "-q", cache], check=True)
        subprocess.run(["git", "-C", cache, "remote", "add", "origin", f"https://github.com/{repo}.git"], check=True)
    subprocess.run(["git", "-C", cache, "fetch", "-q", "--depth", "1", "origin", source["commit"]], check=True)
    fetched = subprocess.run(["git", "-C", cache, "rev-parse", "FETCH_HEAD"], check=True,
                             capture_output=True, text=True).stdout.strip()
    if fetched != source["commit"]:
        fail(f"{artifact['id']}: fetched {fetched}, expected {source['commit']}")
    return subprocess.run(["git", "-C", cache, "show", f"{source['commit']}:{source['path']}"],
                          check=True, capture_output=True).stdout


def artifact_row(domain, artifact, corpus_root, domain_root, fetch):
    relfile = artifact["file"]
    target = os.path.join(domain_root, relfile)
    source = artifact["source"]
    if fetch and source["type"] == "git":
        data = git_source_bytes(corpus_root, domain, artifact)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "wb") as output:
            output.write(data)
    if not os.path.isfile(target):
        fail(f"{artifact['id']}: missing local artefact {target}; add the pinned manual snapshot or enable fetching")
    actual_size = os.path.getsize(target)
    actual_hash = sha256(target)
    if actual_size != int(artifact.get("expected_bytes", actual_size)):
        fail(f"{artifact['id']}: size {actual_size} differs from catalogue {artifact['expected_bytes']}")
    if actual_hash != artifact["expected_sha256"]:
        fail(f"{artifact['id']}: sha256 {actual_hash} differs from catalogue")
    return {
        "id": artifact["id"], "system": artifact["system"], "role": artifact["role"],
        "kind": artifact["kind"], "coverage": artifact["coverage"],
        "repo": source.get("repo", source.get("uri", "")), "ref": source.get("ref", ""),
        "commit": source.get("commit", ""), "path": source.get("path", ""),
        "uri": source.get("uri", ""), "file": relfile, "bytes": actual_size,
        "sha256": actual_hash, "licence": artifact["licence"], "retrieved": artifact.get("retrieved", ""),
        "describes_version": artifact.get("describes_version", ""),
        "source_group": artifact.get("source_group", ""), "notes": artifact.get("notes", ""),
        "transform": artifact["transform"], "domain": domain,
    }


def write_csv(path, rows, fields):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run_python(script, *args):
    subprocess.run([sys.executable, script, *args], check=True)


def build_domain(repo_root, corpus_root, catalog, fetch, allow_unresolved):
    domain = catalog["domain"]
    domain_root = os.path.join(corpus_root, "domains", domain)
    rows = [artifact_row(domain, a, corpus_root, domain_root, fetch) for a in catalog["artifacts"]]
    write_csv(os.path.join(domain_root, "manifest.csv"), rows, DOMAIN_FIELDS)
    run_python(os.path.join(repo_root, "tools", "extract_corpus.py"), domain_root)
    check_args = [domain_root]
    heldout_manifest = os.path.join(corpus_root, "heldout", "manifest.csv")
    if os.path.isfile(heldout_manifest):
        check_args.extend(["--heldout-manifest", heldout_manifest])
    run_python(os.path.join(repo_root, "tools", "check_corpus.py"), *check_args)
    if not allow_unresolved:
        mentions = os.path.join(domain_root, "partner-mentions.csv")
        with open(mentions, newline="", encoding="utf-8") as source:
            unresolved = [r for r in csv.DictReader(source) if not r.get("decision", "").strip()]
        if unresolved:
            fail(f"{domain}: {len(unresolved)} partner-system mentions need decisions in {mentions}")
    run_python(os.path.join(repo_root, "tools", "make_corpus_xmi.py"), domain_root,
               "--nsuri", "http://fame/core/2.0", "--prefix", "famecore", "--input-only")
    run_python(os.path.join(repo_root, "tools", "validate_corpus_xmi.py"), domain_root,
               "--ecore", os.path.join(repo_root, "metamodel", "core.ecore"))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus", help="corpus root containing catalog/ and domains/")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--domain", help="build one selected domain")
    group.add_argument("--all", action="store_true", help="build every configured, non-empty domain")
    parser.add_argument("--no-fetch", action="store_true", help="use existing pinned raw files without network access")
    parser.add_argument("--allow-unresolved-partner-mentions", action="store_true",
                        help="write build outputs even when partner-mentions.csv has blank decisions")
    args = parser.parse_args()

    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    corpus_root = os.path.abspath(args.corpus)
    catalog_dir = os.path.join(corpus_root, "catalog")
    catalog_files = sorted(f for f in os.listdir(catalog_dir) if f.endswith((".yaml", ".yml")))
    catalogs = [load_catalog(os.path.join(catalog_dir, f)) for f in catalog_files]
    selected = [c for c in catalogs if c.get("status") != "planned" and c.get("artifacts")]
    if args.domain:
        selected = [c for c in selected if c["domain"] == args.domain]
        if not selected:
            fail(f"no configured artefacts for domain {args.domain!r}")
    if args.all and not selected:
        fail("no configured domain catalogues have artefacts")

    all_rows = []
    for catalog in selected:
        all_rows.extend(build_domain(repo_root, corpus_root, catalog, not args.no_fetch,
                                     args.allow_unresolved_partner_mentions))

    # The public root manifest is the cross-domain provenance register for public artefacts.
    # Held-out metadata belongs in the private workspace and is never copied here.
    root_manifest = os.path.join(corpus_root, "manifest.csv")
    old_rows = []
    if os.path.exists(root_manifest):
        with open(root_manifest, newline="", encoding="utf-8") as source:
            old_rows = list(csv.DictReader(source))
    configured = {r["id"] for r in all_rows}
    old_other = [r for r in old_rows if r.get("role") in ("input", "input-meta") and r.get("id") not in configured]
    combined = []
    for row in all_rows:
        item = dict(row)
        item["file"] = os.path.join("domains", item["domain"], item["file"]).replace(os.sep, "/")
        combined.append(item)
    combined.extend(old_other)
    dedup = {}
    for row in combined:
        dedup[(row.get("domain", "healthcare"), row["id"])] = row
    write_csv(root_manifest, sorted(dedup.values(), key=lambda r: (r.get("domain", ""), r["id"])), ROOT_FIELDS)
    print(f"Root manifest updated: {root_manifest} ({len(dedup)} artefacts)")


if __name__ == "__main__":
    main()
