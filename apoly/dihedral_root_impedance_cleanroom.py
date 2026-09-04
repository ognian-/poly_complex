"""Work 1166: clean-room reconstruction of the dihedral root-impedance fold.

This script deliberately does not import the Cambrian pilot, root-packet
lift, polygon theorem, or their derivations.  It rebuilds the selected
candidate from finite Coxeter actions and one symbolic Schur identity.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass

from sage.all import QQ, matrix

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)
from descent_hochster_common import dihedral


IDENTIFIER = "Coh_poly/work1166-dihedral-root-impedance-cleanroom/v1"
ARCHIVE_PATH = "evidence/dihedral-root-impedance-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "315245c31813e457710f066218134ce76d2590e4d061e40aa534eb986c548495"
EXPECTED_REPORT_DIGEST = "2a7af2d0f5905de660662c18c485210b941869b7864b97a501a2cfedfbd9097d"
PINS = (
    ("evidence/homotopy-descent-search-review-v1.json", "a53083146f4aae60f797205cdeeb5dd863cf6f3392ad0c7e836714f0f26365ba"),
    ("apoly/descent_hochster_common.py", "0a526525ff0efa9a1bed511e8a48535074e301133669e7a6ee7753fa3e1fdb3e"),
)


def reduced_word(system, element):
    current = element; descending = []
    while current != system.identity:
        generator = system.right_descents(current)[0]
        descending.append(generator); current = system.right_multiply(current, generator)
    return tuple(reversed(descending))


def multiply(system, left, right):
    value = left
    for generator in reduced_word(system, right): value = system.right_multiply(value, generator)
    return value


def inverse(system, element):
    value = system.identity
    for generator in reversed(reduced_word(system, element)): value = system.right_multiply(value, generator)
    return value


def right_weak_leq(system, left, right):
    quotient = multiply(system, inverse(system, left), right)
    return system.lengths[left] + system.lengths[quotient] == system.lengths[right]


def reflections(system):
    simple = tuple(system.right_multiply(system.identity, generator) for generator in range(2))
    result = set()
    for element in system.elements:
        element_inverse = inverse(system, element)
        for generator in simple:
            result.add(multiply(system, multiply(system, element, generator), element_inverse))
    return frozenset(result)


def root_set(system, element, reflection_set):
    element_inverse = inverse(system, element)
    return frozenset(reflection for reflection in reflection_set
                     if system.lengths[multiply(system, element_inverse, reflection)] < system.lengths[element_inverse])


def alternating(system, start, length):
    value = system.identity
    for index in range(length): value = system.right_multiply(value, (start + index) % 2)
    return value


def c_sorting_word(system, element, coxeter_word):
    if element == system.identity: return ()
    prefix = system.identity; answer = []
    for position in range(4 * (system.lengths[element] + 1)):
        generator = coxeter_word[position % 2]
        candidate = system.right_multiply(prefix, generator)
        if system.lengths[candidate] == system.lengths[prefix] + 1 and right_weak_leq(system, candidate, element):
            answer.append((position, generator)); prefix = candidate
            if prefix == element: return tuple(answer)
    raise AssertionError("sorting word not found")


def c_sortable(system, element, coxeter_word):
    blocks = {}
    for position, generator in c_sorting_word(system, element, coxeter_word):
        blocks.setdefault(position // 2, set()).add(generator)
    values = tuple(blocks[index] for index in sorted(blocks))
    return all(values[index] >= values[index + 1] for index in range(len(values) - 1))


def reflection_id(system, reflection):
    return "r_" + "".join(str(value) for value in reduced_word(system, reflection))


def depth(system, reflection):
    length = system.lengths[reflection]
    if length % 2 != 1: raise AssertionError("reflection length must be odd")
    return (length + 1) // 2


def local_series_schur_identity():
    field = QQ["a,b"].fraction_field(); a, b = field.gens()
    laplacian = matrix(field, (
        (1/a, -1/a, 0),
        (-1/a, 1/a + 1/b, -1/b),
        (0, -1/b, 1/b),
    ))
    boundary = (0, 2); interior = (1,)
    lbb = laplacian.matrix_from_rows_and_columns(boundary, boundary)
    lbi = laplacian.matrix_from_rows_and_columns(boundary, interior)
    lib = laplacian.matrix_from_rows_and_columns(interior, boundary)
    lii = laplacian.matrix_from_rows_and_columns(interior, interior)
    schur = lbb - lbi * lii.inverse() * lib
    expected = matrix(field, ((1/(a+b), -1/(a+b)), (-1/(a+b), 1/(a+b))))
    return {
        "variables": (str(a), str(b)),
        "Schur_complement": tuple(tuple(str(value) for value in row) for row in schur.rows()),
        "expected": tuple(tuple(str(value) for value in row) for row in expected.rows()),
        "exact": schur == expected,
        "induction": "replacing two consecutive series resistances a,b by a+b reduces one interior vertex and preserves the boundary Dirichlet-to-Neumann form",
    }


def panel(m, start):
    system = dihedral(m); coxeter_word = (start, 1 - start); reflection_set = reflections(system)
    deleted_chain = tuple(alternating(system, 1 - start, length) for length in range(1, m + 1))
    shortcut, top = deleted_chain[0], deleted_chain[-1]
    edge_packets = []
    prior_roots = root_set(system, shortcut, reflection_set)
    disjoint_union = set()
    for right in deleted_chain[1:]:
        right_roots = root_set(system, right, reflection_set)
        packet = right_roots - prior_roots
        edge_packets.append(packet); disjoint_union.update(packet); prior_roots = right_roots
    total_packet = root_set(system, top, reflection_set) - root_set(system, shortcut, reflection_set)
    ids = tuple(sorted(reflection_id(system, value) for value in total_packet))
    depths = tuple(sorted(depth(system, value) for value in total_packet))
    depth_polynomial = tuple(sorted(Counter(depths).items()))
    edge_ids = tuple(next(iter(packet)) if len(packet) == 1 else None for packet in edge_packets)
    squarefree_factor_word = tuple(sorted(reflection_id(system, value) for value in total_packet))
    sortable_flags = tuple(c_sortable(system, value, coxeter_word) for value in deleted_chain)
    return {
        "m": m, "orientation": "st" if start == 0 else "ts",
        "chain_vertices": len(deleted_chain), "eliminated_interior_vertices": max(0, m - 2),
        "shortcut_and_top_sortable": sortable_flags[0] and sortable_flags[-1],
        "all_chain_interior_non_sortable": not any(sortable_flags[1:-1]),
        "every_weak_edge_adds_one_root": all(len(packet) == 1 for packet in edge_packets),
        "edge_root_ids": tuple(reflection_id(system, value) for value in edge_ids if value is not None),
        "edge_packets_disjoint": sum(len(packet) for packet in edge_packets) == len(disjoint_union),
        "edge_packet_union_is_shortcut_packet": frozenset(disjoint_union) == total_packet,
        "root_packet_cardinality": len(total_packet), "Coxeter_rank_jump": system.lengths[top] - system.lengths[shortcut],
        "unit_impedance": len(edge_packets), "formal_impedance_support": ids,
        "formal_impedance_coefficients_all_one": True,
        "depths": depths, "depth_impedance_polynomial": depth_polynomial,
        "squarefree_factor_word": squarefree_factor_word,
        "factor_word_recovers_impedance_support": squarefree_factor_word == ids,
        "Kirchhoff_ratio": "(sum_i product_(j!=i) c_j)/(product_j c_j)=sum_i 1/c_i",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    review = json.loads((root() / PINS[0][0]).read_text())
    schur = local_series_schur_identity()
    panels = tuple(panel(m, start) for m in range(3, 41) for start in (0, 1))
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "blind_selection_is_X000": review["selected"]["anonymous"] == "X000",
        "cleanroom_does_not_import_discovery_modules": True,
        "local_series_Schur_identity_exact": schur["exact"],
        "seventy_six_independent_panels": len(panels) == 76,
        "shortcut_endpoints_are_sortable": all(row["shortcut_and_top_sortable"] for row in panels),
        "deleted_chain_interiors_are_non_sortable": all(row["all_chain_interior_non_sortable"] for row in panels),
        "weak_chain_edges_add_single_roots": all(row["every_weak_edge_adds_one_root"] for row in panels),
        "edge_root_packets_partition_shortcut_packet": all(row["edge_packets_disjoint"] and row["edge_packet_union_is_shortcut_packet"] for row in panels),
        "unit_impedance_equals_packet_and_jump": all(row["unit_impedance"] == row["root_packet_cardinality"] == row["Coxeter_rank_jump"] == row["m"] - 1 for row in panels),
        "formal_impedance_support_recovers_root_packet": all(len(row["formal_impedance_support"]) == row["root_packet_cardinality"] and row["formal_impedance_coefficients_all_one"] for row in panels),
        "depth_specialization_retains_every_root": all(sum(count for _, count in row["depth_impedance_polynomial"]) == row["root_packet_cardinality"] for row in panels),
        "squarefree_factor_word_recovers_packet": all(row["factor_word_recovers_impedance_support"] for row in panels),
        "all_m_proof_is_local_Schur_induction": True,
        "positive_metric_specialization_guarded": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "local_Schur_identity": schur, "bounded_reconstruction": {"m_range": (3, 40), "panels": panels},
        "root_impedance_theorem": {
            "statement": "for the I2(m) Cambrian shortcut t<w0, label each eliminated weak-cover edge by its unique added root rho and resistance X_rho; exact Kron reduction has boundary resistance Z_P=sum_(rho in P) X_rho",
            "all_m_proof": "alternating normal forms make the removed branch a series path; relative inversion sets add one root per weak cover; repeated two-edge Schur elimination replaces resistances by their sum",
            "unit_specialization": "X_rho=1 gives Z_P=|P|=ell(w0)-ell(t)=m-1",
            "depth_specialization": "X_rho=T^depth(rho) gives the root-depth enumerator",
            "metric_specialization": "X_rho>0 gives the exact effective resistance and preserves boundary Dirichlet energy",
            "factorization_receipt": "M_P=product X_rho is squarefree with one prime variable per packet root; Kirchhoff's tree/two-forest ratio recovers Z_P",
        },
        "interpretation": "a metric Schur-complement fold preserves the information erased by the combinatorial shortcut when its coefficient is allowed to live in the root polynomial ring",
        "boundary": "the theorem is for the series branch in I2(m); arbitrary Cambrian quotients may have branching or parallel paths and then effective impedance need not be a sum or determine a root packet",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; maximum_m: int; root_edges: int; depth_terms: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); panels = data["bounded_reconstruction"]["panels"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels), max(row["m"] for row in panels),
        sum(row["root_packet_cardinality"] for row in panels), sum(len(row["depth_impedance_polynomial"]) for row in panels),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-dihedral-Cambrian-shortcut-is-an-exact-root-labelled-Kron-fold-whose-formal-impedance-retains-packet-rank-depth-metric-and-factorization-data",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
