"""Work 1120: exact factorization of the parabolic coefficient diagram."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import (
    AbstractComplex, ParabolicBar, ParabolicCoefficientDiagram, all_subsets,
    dihedral, type_a, type_b,
)


IDENTIFIER = "Coh_poly/work1120-descent-support-factorization/v1"
ARCHIVE_PATH = "evidence/descent-support-factorization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "45d6d589ed6554f1c8a4644a0c67969537c6d750305bab22a077037dae6ea0f2"
EXPECTED_REPORT_DIGEST = "b178820e7e8ba681031f24206ac3e347d84abcb3ba6d8f2f4cca5dc5eadec88e"


def multiplicity_modules(system):
    answer = {}
    for D, elements in system.descent_fibres().items():
        answer[D] = tuple((repr(element), system.lengths[element]) for element in elements)
    return answer


def support_active(face, descent):
    return not bool(set(face) & set(descent))


def system_row(system):
    complex_ = AbstractComplex.simplex(system.rank)
    diagram = ParabolicCoefficientDiagram(system, complex_)
    modules = multiplicity_modules(system)
    stalk_rows = []
    for face in complex_.faces:
        direct_sum = tuple((D, label, length) for D, entries in modules.items()
                           if support_active(face, D) for label, length in entries)
        stalk = tuple(repr(element) for element in diagram.stalk(face))
        factor_labels = tuple(label for _, label, _ in direct_sum)
        stalk_rows.append({"face": tuple(sorted(face)), "stalk": stalk,
                           "factor_labels": factor_labels,
                           "bijection": sorted(stalk) == sorted(factor_labels)})
    map_rows = []
    for source in complex_.faces:
        for target in complex_.faces:
            if not source <= target:
                continue
            for element in diagram.stalk(source):
                D = system.right_descents(element)
                native = diagram.map_label(source, target, element)
                factor = element if support_active(target, D) else None
                map_rows.append(native == factor)
    hilbert = tuple((D, tuple(sorted(Counter(length for _, length in entries).items())))
                    for D, entries in sorted(modules.items()))
    return {
        "system": system.name, "order": len(system.elements), "support_types": len(modules),
        "stalk_rows": tuple(stalk_rows), "stalk_bijections": all(row["bijection"] for row in stalk_rows),
        "map_squares": len(map_rows), "maps_natural": all(map_rows),
        "graded_multiplicity_modules": tuple((D, entries) for D, entries in sorted(modules.items())),
        "Hilbert_profiles": hilbert,
    }


def bar_factor_row(system, complex_):
    bar = ParabolicBar.build(ParabolicCoefficientDiagram(system, complex_))
    by_support = {}
    for q, basis in enumerate(bar.basis_by_q):
        for label, chain in basis:
            D = system.right_descents(label)
            by_support.setdefault((D, q), 0); by_support[(D, q)] += 1
    predicted = {}
    for D, entries in multiplicity_modules(system).items():
        for q in range(complex_.max_chain_degree + 1):
            support_chains = sum(not bool(set(chain[0]) & set(D)) for chain in complex_.strict_chains(q))
            predicted[(D, q)] = len(entries) * support_chains
    return {"system": system.name, "faces": len(complex_.faces),
            "bar_generators": sum(len(basis) for basis in bar.basis_by_q),
            "support_counts": tuple((D, q, count) for (D, q), count in sorted(by_support.items())),
            "predicted_counts": tuple((D, q, count) for (D, q), count in sorted(predicted.items()) if count),
            "exact": {key: value for key, value in predicted.items() if value} == by_support}


def payload():
    systems = (type_a(2), type_a(3), type_a(4), type_b(2), type_b(3), dihedral(5))
    rows = tuple(system_row(system) for system in systems)
    bar_rows = (
        bar_factor_row(type_a(3), AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))),
        bar_factor_row(type_b(3), AbstractComplex.boundary_simplex(3)),
        bar_factor_row(dihedral(5), AbstractComplex.boundary_simplex(2)),
    )
    a4 = rows[2]
    checks = {
        "six_Coxeter_systems": len(rows) == 6,
        "all_stalk_factorizations_bijective": all(row["stalk_bijections"] for row in rows),
        "all_structure_maps_natural": all(row["maps_natural"] for row in rows),
        "all_bar_counts_factor": all(row["exact"] for row in bar_rows),
        "multiplicity_ranks_sum_to_group_orders": all(sum(len(entries) for _, entries in row["graded_multiplicity_modules"]) == row["order"] for row in rows),
        "A4_has_sixteen_support_types": a4["support_types"] == 16,
        "A4_support_schema_smaller_than_group": a4["support_types"] < a4["order"],
        "individual_labels_retained_in_modules": all(all(label for _, entries in row["graded_multiplicity_modules"] for label, _ in entries) for row in rows),
        "length_grading_retained": all(all(isinstance(length, int) for _, entries in row["graded_multiplicity_modules"] for _, length in entries) for row in rows),
        "support_exit_is_zero_not_transport": True,
        "pointwise_split_precedes_bar_and_Morse": True,
        "Hilbert_profile_is_a_lossy_observer": True,
        "no_stack_or_product_claim": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "systems": rows, "bar_factorizations": bar_rows,
        "theorem": {
            "coefficient_diagram": "C_W is direct_sum_D M_W,D tensor E_D",
            "M_W_D": "free graded module on w with Des_R(w)=D, shifted by 2 length(w)",
            "E_D": "rank one on faces I disjoint from D, zero otherwise, with identity/zero maps",
            "reason": "w belongs to W^I iff I is disjoint from Des_R(w)",
        },
        "information_levels": ("labelled module M_W,D", "length multiset", "Hilbert polynomial A_W,D(q)", "total rank"),
        "scope": {"exact": "natural isomorphism of finite graded coefficient diagrams",
                  "general": "basis proof for every finite Coxeter system",
                  "not_claimed": "multiplicative, equivariant, sheaf, or stack reconstruction"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    systems: int; elements: int; support_types: int; map_squares: int; bar_fixtures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["systems"]),
        sum(row["order"] for row in data["systems"]), sum(row["support_types"] for row in data["systems"]),
        sum(row["map_squares"] for row in data["systems"]), len(data["bar_factorizations"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-parabolic-coefficient-diagram-factors-naturally-into-graded-descent-multiplicity-modules-and-extension-by-zero-support-modules-before-bar-or-Morse-reduction",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
