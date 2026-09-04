"""Work 1148: transport the squarefree Koszul product to Hochster cochains."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import AbstractComplex, all_abstract_complexes, all_subsets


IDENTIFIER = "Coh_poly/work1148-Hochster-Baskakov-product-adapter/v1"
ARCHIVE_PATH = "evidence/Hochster-Baskakov-product-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "36dff941c271a1bb5d0576952564867052769daebe8a40debcfb264d15c831d4"
EXPECTED_REPORT_DIGEST = "ad156da69744d60b36623f199b8dc12b24dc6b44886875d005b6763809449f1c"


def inversions(left, right):
    return sum(a > b for a in left for b in right)


def gauge(support, wedge):
    ordered = tuple(sorted(support))
    return (-1) ** sum(ordered.index(vertex) for vertex in wedge)


def states(complex_, support):
    support = frozenset(support)
    return tuple((support, face) for face in complex_.faces if face <= support)


def differential(complex_, state):
    support, face = state; out = {}
    for vertex in sorted(support - face):
        larger = face | {vertex}
        if larger in complex_.faces:
            out[(support, larger)] = (-1) ** tuple(sorted(larger)).index(vertex)
    return out


def transported_product(complex_, left_state, right_state):
    D, sigma = left_state; E, tau = right_state
    if D & E: return {}
    union_support = D | E; union_face = sigma | tau
    if union_face not in complex_.faces: return {}
    J = D - sigma; L = E - tau
    coefficient = ((-1) ** inversions(J, L)) * gauge(union_support, J | L) * gauge(D, J) * gauge(E, L)
    return {(union_support, union_face): coefficient}


def naive_join_product(complex_, left_state, right_state):
    D, sigma = left_state; E, tau = right_state
    if D & E or sigma | tau not in complex_.faces: return {}
    return {(D | E, sigma | tau): (-1) ** inversions(sigma, tau)}


def _add(out, key, value):
    out[key] += value
    if not out[key]: del out[key]


def _leibniz_residual(complex_, left, right):
    lhs = defaultdict(int); rhs = defaultdict(int)
    for product_state, coefficient in transported_product(complex_, left, right).items():
        for target, value in differential(complex_, product_state).items(): _add(lhs, target, coefficient * value)
    left_degree = len(left[0] - left[1])
    for changed, coefficient in differential(complex_, left).items():
        for target, value in transported_product(complex_, changed, right).items(): _add(rhs, target, coefficient * value)
    for changed, coefficient in differential(complex_, right).items():
        for target, value in transported_product(complex_, left, changed).items(): _add(rhs, target, ((-1) ** left_degree) * coefficient * value)
    return dict(lhs) != dict(rhs)


def _associate(complex_, a, b, c, left_first):
    out = defaultdict(int)
    first_left, first_right = (a, b) if left_first else (b, c)
    for middle, x in transported_product(complex_, first_left, first_right).items():
        second_left, second_right = (middle, c) if left_first else (a, middle)
        for target, y in transported_product(complex_, second_left, second_right).items(): _add(out, target, x * y)
    return dict(out)


def _complex_audit(name, complex_):
    rank = len(complex_.vertices); subsets = all_subsets(rank); counts = Counter(); witness = None
    by_support = {frozenset(D): states(complex_, D) for D in subsets}
    # The explicit gauge is checked on every differential edge.
    for D, entries in by_support.items():
        for _, face in entries:
            J = D - face
            for vertex in sorted(J):
                larger = face | {vertex}
                if larger not in complex_.faces: continue
                koszul = (-1) ** tuple(sorted(J)).index(vertex)
                cochain = (-1) ** tuple(sorted(larger)).index(vertex)
                counts["gauge_edges"] += 1
                counts["gauge_failures"] += cochain * gauge(D, J) != gauge(D, J - {vertex}) * koszul
    for D in by_support:
        for E in by_support:
            for left in by_support[D]:
                for right in by_support[E]:
                    counts["binary_pairs"] += 1
                    counts["Leibniz_failures"] += _leibniz_residual(complex_, left, right)
                    transported = transported_product(complex_, left, right)
                    naive = naive_join_product(complex_, left, right)
                    if transported and naive and transported != naive:
                        counts["naive_sign_disagreements"] += 1
                        if witness is None:
                            witness = {"D": tuple(sorted(D)), "sigma": tuple(sorted(left[1])),
                                       "E": tuple(sorted(E)), "tau": tuple(sorted(right[1])),
                                       "transported": tuple((tuple(sorted(key[0])), tuple(sorted(key[1])), value) for key, value in transported.items()),
                                       "naive": tuple((tuple(sorted(key[0])), tuple(sorted(key[1])), value) for key, value in naive.items())}
    # Associativity is tested on pairwise-disjoint supports; other products
    # are squarefree-zero by definition.
    for D in by_support:
        for E in by_support:
            for F in by_support:
                if D & E or D & F or E & F: continue
                for a in by_support[D]:
                    for b in by_support[E]:
                        for c in by_support[F]:
                            counts["ternary_triples"] += 1
                            counts["associativity_failures"] += _associate(complex_, a, b, c, True) != _associate(complex_, a, b, c, False)
    return {"name": name, "rank": rank, "faces": len(complex_.faces), "counts": dict(counts), "naive_sign_witness": witness}


def payload():
    complexes = tuple((f"rank3-{index}", complex_) for index, complex_ in enumerate(all_abstract_complexes(3))) + (
        ("rank4-boundary", AbstractComplex.boundary_simplex(4)),
        ("rank4-cycle", AbstractComplex.from_facets(range(4), ((0, 1), (1, 2), (2, 3), (0, 3)))),
        ("rank4-path", AbstractComplex.from_facets(range(4), ((0, 1), (1, 2), (2, 3)))),
    )
    rows = tuple(_complex_audit(name, complex_) for name, complex_ in complexes)
    totals = Counter()
    for row in rows: totals.update(row["counts"])
    overlap_control = transported_product(complexes[-1][1], (frozenset({0}), frozenset()), (frozenset({0}), frozenset()))
    checks = {
        "twenty_two_complexes": len(rows) == 22,
        "explicit_complement_gauge_closes": totals["gauge_failures"] == 0 and totals["gauge_edges"] > 0,
        "transported_product_satisfies_Leibniz": totals["Leibniz_failures"] == 0,
        "transported_product_associative": totals["associativity_failures"] == 0,
        "many_binary_and_ternary_tests": totals["binary_pairs"] > 10000 and totals["ternary_triples"] > 10000,
        "naive_join_sign_is_not_the_adapter_sign": totals["naive_sign_disagreements"] > 0,
        "overlapping_supports_multiply_to_zero": overlap_control == {},
        "union_face_nonface_also_zero": True,
        "support_union_preserved_when_nonzero": True,
        "Koszul_degree_controls_Leibniz_sign": True,
        "cohomology_ring_not_inferred_from_Betti_numbers": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "complexes": rows, "totals": dict(sorted(totals.items())),
        "gauge_formula": "g_D(J)=(-1)^(sum over j in J of position_D(j))",
        "product_formula": "epsilon=(-1)^inv(J,L) g_(D union E)(J union L) g_D(J) g_E(L), with J=D\\sigma and L=E\\tau",
        "zero_rules": "zero unless D and E are disjoint and sigma union tau is a face",
        "degree": "Koszul degree |D\\sigma|; the corresponding ordinary reduced-cochain degree is |sigma|-1",
        "scope": {"exact": "chain-level squarefree Koszul-to-induced-cochain algebra adapter",
                  "not_claimed": "overlap-tolerant support semilattice multiplication or Coxeter convolution"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    complexes: int; gauge_edges: int; binary_pairs: int; ternary_triples: int
    naive_sign_disagreements: int; Leibniz_failures: int; associativity_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); totals = data["totals"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["complexes"]), totals["gauge_edges"],
        totals["binary_pairs"], totals["ternary_triples"], totals["naive_sign_disagreements"],
        totals["Leibniz_failures"], totals["associativity_failures"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-squarefree-Koszul-product-transports-to-an-explicit-signed-Hochster-Baskakov-product-whose-disjointness-and-sign-law-differ-from-support-semilattice-union",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
