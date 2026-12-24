#!/usr/bin/env python3
"""Load the input corpus XMI with its Ecore and check it against the index manifest."""
import argparse
import csv
import os
import sys

from pyecore.ecore import EObject
from pyecore.notification import Kind, Notification
from pyecore.resources import ResourceSet, URI
from pyecore.valuecontainer import EAbstractSet


def patch_pyecore_notify_literal_collision():
    """Avoid PyEcore 0.15.2's collision with the core enum literal `notify`."""
    def add(self, value, update_opposite=True):
        self.check(value)
        if self.is_ref:
            self._update_container(value)
            if update_opposite:
                self._update_opposite(value, self.owner)
        super(EAbstractSet, self).add(value)
        EObject.notify(self.owner, Notification(new=value, feature=self.feature, kind=Kind.ADD))
        self.owner._isset[self.feature] = None

    EAbstractSet.add = add
    EAbstractSet.append = add


def fail(message):
    sys.exit(f"XMI validation failed: {message}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus", help="corpus directory")
    parser.add_argument("--ecore", required=True, help="core metamodel .ecore file")
    parser.add_argument("--name", default="corpus-poc-v1")
    args = parser.parse_args()

    patch_pyecore_notify_literal_collision()
    ecore_path = os.path.abspath(args.ecore)
    xmi_path = os.path.abspath(os.path.join(args.corpus, args.name + ".xmi"))
    index_path = os.path.join(args.corpus, "index-manifest.csv")

    resource_set = ResourceSet()
    metamodel_resource = resource_set.get_resource(URI(ecore_path))
    if len(metamodel_resource.contents) != 1:
        fail("Ecore must have exactly one root EPackage")
    package = metamodel_resource.contents[0]
    if package.nsURI != "http://fame/core/2.0":
        fail(f"unexpected core nsURI {package.nsURI!r}")
    resource_set.metamodel_registry[package.nsURI] = package

    resource = resource_set.get_resource(URI(xmi_path))
    if len(resource.contents) != 1:
        fail("XMI must have exactly one root object")
    root = resource.contents[0]
    if root.eClass.name != "ArtefactCorpus":
        fail(f"root type is {root.eClass.name!r}, expected 'ArtefactCorpus'")

    with open(index_path, newline="", encoding="utf-8") as source:
        expected = list(csv.DictReader(source))
    actual = list(root.artefacts)
    if len(actual) != len(expected):
        fail(f"XMI has {len(actual)} artefacts; index manifest has {len(expected)}")

    by_id = {artefact.id: artefact for artefact in actual}
    if len(by_id) != len(actual):
        fail("XMI contains duplicate artefact IDs")
    if set(by_id) != {row["artefact_id"] for row in expected}:
        fail("XMI artefact IDs do not match index-manifest.csv")

    for row in expected:
        artefact = by_id[row["artefact_id"]]
        for xmi_name, manifest_name in (("uri", "uri"), ("describesVersion", "describes_version"),
                                        ("revision", "revision"), ("sourceGroup", "source_group")):
            if (getattr(artefact, xmi_name) or "") != row.get(manifest_name, ""):
                fail(f"{row['artefact_id']} {xmi_name} does not match the index manifest")
        kind = artefact.kind.name if hasattr(artefact.kind, "name") else str(artefact.kind)
        if kind != row["kind"]:
            fail(f"{row['artefact_id']} kind {kind!r} does not match {row['kind']!r}")
        coverage = artefact.coverage.name if hasattr(artefact.coverage, "name") else str(artefact.coverage)
        if coverage != row["coverage"]:
            fail(f"{row['artefact_id']} coverage {coverage!r} does not match {row['coverage']!r}")
        for relation in ("supersedes", "amends"):
            expected_ids = set(row.get(relation, "").split())
            actual_ids = {target.id for target in getattr(artefact, relation)}
            if actual_ids != expected_ids:
                fail(f"{row['artefact_id']} {relation} references do not match the index manifest")

    print(f"XMI conforms to {package.name} ({package.nsURI}): {len(actual)} SourceArtefacts validated")


if __name__ == "__main__":
    main()
