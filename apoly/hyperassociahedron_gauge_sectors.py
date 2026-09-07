"""Work 1787: connected witness sectors refine quotient gauge orbits."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import examples
from hyperassociahedron_pentagon import TREES, histories, source_history

IDENTIFIER = "Coh_poly/work1787-hyperassociahedron-gauge-sectors/v1"
ARCHIVE_PATH = "evidence/hyperassociahedron-gauge-sectors-v1.json"


def source_components(field, leaves, output):
    sources = tuple(values for values in product(*(field.classes[x] for x in leaves))
                    if field.class_of(sum(values)) == output)
    by_history = {}
    for values in sources:
        for i, tree in enumerate(TREES):
            by_history.setdefault((i, source_history(field, tree, values)[1]), []).append(values)
    adjacency = {values: set() for values in sources}
    for fibre in by_history.values():
        for values in fibre:
            adjacency[values].update(fibre)
    seen = set(); components = []
    for values in sources:
        if values in seen:
            continue
        component = {values}; seen.add(values); stack = [values]
        while stack:
            current = stack.pop()
            for neighbour in adjacency[current]:
                if neighbour not in seen:
                    seen.add(neighbour); component.add(neighbour); stack.append(neighbour)
        components.append(frozenset(component))
    return tuple(components)


def orbit(field, values):
    return frozenset(tuple((g * x) % field.prime for x in values) for g in field.subgroup)


def payload():
    field = examples()[1]; n = len(field.classes)
    disconnected = []; orbit_containment_failures = 0; profile = Counter()
    for leaves in product(range(n), repeat=4):
        outputs = {z for tree in TREES for z, _ in histories(field, tree, leaves)}
        for output in outputs:
            components = source_components(field, leaves, output)
            for component in components:
                for values in component:
                    orbit_containment_failures += int(not orbit(field, values) <= component)
            if len(components) > 1:
                orbit_counts = []
                for component in components:
                    canonical_orbits = {min(orbit(field, values)) for values in component}
                    orbit_counts.append(len(canonical_orbits))
                profile[tuple(sorted(orbit_counts))] += 1
                if len(disconnected) < 6:
                    disconnected.append({
                        "leaves": leaves, "output": output,
                        "component_sizes": tuple(len(c) for c in components),
                        "gauge_orbits_per_component": tuple(orbit_counts),
                    })
    checks = {
        "global_gauge_orbits_stay_in_components": orbit_containment_failures == 0,
        "one_hundred_twenty_disconnected_panels": sum(profile.values()) == 120,
        "seventy_five_are_two_single_orbit_sectors": profile[(1, 1)] == 75,
        "forty_five_have_one_and_two_orbit_sectors": profile[(1, 2)] == 45,
        "components_can_strictly_exceed_gauge_orbits": (1, 2) in profile,
        "H0_is_not_just_global_gauge_count": len(profile) == 2,
        "six_specimens_retained": len(disconnected) == 6,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "model": "F7/{+-1} four-input hyperassociahedron",
        "disconnected_profile": tuple((key, count) for key, count in sorted(profile.items())),
        "specimens": tuple(disconnected),
        "theorem": "global subgroup scaling fixes all quotient partial-sum histories, so each gauge orbit lies in one witness component",
        "strictness": "a connected component may contain multiple global gauge orbits; H0 is a relative-history sector, not merely the gauge quotient",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    disconnected_panels: int; component_profiles: int; specimens: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        sum(count for _, count in data["disconnected_profile"]),
        len(data["disconnected_profile"]), len(data["specimens"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "witness-H0-records-relative-history-sectors-above-global-gauge", ""))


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

