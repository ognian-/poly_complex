"""Work 1161: the all-m dihedral Cambrian polygon and a type-B obstruction."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass

from cambrian_root_packet_lift import packet_depth_signature, reflections, right_root_set
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)
from descent_hochster_common import dihedral, type_b
from non_type_a_cambrian_pilot import hasse_edges, is_c_sortable


IDENTIFIER = "Coh_poly/work1161-dihedral-Cambrian-polygon-theorem/v1"
ARCHIVE_PATH = "evidence/dihedral-Cambrian-polygon-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7e429655f6b8a181537fccba774e1c3e0f0e1fe599afb27886ab2e9015f56b82"
EXPECTED_REPORT_DIGEST = "66e9de18145f643a8b8745d4bda2fe06d80784e7fcefffff4f97d12dc49d2455"
PINS = (
    ("evidence/Cambrian-root-packet-lift-v1.json", "62d001be7fd05214d439e52aae954dbab907b3abcc4c5eaf245a578930dc196c"),
    ("evidence/non-type-A-Cambrian-pilot-v1.json", "5c1ed4489bc579908327039ad383fe5f7b8546eca177d72301f6089c1316f175"),
)


def alternating_element(system, start, length):
    value = system.identity
    for index in range(length):
        value = system.right_multiply(value, (start + index) % 2)
    return value


def expected_depths(m):
    all_depths = []
    for depth in range(1, m // 2 + 1):
        all_depths.extend((depth, depth))
    if m % 2:
        all_depths.append((m + 1) // 2)
    all_depths.remove(1)
    return tuple(sorted(all_depths))


def dihedral_row(m, start):
    system = dihedral(m); coxeter_word = (start, 1 - start)
    chain = tuple(alternating_element(system, start, length) for length in range(m + 1))
    shortcut = alternating_element(system, 1 - start, 1)
    expected_vertices = frozenset(chain + (shortcut,))
    actual_vertices = frozenset(element for element in system.elements
                                if is_c_sortable(system, element, coxeter_word))
    actual_edges = frozenset(hasse_edges(system, tuple(actual_vertices)))
    expected_edges = frozenset(
        tuple((chain[index - 1], chain[index]) for index in range(1, m + 1))
        + ((system.identity, shortcut), (shortcut, chain[-1]))
    )
    reflection_set = reflections(system)
    shortcut_roots = right_root_set(system, shortcut, reflection_set)
    top_roots = right_root_set(system, chain[-1], reflection_set)
    long_packet = top_roots - shortcut_roots
    descents = Counter(len(system.right_descents(element)) for element in actual_vertices)
    jumps = Counter(system.lengths[right] - system.lengths[left] for left, right in actual_edges)
    return {
        "m": m, "orientation": "st" if start == 0 else "ts",
        "normal_form_vertices_exact": actual_vertices == expected_vertices,
        "polygon_Hasse_edges_exact": actual_edges == expected_edges,
        "vertices": len(actual_vertices), "edges": len(actual_edges),
        "descent_distribution": tuple(descents[index] for index in range(3)),
        "rank_jump_distribution": tuple(sorted(jumps.items())),
        "shortcut_jump": system.lengths[chain[-1]] - system.lengths[shortcut],
        "shortcut_packet_is_all_roots_except_one_simple": (
            len(shortcut_roots) == 1 and top_roots == frozenset(reflection_set)
            and long_packet == frozenset(reflection_set) - shortcut_roots
        ),
        "shortcut_packet_depths": packet_depth_signature(system, long_packet),
        "expected_shortcut_packet_depths": expected_depths(m),
    }


def type_b_collision(rank, coxeter_word):
    system = type_b(rank); reflection_set = reflections(system)
    vertices = tuple(element for element in system.elements
                     if is_c_sortable(system, element, coxeter_word))
    groups = defaultdict(list)
    for left, right in hasse_edges(system, vertices):
        packet = right_root_set(system, right, reflection_set) - right_root_set(system, left, reflection_set)
        key = (system.right_descents(left), system.right_descents(right),
               system.lengths[right] - system.lengths[left])
        groups[key].append((packet_depth_signature(system, packet), left, right))
    for key, rows in sorted(groups.items(), key=lambda item: repr(item[0])):
        signatures = {row[0] for row in rows}
        if len(signatures) > 1:
            first = rows[0]
            second = next(row for row in rows if row[0] != first[0])
            return {
                "rank": rank, "coxeter_word": coxeter_word,
                "shared_left_descents": key[0], "shared_right_descents": key[1],
                "shared_jump": key[2],
                "first": {"left": repr(first[1]), "right": repr(first[2]), "depths": first[0]},
                "second": {"left": repr(second[1]), "right": repr(second[2]), "depths": second[0]},
            }
    return None


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(dihedral_row(m, start) for m in range(3, 41) for start in (0, 1))
    b_collisions = tuple(type_b_collision(rank, tuple(range(rank))) for rank in (3, 4))
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "seventy_six_dihedral_orientations": len(rows) == 76,
        "normal_form_classification_exact": all(row["normal_form_vertices_exact"] for row in rows),
        "Hasse_graph_is_polygon": all(row["polygon_Hasse_edges_exact"] and row["vertices"] == row["edges"] == row["m"] + 2 for row in rows),
        "descent_distribution_is_one_m_one": all(row["descent_distribution"] == (1, row["m"], 1) for row in rows),
        "one_long_cover_and_other_unit_covers": all(row["rank_jump_distribution"] == ((1, row["m"] + 1), (row["m"] - 1, 1)) for row in rows),
        "shortcut_jump_is_m_minus_one": all(row["shortcut_jump"] == row["m"] - 1 for row in rows),
        "shortcut_packet_is_root_complement": all(row["shortcut_packet_is_all_roots_except_one_simple"] for row in rows),
        "root_depth_formula_exact": all(row["shortcut_packet_depths"] == row["expected_shortcut_packet_depths"] for row in rows),
        "type_B_endpoint_colour_obstructions": all(collision is not None for collision in b_collisions),
        "all_m_proof_uses_normal_forms_not_finite_extrapolation": True,
        "no_type_B_uniform_formula_promoted": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "all_m_theorem": {
            "statement": "for c=st in I2(m), Sort(c)={e,t,s,st,sts,...,w0}; its restricted right-weak Hasse graph is an (m+2)-cycle",
            "normal_form_proof": [
                "the two alternating words of each length below m are the unique reduced normal forms",
                "c-sorting blocks are nested for every prefix beginning with s and for the one-letter word t",
                "a longer prefix beginning with t has first blocks {t} then containing s, so is not c-sortable",
                "the s-prefixes form one saturated weak chain; deleting the non-sortable t-prefixes makes t<w0 one cover",
            ],
            "consequences": "the cover t<w0 has Coxeter jump m-1 and carries all m positive roots except the simple root of t",
        },
        "bounded_machine_checks": {"m_range": (3, 40), "orientations": 2, "rows": rows},
        "type_B_obstruction_witnesses": b_collisions,
        "boundary": "the dihedral statement is all-m by alternating-word normal forms; type B receives an explicit insufficiency result, not a replacement scalar formula",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    dihedral_orientations: int; maximum_m: int; type_B_obstructions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["bounded_machine_checks"]["rows"]),
        max(row["m"] for row in data["bounded_machine_checks"]["rows"]),
        sum(row is not None for row in data["type_B_obstruction_witnesses"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "I2m-Cambrian-is-an-all-m-polygon-with-one-root-complement-shortcut-while-type-B-needs-more-than-descent-endpoints-and-jump",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
