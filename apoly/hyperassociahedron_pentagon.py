"""Work 1784: the five hyperaddition bracketings share a source-tuple apex."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import examples

IDENTIFIER = "Coh_poly/work1784-hyperassociahedron-pentagon/v1"
ARCHIVE_PATH = "evidence/hyperassociahedron-pentagon-v1.json"

TREES = (
    (((0, 1), 2), 3), ((0, 1), (2, 3)), (0, (1, (2, 3))),
    (0, ((1, 2), 3)), ((0, (1, 2)), 3),
)
NAMES = ("((ab)c)d", "(ab)(cd)", "a(b(cd))", "a((bc)d)", "(a(bc))d")


def histories(field, tree, leaves):
    if isinstance(tree, int):
        return frozenset({(leaves[tree], ())})
    rows = set()
    for left, lh in histories(field, tree[0], leaves):
        for right, rh in histories(field, tree[1], leaves):
            for output in field.add(left, right):
                rows.add((output, lh + rh + (output,)))
    return frozenset(rows)


def source_history(field, tree, values):
    if isinstance(tree, int):
        return values[tree], ()
    left, lh = source_history(field, tree[0], values)
    right, rh = source_history(field, tree[1], values)
    total = (left + right) % field.prime
    return total, lh + rh + (field.class_of(total),)


def census(field):
    n = len(field.classes); panels = 0; mismatches = 0; failures = 0
    profiles = Counter(); specimen = None
    for leaves in product(range(n), repeat=4):
        outputs = {output for tree in TREES for output, _ in histories(field, tree, leaves)}
        for root_output in outputs:
            panels += 1
            tuples = tuple(values for values in product(*(field.classes[x] for x in leaves))
                           if field.class_of(sum(values)) == root_output)
            counts = []
            for tree in TREES:
                target = {h for output, h in histories(field, tree, leaves)
                          if output == root_output}
                image = {source_history(field, tree, values)[1] for values in tuples}
                failures += int(target != image)
                counts.append(len(target))
            profile = tuple(counts); profiles[profile] += 1
            if len(set(profile)) > 1:
                mismatches += 1
                if specimen is None:
                    specimen = {"leaves": leaves, "root": root_output,
                                "history_cardinalities": profile,
                                "source_tuple_count": len(tuples)}
    return {
        "prime": field.prime, "panels": panels,
        "unequal_history_panels": mismatches,
        "common_apex_projection_failures": failures,
        "profile_distribution": tuple((profile, count) for profile, count in sorted(profiles.items())),
        "first_unequal_specimen": specimen,
    }


def payload():
    models = tuple(census(field) for field in examples()[1:])
    checks = {
        "five_pentagon_vertices": len(TREES) == len(NAMES) == 5,
        "F7_all_766_panels": models[0]["panels"] == 766,
        "F13_all_213_panels": models[1]["panels"] == 213,
        "source_tuple_apex_surjects_everywhere": all(
            row["common_apex_projection_failures"] == 0 for row in models),
        "F7_has_210_unequal_history_panels": models[0]["unequal_history_panels"] == 210,
        "F13_has_50_unequal_history_panels": models[1]["unequal_history_panels"] == 50,
        "both_have_nonbijective_history_boundary": all(
            row["unequal_history_panels"] > 0 for row in models),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pentagon_cycle": tuple(zip(NAMES, NAMES[1:] + NAMES[:1])),
        "models": models,
        "theorem": "for four quotient inputs and a fixed output, coherent source quadruples surject onto the histories of all five bracketings",
        "obstruction": "pentagon vertices can have unequal history cardinalities, so coherence is a multispan rather than five bijections",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    pentagon_vertices: int; panels: int; unequal_history_panels: int
    projection_failures: int; checks: int; passed: int; failures: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 5,
        sum(m["panels"] for m in data["models"]),
        sum(m["unequal_history_panels"] for m in data["models"]),
        sum(m["common_apex_projection_failures"] for m in data["models"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "hyperassociahedron-pentagon-is-filled-by-a-common-source-multispan", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

