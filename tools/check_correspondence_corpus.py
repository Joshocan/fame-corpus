#!/usr/bin/env python3
"""Check a stage-specific correspondence manifest and its normalized inputs.

Unlike check_corpus.py, this checker permits normative and crossCutting
coverage because those scopes are intended for correspondence construction.
It checks provenance and file consistency; it cannot detect patient data or
authorize framework access, so those remain explicit review/configuration work.
"""
import argparse
import csv
import hashlib
import os
import sys


ALLOWED_COVERAGE = {"system", "normative", "crossCutting"}
ALLOWED_KINDS = {
    "apiDoc", "schema", "requirement", "manual", "workflowDoc", "profile",
    "log", "terminology",
}


def fail(message):
    raise SystemExit(f"correspondence corpus check failed: {message}")


def read_csv(path):
    try:
        with open(path, newline="", encoding="utf-8") as source:
            return list(csv.DictReader(source))
    except OSError as error:
        fail(f"cannot read {path}: {error}")


def digest(path):
    value = hashlib.sha256()
    with open(path, "rb") as source:
        for chunk in iter(lambda: source.read(65536), b""):
            value.update(chunk)
    return value.hexdigest()


def safe_path(root, relative):
    if not relative or os.path.isabs(relative) or ".." in relative.split(os.sep):
        fail(f"unsafe or empty file path: {relative!r}")
    target = os.path.abspath(os.path.join(root, relative))
    if os.path.commonpath([root, target]) != root:
        fail(f"path escapes stage directory: {relative}")
    return target


def files_under(root, subdir):
    base = os.path.join(root, subdir)
    if not os.path.isdir(base):
        return set()
    return {
        os.path.relpath(os.path.join(directory, name), root)
        for directory, _, names in os.walk(base)
        for name in names
        if not name.startswith(".")
    }


def main(stage):
    stage = os.path.abspath(stage)
    manifest_path = os.path.join(stage, "manifest.csv")
    index_path = os.path.join(stage, "index-manifest.csv")
    manifest = read_csv(manifest_path)
    index = read_csv(index_path)
    if not manifest:
        fail("manifest.csv has no captured input rows yet")
    if not index:
        fail("index-manifest.csv has no normalized rows")

    source_ids = set()
    raw_expected = set()
    for row in manifest:
        aid = row.get("id", "")
        if not aid or aid in source_ids:
            fail(f"missing or duplicate source ID {aid!r}")
        source_ids.add(aid)
        if row.get("role") != "input":
            fail(f"{aid}: correspondence stage accepts role=input only")
        if row.get("kind") not in ALLOWED_KINDS:
            fail(f"{aid}: unsupported artefact kind {row.get('kind')!r}")
        if row.get("coverage") not in ALLOWED_COVERAGE:
            fail(f"{aid}: unsupported correspondence coverage {row.get('coverage')!r}")
        if not all(row.get(field) for field in ("uri", "licence", "retrieved", "transform", "bytes", "sha256")):
            fail(f"{aid}: incomplete URI, licence, retrieval date, transform, byte count, or SHA-256")
        if not (row.get("commit") or row.get("ref")):
            fail(f"{aid}: no pinned revision/ref")
        relative = row.get("file", "")
        if not relative.startswith("input-raw/"):
            fail(f"{aid}: raw source must be under input-raw/")
        raw_expected.add(relative)
        target = safe_path(stage, relative)
        if not os.path.isfile(target):
            fail(f"{aid}: missing raw source {relative}")
        if int(row["bytes"]) != os.path.getsize(target):
            fail(f"{aid}: raw byte count differs from manifest")
        if digest(target) != row["sha256"]:
            fail(f"{aid}: raw SHA-256 differs from manifest")

    if files_under(stage, "input-raw") != raw_expected:
        fail("input-raw files do not exactly match manifest.csv")

    index_ids = set()
    normalized_expected = set()
    for row in index:
        aid = row.get("artefact_id", "")
        if not aid or aid in index_ids:
            fail(f"missing or duplicate normalized artefact ID {aid!r}")
        index_ids.add(aid)
        if row.get("source_id") not in source_ids:
            fail(f"{aid}: source_id is absent from manifest.csv")
        if row.get("kind") not in ALLOWED_KINDS:
            fail(f"{aid}: unsupported artefact kind {row.get('kind')!r}")
        if row.get("coverage") not in ALLOWED_COVERAGE:
            fail(f"{aid}: unsupported correspondence coverage {row.get('coverage')!r}")
        if not all(row.get(field) for field in ("uri", "revision", "kind", "coverage", "sha256")):
            fail(f"{aid}: incomplete citation fields")
        relative = row.get("index_file", "")
        if not relative.startswith("input/"):
            fail(f"{aid}: normalized file must be under input/")
        normalized_expected.add(relative)
        target = safe_path(stage, relative)
        if not os.path.isfile(target):
            fail(f"{aid}: missing normalized file {relative}")
        if digest(target) != row["sha256"]:
            fail(f"{aid}: normalized SHA-256 differs from index manifest")

    if files_under(stage, "input") != normalized_expected:
        fail("input files do not exactly match index-manifest.csv")
    if {row["source_id"] for row in index} != source_ids:
        fail("every input source must produce at least one indexed artefact")

    print(f"Correspondence corpus checks pass: {len(source_ids)} sources, {len(index_ids)} indexed artefacts")
    print("Manual content review for patient data and framework stage access is still required.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", help="correspondence-stage corpus directory")
    main(parser.parse_args().stage)
