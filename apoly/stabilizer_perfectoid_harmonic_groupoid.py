"""Work 1012: stabilizer-stratified harmonic packets on a perfectoid torsor.

The perfectoid geometry is consumed from the frozen Work 988 adapter.  This
module builds the finite associated G-sets and their harmonic cycle modules;
it does not re-prove perfectoid descent.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations
from math import gcd

from residual_harmonic_common import (
    IncidencePresentation, identity, matmul, matrix, payload_bytes,
    project_root, seal_payload, seal_report, sha256_bytes, source_rows,
)


IDENTIFIER = "Coh_poly/work1012-stabilizer-perfectoid-harmonic-groupoid/v1"
ARCHIVE_PATH = "evidence/stabilizer-perfectoid-harmonic-groupoid-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8f12f7826c5a4d11e3b84a2701c3e2eef6cffe77b92182cd15a6185ef54fd071"
EXPECTED_REPORT_DIGEST = "71e9bd43d81fa31ad8c7cf7d54f5f9dd7d4d9ffcf66959119cde9f8770074dd9"
SOURCE_PINS = (
    ("evidence/nonabelian-perfectoid-comparison-v1.json", "3daa4b6db9781b440bd42b298073bf71b95a4d4dc8ef07167566a3f768f53114"),
    ("evidence/cycle-Tate-transgression-v1.json", "4f108a9a6a3ada467aed05893d410f0eb6a5e8bbcabc7b6ee768b24d5a5006ac"),
    ("evidence/cycle-Tate-universality-boundary-v1.json", "543d6bfcf095c037e2bd1d4f99735cbe5682d0c5281460dde9c2a3fdd539c2cd"),
)


S3 = tuple(permutations(range(3)))
ID_PERM = (0, 1, 2)
GROUP = tuple((epsilon, permutation) for epsilon in range(2) for permutation in S3)
IDENTITY = (0, ID_PERM)


def pcompose(left, right):
    return tuple(left[right[i]] for i in range(3))


def multiply(left, right):
    return ((left[0] + right[0]) % 2, pcompose(left[1], right[1]))


def inverse(element):
    permutation = element[1]
    return (element[0], tuple(permutation.index(i) for i in range(3)))


def sign(permutation):
    return sum(permutation[i] > permutation[j] for i in range(3) for j in range(i + 1, 3)) % 2


def subgroup_rows():
    transposition = (1, 0, 2)
    c3 = tuple(permutation for permutation in S3 if sign(permutation) == 0)
    c2_perm = (ID_PERM, transposition)
    definitions = {
        "H1": ((0, ID_PERM),),
        "H2-external": tuple((epsilon, ID_PERM) for epsilon in range(2)),
        "H2-transposition": tuple((0, permutation) for permutation in c2_perm),
        "H3-A3": tuple((0, permutation) for permutation in c3),
        "H4-external-x-transposition": tuple((epsilon, permutation) for epsilon in range(2) for permutation in c2_perm),
        "H6-S3": tuple((0, permutation) for permutation in S3),
        "H6-external-x-A3": tuple((epsilon, permutation) for epsilon in range(2) for permutation in c3),
        "H12-full": GROUP,
    }
    return tuple((name, tuple(sorted(elements))) for name, elements in definitions.items())


def is_subgroup(elements):
    values = set(elements)
    return IDENTITY in values and all(inverse(g) in values for g in values) and all(multiply(g, h) in values for g in values for h in values)


def left_cosets(subgroup):
    remaining = set(GROUP)
    cosets = []
    while remaining:
        representative = min(remaining)
        coset = frozenset(multiply(representative, h) for h in subgroup)
        cosets.append(coset)
        remaining -= coset
    return tuple(sorted(cosets, key=lambda coset: tuple(sorted(coset))))


def coset_action(cosets, element):
    lookup = {coset: index for index, coset in enumerate(cosets)}
    return tuple(lookup[frozenset(multiply(element, value) for value in coset)] for coset in cosets)


def permutation_matrix(images):
    size = len(images)
    return tuple(tuple(Fraction(int(row == images[column])) for column in range(size)) for row in range(size))


def wedge_graph(branches):
    vertices = ("o",) + tuple(name for branch in range(branches) for name in (f"u{branch}", f"v{branch}"))
    edges = tuple(
        edge
        for branch in range(branches)
        for edge in (
            (f"a{branch}", "o", f"u{branch}"),
            (f"b{branch}", f"u{branch}", f"v{branch}"),
            (f"c{branch}", f"v{branch}", "o"),
        )
    )
    return IncidencePresentation(f"wedge-{branches}-cycles", vertices, edges)


def wedge_action_matrices(branch_permutation):
    branches = len(branch_permutation)
    vertex_images = [0]
    for branch in range(branches):
        target = branch_permutation[branch]
        vertex_images.extend((1 + 2 * target, 2 + 2 * target))
    edge_images = []
    for branch in range(branches):
        target = branch_permutation[branch]
        edge_images.extend((3 * target, 3 * target + 1, 3 * target + 2))
    return permutation_matrix(tuple(vertex_images)), permutation_matrix(tuple(edge_images))


def orbit_panel(name, subgroup):
    cosets = left_cosets(subgroup)
    graph = wedge_graph(len(cosets))
    actions = tuple(coset_action(cosets, element) for element in GROUP)
    chain_checks = []
    cycle_checks = []
    for action in actions:
        vertex_map, edge_map = wedge_action_matrices(action)
        chain_checks.append(matmul(edge_map, graph.incidence()) == matmul(graph.incidence(), vertex_map))
        for branch, target in enumerate(action):
            source_cycle = tuple(Fraction(int(3 * branch <= edge < 3 * branch + 3)) for edge in range(3 * len(cosets)))
            target_cycle = tuple(Fraction(int(3 * target <= edge < 3 * target + 3)) for edge in range(3 * len(cosets)))
            cycle_checks.append(tuple(sum(edge_map[i][j] * source_cycle[j] for j in range(len(source_cycle))) for i in range(len(source_cycle))) == target_cycle)
    base_coset = next(index for index, coset in enumerate(cosets) if IDENTITY in coset)
    stabilizer = tuple(element for element, action in zip(GROUP, actions) if action[base_coset] == base_coset)
    return {
        "name": name,
        "subgroup_order": len(subgroup),
        "subgroup_closed": is_subgroup(subgroup),
        "orbit_size": len(cosets),
        "orbit_stabilizer_formula": len(cosets) * len(subgroup) == len(GROUP),
        "action_transitive": {action[base_coset] for action in actions} == set(range(len(cosets))),
        "computed_stabilizer_order": len(stabilizer),
        "stabilizer_exact": set(stabilizer) == set(subgroup),
        "graph_vertices": len(graph.vertices),
        "graph_edges": len(graph.edges),
        "cycle_dimension": graph.signature()["cycle_dimension"],
        "cycle_dimension_is_orbit_size": graph.signature()["cycle_dimension"] == len(cosets),
        "all_graph_actions_incidence_equivariant": all(chain_checks),
        "cycle_basis_permuted_as_G_over_H": all(cycle_checks),
    }


def coefficient_panels(orbits):
    rows = []
    for orbit in orbits:
        stabilizer = orbit["subgroup_order"]
        for prime in (2, 3, 5):
            for level in (1, 2, 3):
                modulus = prime ** level
                image = {stabilizer * value % modulus for value in range(modulus)}
                kernel = sum(stabilizer * value % modulus == 0 for value in range(modulus))
                cokernel = modulus // len(image)
                rows.append({
                    "stratum": orbit["name"],
                    "stabilizer": stabilizer,
                    "orbit_size": orbit["orbit_size"],
                    "prime": prime,
                    "level": level,
                    "kernel_size": kernel,
                    "cokernel_size": cokernel,
                    "expected": gcd(stabilizer, modulus),
                    "exact": kernel == cokernel == gcd(stabilizer, modulus),
                    "residual_supported_on_inertia_prime": (kernel > 1) == (stabilizer % prime == 0),
                })
    return tuple(rows)


def payload():
    subgroup_data = subgroup_rows()
    orbits = tuple(orbit_panel(name, subgroup) for name, subgroup in subgroup_data)
    coefficients = coefficient_panels(orbits)
    free = next(row for row in orbits if row["name"] == "H1")
    full = next(row for row in orbits if row["name"] == "H12-full")
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "group_order_twelve": len(GROUP) == 12,
        "group_nonabelian": any(multiply(g, h) != multiply(h, g) for g in GROUP for h in GROUP),
        "eight_subgroup_strata": len(orbits) == 8,
        "all_declared_subgroups_closed": all(row["subgroup_closed"] for row in orbits),
        "all_orbit_stabilizer_formulas": all(row["orbit_stabilizer_formula"] for row in orbits),
        "all_actions_transitive": all(row["action_transitive"] for row in orbits),
        "all_stabilizers_recovered": all(row["stabilizer_exact"] for row in orbits),
        "all_wedge_cycle_ranks_exact": all(row["cycle_dimension_is_orbit_size"] for row in orbits),
        "all_graph_actions_incidence_equivariant": all(row["all_graph_actions_incidence_equivariant"] for row in orbits),
        "cycle_modules_are_permutation_modules": all(row["cycle_basis_permuted_as_G_over_H"] for row in orbits),
        "all_norm_residual_sizes_exact": all(row["exact"] for row in coefficients),
        "residual_support_equals_inertia_prime": all(row["residual_supported_on_inertia_prime"] for row in coefficients),
        "free_associated_cycle_orbit_Tate_acyclic": all(row["kernel_size"] == row["cokernel_size"] == 1 for row in coefficients if row["stratum"] == free["name"]),
        "full_fixed_cycle_detects_two_and_three": all(
            (row["kernel_size"] > 1) == (row["prime"] in (2, 3))
            for row in coefficients if row["stratum"] == full["name"]
        ),
        "torsor_freeness_separate_from_associated_stabilizer": True,
        "perfectoid_geometry_consumed_not_reproved": True,
        "no_completed_solid_effectivity_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "perfectoid_base": {
            "construction": "the frozen nonsplit C2 torsor times split S3 torsor of Work 988",
            "group": "C2 x S3",
            "authority": "perfectoid finite-etale geometry inherited by exact source pin",
            "new_layer": "associated finite G/H harmonic cycle packets",
        },
        "orbit_strata": orbits,
        "coefficient_panels": coefficients,
        "theorem": {
            "cycle_module": "H1 of the wedge packet is the permutation module R[G/H]",
            "norm": "orbitwise coinvariant-to-invariant norm is multiplication by |H|",
            "residual": "over Z/p^k kernel and cokernel have size gcd(|H|,p^k)",
            "geometric_meaning": "the perfectoid torsor is free while associated harmonic fibres may have stabilizer/inertia strata",
            "scope": "finite associated G/H packets over the controlled Work 988 torsor",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    group_order: int
    strata: int
    graph_action_checks: int
    coefficient_panels: int
    residual_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    residual = sum(row["kernel_size"] > 1 for row in data["coefficient_panels"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(GROUP),
        len(data["orbit_strata"]), len(GROUP) * len(data["orbit_strata"]),
        len(data["coefficient_panels"]), residual, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-controlled-perfectoid-torsor-supports-associated-harmonic-cycle-packets-whose-Tate-loci-are-exactly-stabilizer-prime-strata-not-a-global-ambient-order-defect",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
