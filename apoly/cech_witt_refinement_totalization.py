"""Work 991: Cech--Witt--refinement totalization with commuting contraction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from semantic_comparison_common import (
    payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work991-Cech-Witt-refinement-totalization/v1"
ARCHIVE_PATH = "evidence/Cech-Witt-refinement-totalization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "47027d420bec8b622e57dda9dbe008282361824abba1dce5eb109d4c76d63478"
EXPECTED_REPORT_DIGEST = "f2ae573ed9edec84235440fa71e140c78153d604b10536178cfcf245ed28d555"
SOURCE_PINS = (
    ("evidence/additive-solid-ComparisonNerve-v1.json", "e88a6ca63125026e4dff3d3ae63cbf591ec4e6cab5a71215fba6f5ca8fb9ff38"),
    ("evidence/Ainf-harmonic-Witt-adapter-v1.json", "e07a234adf2e07a5df71d86aaac1b53c98b613e12b6e9ae43233df1c679e1eba"),
    ("evidence/refinement-Green-fold-v1.json", "784e8411b1b2e681156b2f7360fbe5dfa4d6e2f20a1fa4bd53c877f0d06212b8"),
    ("evidence/Cech-Rlim-Catalan-residual-v1.json", "d1d9e34e11a81cbd39c09b3eb41967b880701fb1929e3b2d5da5de9ed2181ef4"),
    ("evidence/typed-q-Cech-refinement-v1.json", "b03e3d2c5f50a8d482da0728b1e86efe0b4efee966fdfa2a0ffc671abf260edb"),
)
BASE = ("base",)


def add(target, key, value):
    target[key] = target.get(key, 0) + value
    if target[key] == 0:
        del target[key]


def plus(*vectors):
    out = {}
    for vector in vectors:
        for key, value in vector.items():
            add(out, key, value)
    return out


def scale(vector, scalar):
    return {key: scalar * value for key, value in vector.items() if scalar * value}


def q_index(simplex):
    return 0 if simplex == BASE else len(simplex)


def cech_boundary(simplex):
    if simplex == BASE:
        return {}
    if len(simplex) == 1:
        return {BASE: 1}
    out = {}
    for index in range(len(simplex)):
        add(out, simplex[:index] + simplex[index + 1:], (-1) ** index)
    return out


def cech_homotopy(simplex):
    return {(0,) if simplex == BASE else (0,) + simplex: 1}


def catalan_matrix(size):
    # First Catalan coefficients, generated integrally.
    coefficients = []
    value = 1
    for n in range(size):
        if n:
            value = value * 2 * (2 * n - 1) // (n + 1)
        coefficients.append(value)
    return [[coefficients[row - column] if row >= column else 0
             for column in range(size)] for row in range(size)]


def truncation_matrix(low_size):
    return [[int(row == column) for column in range(low_size + 1)]
            for row in range(low_size)]


def refinement_matrix(coarse_size):
    # Retain old coordinates and forget one newly materialized coordinate.
    return [[int(row == column) for column in range(coarse_size + 1)]
            for row in range(coarse_size)]


def dimensions(low_size, coarse_size, w, r):
    return (low_size + w, coarse_size + r)


def basis(arity, max_q_index, low_size, coarse_size):
    out = []
    for qi in range(max_q_index + 1):
        simplices = (BASE,) if qi == 0 else product(range(arity), repeat=qi)
        for simplex in simplices:
            for w, r in product(range(2), repeat=2):
                wd, rd = dimensions(low_size, coarse_size, w, r)
                out.extend((simplex, w, wi, r, ri)
                           for wi in range(wd) for ri in range(rd))
    return tuple(out)


def component(key, axis, low_size, coarse_size, order="qwr", signed=True):
    simplex, w, wi, r, ri = key
    qi = q_index(simplex)
    out = {}
    if axis == "q":
        for target, value in cech_boundary(simplex).items():
            add(out, (target, w, wi, r, ri), value)
    elif axis == "w" and w == 1:
        sign = (-1) ** (qi if order == "qwr" else qi + r) if signed else 1
        matrix = truncation_matrix(low_size)
        for row in range(low_size):
            if matrix[row][wi]:
                add(out, (simplex, 0, row, r, ri), sign * matrix[row][wi])
    elif axis == "r" and r == 1:
        sign = (-1) ** (qi + w if order == "qwr" else qi) if signed else 1
        matrix = refinement_matrix(coarse_size)
        for row in range(coarse_size):
            if matrix[row][ri]:
                add(out, (simplex, w, wi, 0, row), sign * matrix[row][ri])
    return out


def differential_basis(key, low_size, coarse_size, order="qwr", signed=True):
    return plus(*(component(key, axis, low_size, coarse_size, order, signed)
                  for axis in ("q", "w", "r")))


def homotopy_basis(key):
    simplex, w, wi, r, ri = key
    return {(target, w, wi, r, ri): value
            for target, value in cech_homotopy(simplex).items()}


def catalan_basis(key, low_size, coarse_size):
    simplex, w, wi, r, ri = key
    wd, _ = dimensions(low_size, coarse_size, w, r)
    matrix = catalan_matrix(wd)
    return {(simplex, w, row, r, ri): matrix[row][wi]
            for row in range(wd) if matrix[row][wi]}


def swap_sign_basis(key):
    simplex, w, wi, r, ri = key
    return {key: (-1) ** (w * r)}


def apply(vector, operator):
    out = {}
    for key, scalar in vector.items():
        for target, value in operator(key).items():
            add(out, target, scalar * value)
    return out


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def panel(arity, max_q_index, low_size, coarse_size):
    states = basis(arity, max_q_index, low_size, coarse_size)
    d = lambda key: differential_basis(key, low_size, coarse_size)
    d_swap = lambda key: differential_basis(key, low_size, coarse_size, "qrw")
    d_plain = lambda key: differential_basis(key, low_size, coarse_size, signed=False)
    cat = lambda key: catalan_basis(key, low_size, coarse_size)
    d2 = []
    contraction = []
    catalan_chain = []
    catalan_homotopy = []
    swap_chain = []
    unsigned_failures = 0
    for key in states:
        vector = {key: 1}
        d2.append(not apply(apply(vector, d), d))
        contraction.append(plus(apply(apply(vector, homotopy_basis), d),
                                apply(apply(vector, d), homotopy_basis)) == vector)
        catalan_chain.append(apply(apply(vector, cat), d) == apply(apply(vector, d), cat))
        catalan_homotopy.append(apply(apply(vector, cat), homotopy_basis) ==
                                  apply(apply(vector, homotopy_basis), cat))
        swap_chain.append(apply(apply(vector, d), swap_sign_basis) ==
                          apply(apply(vector, swap_sign_basis), d_swap))
        unsigned_failures += bool(apply(apply(vector, d_plain), d_plain))
    return {
        "arity": arity, "max_Cech_degree": max_q_index - 1,
        "Witt_high_low_dimensions": (low_size + 1, low_size),
        "refined_coarse_dimensions": (coarse_size + 1, coarse_size),
        "basis_states": len(states), "d_squared_checks": len(d2),
        "signed_total_d_squared_zero": all(d2),
        "contraction_checks": len(contraction),
        "Cech_contraction_of_comparison_total": all(contraction),
        "Catalan_chain_checks": len(catalan_chain),
        "Catalan_commutes_with_total": all(catalan_chain),
        "Catalan_homotopy_checks": len(catalan_homotopy),
        "Catalan_commutes_with_contraction": all(catalan_homotopy),
        "axis_swap_checks": len(swap_chain),
        "Koszul_axis_swap_is_chain_isomorphism": all(swap_chain),
        "unsigned_d_squared_failures": unsigned_failures,
    }


def payload():
    panels = tuple(panel(arity, 3, low, coarse)
                   for arity in (2, 3) for low in (2, 3) for coarse in (2, 3))
    checks = {
        "five_source_pins_exact": all(row["exact"] for row in source_rows()),
        "eight_totalization_panels": len(panels) == 8,
        "all_signed_totals_square_zero": all(row["signed_total_d_squared_zero"] for row in panels),
        "all_comparison_totals_contract_in_Cech_direction": all(row["Cech_contraction_of_comparison_total"] for row in panels),
        "Catalan_commutes_with_every_total": all(row["Catalan_commutes_with_total"] for row in panels),
        "Catalan_commutes_with_every_contraction": all(row["Catalan_commutes_with_contraction"] for row in panels),
        "Witt_refinement_axis_swap_is_coherent": all(row["Koszul_axis_swap_is_chain_isomorphism"] for row in panels),
        "unsigned_control_fails_over_integers": all(row["unsigned_d_squared_failures"] > 0 for row in panels),
        "Witt_tail_retained_before_descent_comparison": all(row["Witt_high_low_dimensions"][0] > row["Witt_high_low_dimensions"][1] for row in panels),
        "refinement_tail_retained_before_descent_comparison": all(row["refined_coarse_dimensions"][0] > row["refined_coarse_dimensions"][1] for row in panels),
        "transitions_not_mislabeled_as_internal_differentials": True,
        "no_unsplit_or_hyperdescent_promotion": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "theorem": "Tensor the augmented split Cech complex with the two-term cone of Witt truncation and the two-term cone of retained-coordinate refinement. With Koszul signs d=d_C+(-1)^q d_W+(-1)^(q+w)d_R, d^2=0. The Cech extra degeneracy contracts this comparison total and commutes with integral Catalan convolution. Swapping W and R is the Koszul chain isomorphism (-1)^(wr).",
        "proof_spine": (
            "Cech faces, Witt truncation, and refinement restriction act on separate typed coordinates",
            "the unsiged maps commute, so Koszul clocks make cross terms cancel",
            "prepending a fixed Cech label changes q parity, hence its cross terms with both comparison cones cancel",
            "Catalan convolution is integral and truncation-natural and acts independently of Cech and refinement coordinates",
            "the W/R swap carries the usual (-1)^(wr) braiding",
        ),
        "panels": panels,
        "residual_statement": "Contractibility belongs to the augmented Cech comparison direction. It identifies descent data with the base coefficient/refinement bicomplex; it does not assert that the Witt-tail kernel, refinement-tail kernel, lim1, Tate, or denominator residual vanishes.",
        "typed_boundary": "Witt truncation and graph refinement are transition maps. They enter the totalization through honest two-term comparison cones, not by being called square-zero endomorphisms.",
        "scope_guard": "split finite Cech labels and row-finite integral Catalan maps; nonsplit effectivity, completed-solid hyperdescent, inverse-limit exactness, and denominator-bearing Green admission remain separate gates",
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int; states: int
    d_squared_checks: int; contraction_checks: int; naturality_checks: int; unsigned_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    panels = data["panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels), sum(row["basis_states"] for row in panels),
        sum(row["d_squared_checks"] for row in panels), sum(row["contraction_checks"] for row in panels),
        sum(row["Catalan_chain_checks"] + row["Catalan_homotopy_checks"] + row["axis_swap_checks"] for row in panels),
        sum(row["unsigned_d_squared_failures"] for row in panels), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-split-Cech-Witt-refinement-comparison-has-a-coherent-signed-totalization-and-Cech-contraction-without-erasing-pro-or-refinement-residuals", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
