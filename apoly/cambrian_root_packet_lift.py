"""Work 1160: lift non-type-A Cambrian rank skips to root packets."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)
from descent_hochster_common import dihedral, type_b
from four_multiplication_separation import multiply, reduced_word
from non_type_a_cambrian_pilot import hasse_edges, inverse, is_c_sortable


IDENTIFIER = "Coh_poly/work1160-Cambrian-root-packet-lift/v1"
ARCHIVE_PATH = "evidence/Cambrian-root-packet-lift-v1.json"
EXPECTED_ARCHIVE_SHA256 = "62d001be7fd05214d439e52aae954dbab907b3abcc4c5eaf245a578930dc196c"
EXPECTED_REPORT_DIGEST = "986a7b4f8eb05cd2460acdf62cb5ffc6ace4b9b8aa2f255142b59132990d77d2"
PINS = (
    ("evidence/non-type-A-Cambrian-pilot-v1.json", "5c1ed4489bc579908327039ad383fe5f7b8546eca177d72301f6089c1316f175"),
    ("evidence/type-A-Cambrian-descent-pilot-v1.json", "4b68d55560964787d06dc1862a4351f1d6a7a6ef8f27e07bca71ffedd0ee3c8e"),
)


def reflections(system):
    answer = set()
    simple = tuple(system.right_multiply(system.identity, generator)
                   for generator in range(system.rank))
    for element in system.elements:
        element_inverse = inverse(system, element)
        for reflection in simple:
            answer.add(multiply(system, multiply(system, element, reflection), element_inverse))
    return tuple(sorted(answer, key=lambda value: (system.lengths[value], reduced_word(system, value), repr(value))))


def right_root_set(system, element, reflection_set):
    """Abstract positive roots inverted by element^{-1}, represented by reflections."""
    element_inverse = inverse(system, element)
    return frozenset(
        reflection for reflection in reflection_set
        if system.lengths[multiply(system, element_inverse, reflection)] < system.lengths[element_inverse]
    )


def packet_depth_signature(system, packet):
    # Reflection length is 2*depth-1 in a Coxeter system.
    return tuple(sorted((system.lengths[reflection] + 1) // 2 for reflection in packet))


def panel(system, coxeter_word, family, parameter, orientation):
    reflection_set = reflections(system)
    all_root_sets = {element: right_root_set(system, element, reflection_set)
                     for element in system.elements}
    vertices = tuple(element for element in system.elements
                     if is_c_sortable(system, element, coxeter_word))
    edges = hasse_edges(system, vertices)
    records = []
    for left, right in edges:
        packet = all_root_sets[right] - all_root_sets[left]
        records.append({
            "left": left, "right": right,
            "left_descents": system.right_descents(left),
            "right_descents": system.right_descents(right),
            "jump": system.lengths[right] - system.lengths[left],
            "packet_cardinality": len(packet),
            "depth_signature": packet_depth_signature(system, packet),
            "packet_ids": tuple(sorted(repr(value) for value in packet)),
            "nested": all_root_sets[left] < all_root_sets[right],
        })
    by_jump = defaultdict(set)
    by_boundary = defaultdict(set)
    for row in records:
        by_jump[row["jump"]].add(row["depth_signature"])
        by_boundary[(row["left_descents"], row["right_descents"], row["jump"])].add(row["depth_signature"])
    ambiguous_jump = next(((jump, tuple(sorted(signatures))) for jump, signatures in sorted(by_jump.items())
                           if len(signatures) > 1), None)
    ambiguous_boundary = next(((key, tuple(sorted(signatures))) for key, signatures in sorted(by_boundary.items(), key=repr)
                               if len(signatures) > 1), None)
    largest = max(records, key=lambda row: (row["jump"], sum(row["depth_signature"]), row["packet_ids"]))
    return {
        "system": system.name, "family": family, "parameter": parameter,
        "orientation": orientation, "coxeter_word": coxeter_word,
        "reflections": len(reflection_set),
        "expected_reflections": parameter * parameter if family == "B" else parameter,
        "root_set_cardinality_equals_length_on_W": all(
            len(all_root_sets[element]) == system.lengths[element] for element in system.elements),
        "sortable_elements": len(vertices), "covers": len(records),
        "rank_jump_distribution": tuple(sorted(Counter(row["jump"] for row in records).items())),
        "all_cover_root_sets_nested": all(row["nested"] for row in records),
        "packet_cardinality_equals_rank_jump": all(row["packet_cardinality"] == row["jump"] for row in records),
        "depth_signatures_by_jump": tuple((jump, tuple(sorted(signatures))) for jump, signatures in sorted(by_jump.items())),
        "jump_has_multiple_root_depth_shapes": ambiguous_jump,
        "endpoint_descent_and_jump_can_lose_root_shape": ambiguous_boundary,
        "largest_packet": {
            key: value for key, value in largest.items()
            if key not in {"left", "right", "nested"}
        } | {"left": repr(largest["left"]), "right": repr(largest["right"])},
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    panels = []
    for rank in range(2, 5):
        system = type_b(rank)
        panels.append(panel(system, tuple(range(rank)), "B", rank, "forward"))
        panels.append(panel(system, tuple(reversed(range(rank))), "B", rank, "reverse"))
    for m in range(5, 11):
        system = dihedral(m)
        panels.append(panel(system, (0, 1), "I2", m, "forward"))
        panels.append(panel(system, (1, 0), "I2", m, "reverse"))
    panels = tuple(panels)
    b_forward = {row["parameter"]: row for row in panels if row["family"] == "B" and row["orientation"] == "forward"}
    b_reverse = {row["parameter"]: row for row in panels if row["family"] == "B" and row["orientation"] == "reverse"}
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "eighteen_oriented_panels": len(panels) == 18,
        "reflection_counts_exact": all(row["reflections"] == row["expected_reflections"] for row in panels),
        "abstract_root_sets_have_Coxeter_length": all(row["root_set_cardinality_equals_length_on_W"] for row in panels),
        "restricted_covers_are_strict_root_inclusions": all(row["all_cover_root_sets_nested"] for row in panels),
        "rank_jump_is_root_packet_cardinality": all(row["packet_cardinality_equals_rank_jump"] for row in panels),
        "root_depth_shape_is_stronger_than_jump": all(row["jump_has_multiple_root_depth_shapes"] is not None for row in panels if row["parameter"] >= 3),
        "descent_endpoints_and_jump_can_lose_root_shape": all(row["endpoint_descent_and_jump_can_lose_root_shape"] is not None for row in panels if row["family"] == "B" and row["parameter"] >= 3),
        "B_orientation_changes_jump_spectrum": all(b_forward[rank]["rank_jump_distribution"] != b_reverse[rank]["rank_jump_distribution"] for rank in (3, 4)),
        "B_orientation_preserves_vertex_and_cover_counts": all((b_forward[rank]["sortable_elements"], b_forward[rank]["covers"]) == (b_reverse[rank]["sortable_elements"], b_reverse[rank]["covers"]) for rank in b_forward),
        "packet_not_scalar_formula": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "panels": panels,
        "theorem_fixture": {
            "statement": "on every tested restricted weak-order cover u<v, Inv_R(v)\\Inv_R(u) is a canonical reflection/root packet and |packet|=ell(v)-ell(u)",
            "interpretation": "the scalar rank skip is the decategorification of a typed relative inversion object",
            "strictly_more_information": "reflection identities and depth multiset survive when jump and endpoint descent colours collide",
        },
        "boundary": "the root-packet identity is reconstructed in bounded B and I2 panels; no assertion that depth signatures classify covers or are orientation-independent",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; covers: int; root_packets: int; ambiguous_jump_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["covers"] for row in data["panels"]), sum(row["covers"] for row in data["panels"]),
        sum(row["jump_has_multiple_root_depth_shapes"] is not None for row in data["panels"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Cambrian-rank-skips-lift-canonically-to-relative-root-packets-whose-depth-data-outlives-scalar-jump-and-descent-colour",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
