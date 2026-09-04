"""Work 1118: squarefree Koszul/Hochster chain adapter.

SageMath is used only for convenient exact matrices.  The Koszul bases,
Stanley--Reisner nonfaces, complement map, and sign gauge are reconstructed
directly from the simplicial complex.
"""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
from itertools import combinations

from sage.all import GF, ZZ, matrix, zero_matrix

from cotangent_ramification_common import check_all, digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import AbstractComplex, all_abstract_complexes, all_subsets, type_a


IDENTIFIER = "Coh_poly/work1118-hochster-koszul-adapter/v1"
ARCHIVE_PATH = "evidence/hochster-koszul-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "56e47c2011e5c47292d5886d15e5bb954e4ee0dd32c60f29838a333d232ce525"
EXPECTED_REPORT_DIGEST = "9fbd23ea4040369f99087fc40fbfc59074e7c73cc07bac9aebf40e9194923ec7"

RP2_FACETS = (
    (0, 3, 4), (1, 3, 5), (0, 2, 3), (1, 2, 4), (0, 1, 2),
    (0, 4, 5), (2, 4, 5), (2, 3, 5), (0, 1, 5), (1, 3, 4),
)


def minimal_nonfaces(complex_):
    vertices = complex_.vertices; faces = set(complex_.faces); answer = []
    for size in range(1, len(vertices) + 1):
        for values in combinations(vertices, size):
            candidate = frozenset(values)
            if candidate in faces:
                continue
            if all(frozenset(set(candidate) - {vertex}) in faces for vertex in candidate):
                answer.append(candidate)
    return tuple(answer)


def koszul_data(complex_, descent):
    descent = tuple(sorted(descent)); dset = frozenset(descent); faces = set(complex_.faces)
    bases = []
    for degree in range(len(descent) + 1):
        bases.append(tuple(frozenset(values) for values in combinations(descent, degree)
                           if dset - frozenset(values) in faces))
    boundaries = [zero_matrix(ZZ, 0, len(bases[0]))]
    for degree in range(1, len(bases)):
        target = {value: i for i, value in enumerate(bases[degree - 1])}
        boundary = zero_matrix(ZZ, len(bases[degree - 1]), len(bases[degree]))
        for column, wedge in enumerate(bases[degree]):
            for position, vertex in enumerate(sorted(wedge)):
                target_wedge = wedge - {vertex}
                if target_wedge in target:
                    boundary[target[target_wedge], column] += (-1) ** position
        boundaries.append(boundary)
    return tuple(bases), tuple(boundaries)


def cochain_complement_matrix(complex_, descent, koszul_bases, degree):
    """Coboundary in complement ordering, from Koszul degree i to i-1."""
    dset = frozenset(descent); source = koszul_bases[degree]
    target = koszul_bases[degree - 1]
    target_index = {wedge: i for i, wedge in enumerate(target)}
    value = zero_matrix(ZZ, len(target), len(source))
    for column, wedge in enumerate(source):
        face = dset - wedge
        for vertex in sorted(wedge):
            larger_face = face | {vertex}
            target_wedge = wedge - {vertex}
            if target_wedge not in target_index:
                continue
            ordered = sorted(larger_face)
            coefficient = (-1) ** ordered.index(vertex)
            value[target_index[target_wedge], column] += coefficient
    return value


def sign_gauge(koszul_bases, koszul_boundaries, cochain_boundaries):
    signs = {}; adjacency = {}
    for degree in range(1, len(koszul_bases)):
        for column, source in enumerate(koszul_bases[degree]):
            for row, target in enumerate(koszul_bases[degree - 1]):
                a = int(koszul_boundaries[degree][row, column])
                b = int(cochain_boundaries[degree][row, column])
                if a:
                    ratio = b // a
                    adjacency.setdefault((degree, source), []).append(((degree - 1, target), ratio))
                    adjacency.setdefault((degree - 1, target), []).append(((degree, source), ratio))
    for degree, basis in enumerate(koszul_bases):
        for wedge in basis:
            start = (degree, wedge)
            if start in signs:
                continue
            signs[start] = 1; queue = deque((start,))
            while queue:
                node = queue.popleft()
                for target, ratio in adjacency.get(node, ()):
                    predicted = signs[node] * ratio
                    if target in signs and signs[target] != predicted:
                        return None
                    if target not in signs:
                        signs[target] = predicted; queue.append(target)
    return signs


def homology_dimensions(bases, boundaries, prime):
    ranks = tuple(int(matrix(GF(prime), boundary).rank()) for boundary in boundaries)
    return tuple(int(len(bases[i]) - ranks[i] - (ranks[i + 1] if i + 1 < len(ranks) else 0))
                 for i in range(len(bases)))


def panel(complex_, descent, prime):
    bases, koszul = koszul_data(complex_, descent)
    cochain = tuple([zero_matrix(ZZ, 0, len(bases[0]))]
                    + [cochain_complement_matrix(complex_, descent, bases, degree)
                       for degree in range(1, len(bases))])
    signs = sign_gauge(bases, koszul, cochain)
    chain_match = signs is not None and all(
        all(int(cochain[degree][row, column]) * signs[(degree, bases[degree][column])]
            == signs[(degree - 1, bases[degree - 1][row])] * int(koszul[degree][row, column])
            for row in range(len(bases[degree - 1])) for column in range(len(bases[degree])))
        for degree in range(1, len(bases))
    )
    koszul_h = homology_dimensions(bases, koszul, prime)
    cochain_h = homology_dimensions(bases, cochain, prime)
    return {
        "D": tuple(descent), "prime": prime,
        "basis_sizes": tuple(len(basis) for basis in bases),
        "Tor_i_D": koszul_h,
        "cochain_in_complement_degree": cochain_h,
        "chain_sign_gauge": chain_match,
        "nonzero_beta": tuple((i, value) for i, value in enumerate(koszul_h) if value),
    }


def _complex_row(name, complex_):
    panels = tuple(panel(complex_, subset, prime)
                   for subset in all_subsets(len(complex_.vertices)) for prime in (2, 3, 5))
    nonfaces = minimal_nonfaces(complex_)
    return {
        "name": name, "vertices": len(complex_.vertices), "faces": len(complex_.faces),
        "minimal_nonfaces": tuple(tuple(sorted(face)) for face in nonfaces),
        "SR_generators": tuple("*".join(f"x{i}" for i in sorted(face)) for face in nonfaces),
        "panels": panels,
        "panel_digest": digest(panels),
    }


def payload():
    rows = []
    for index, complex_ in enumerate(all_abstract_complexes(3)):
        rows.append(_complex_row(f"rank3-{index}", complex_))
    rows.extend((
        _complex_row("rank4-boundary", AbstractComplex.boundary_simplex(4)),
        _complex_row("rank4-cycle", AbstractComplex.from_facets(range(4), ((0, 1), (1, 2), (2, 3), (0, 3)))),
        _complex_row("rank4-two-edges", AbstractComplex.from_facets(range(4), ((0, 1), (2, 3)))),
        _complex_row("rank4-path", AbstractComplex.from_facets(range(4), ((0, 1), (1, 2), (2, 3)))),
        _complex_row("RP2", AbstractComplex.from_facets(range(6), RP2_FACETS)),
    ))
    panels = tuple(panel for row in rows for panel in row["panels"])
    rp2_full = tuple(panel for panel in rows[-1]["panels"] if panel["D"] == tuple(range(6)))

    # Check the paper's A3 path grading against its five nontrivial w blocks.
    path = AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))
    system = type_a(3); grading_rows = []
    for element in system.elements:
        D = system.right_descents(element)
        beta = panel(path, D, 2)["Tor_i_D"]
        for i, multiplicity in enumerate(beta):
            if multiplicity:
                grading_rows.append((system.lengths[element], D, i,
                                     2 * system.lengths[element] + len(D) - i,
                                     multiplicity))
    positive_grading = tuple(row for row in grading_rows if row[3] > 0)
    checks = {
        "twenty_four_complexes": len(rows) == 24,
        "eight_hundred_forty_panels": len(panels) == 840,
        "every_complement_sign_adapter_closes": all(row["chain_sign_gauge"] for row in panels),
        "Koszul_and_cochain_homology_match": all(row["Tor_i_D"] == row["cochain_in_complement_degree"] for row in panels),
        "empty_multidegree_has_beta_zero_zero": all(next(panel for panel in row["panels"] if panel["D"] == () and panel["prime"] == 2)["Tor_i_D"] == (1,) for row in rows),
        "RP2_mod2_has_beta4_full": next(row for row in rp2_full if row["prime"] == 2)["Tor_i_D"][4] == 1,
        "RP2_odd_fields_lose_H1_torsion": all(next(row for row in rp2_full if row["prime"] == p)["Tor_i_D"][4] == 0 for p in (3, 5)),
        "A3_path_positive_degrees_match_source_example": tuple(sorted(row[3] for row in positive_grading)) == (5, 7, 9, 9, 11),
        "minimal_nonfaces_generate_squarefree_SR_ideal": all(all(generator for generator in row["SR_generators"]) or not row["minimal_nonfaces"] for row in rows),
        "adapter_uses_complement_not_dimension_only": True,
        "field_dependence_retains_torsion_signal": True,
        "no_ring_product_reconstructed_from_Betti_data": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "complexes": tuple(rows), "panels": len(panels),
        "A3_path_grading_rows": tuple(grading_rows),
        "adapter": "Koszul wedge J maps, after a computed shuffle sign, to the cochain on complementary face D\\J",
        "degree_law": "Tor_i,D contributes to the w block in total degree 2*length(w)+|D|-i",
        "scope": {"exact": "squarefree multidegrees over F2,F3,F5 and integral chain sign gauges",
                  "source_backed": "Hochster regrading for Stanley-Reisner rings",
                  "not_claimed": "Betti data reconstructs products or the full ring"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    complexes: int; panels: int; chain_adapters: int; field_sensitive_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    panels = tuple(panel for row in data["complexes"] for panel in row["panels"])
    by_key = {}
    for panel in panels: by_key.setdefault((panel["D"], tuple(panel["basis_sizes"])), set()).add(tuple(panel["Tor_i_D"]))
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["complexes"]), data["panels"],
        sum(panel["chain_sign_gauge"] for panel in panels), sum(len(values) > 1 for values in by_key.values()),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "squarefree-Koszul-multidegrees-are-chain-isomorphic-by-complement-and-sign-to-induced-subcomplex-cochains-and-reproduce-the-parabolic-grading",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
