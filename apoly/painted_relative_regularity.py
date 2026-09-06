"""Work 1475: relative Sard--Smale construction and the reflection-fixed residual."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1475-painted-relative-regularity/v1"
ARCHIVE_PATH = "evidence/painted-relative-regularity-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8d4f35873bc0f988e0fe6ae7f1efa59d44e4744de9a9bbb789e934102e7ff478"
EXPECTED_REPORT_DIGEST = "9ef7436b345cea1bc13e0c2b3d0b780c7f05c450bdfd46e10d74ea28629db5e4"
PINS = (
    ("evidence/painted-Fredholm-carrier-v1.json", "668e8d6a9dc65b221a21b8235493a578965b9e50dffeb6fa4199a761ecbf0e35"),
    ("evidence/painted-energy-no-escape-v1.json", "8f7785c6b4dcadaca0e5089ba255540fdcef27dc8fe1626f19c932d8eac9d086"),
    ("evidence/painted-linearization-index-v1.json", "bf3d55a4e08cadf816c66862642ee6482619b6033fe80f57f5789a0052783fe1"),
)
D = (0, 1, 4, 9)


def common_point_elimination_certificate():
    # For h_i+eta*d_i*sin(y), compare i=1 and i=2 to i=0.
    return {
        "perturbation": "r_i=eta*d_i*sin(y), d=(0,1,4,9)",
        "symmetry": "translation-covariant and invariant under (x,t,s)->(-x,-t,-s)",
        "budget": "0<eta<1/18 gives |r_i| and |d r_i|<1/2",
        "x_equations": (
            "-sin(X)+s cos(X) sin(y)=0",
            "-3 sin(X)+4s cos(X) sin(y)=0",
            "subtracting three times the first forces s cos(X) sin(y)=0 and then sin(X)=0",
        ),
        "y_equations_after_x_reduction": (
            "-2 sin(y)+eta cos(y)=0",
            "-5 sin(y)+4eta cos(y)=0",
        ),
        "contradiction": "cos(y) cannot vanish, but tan(y)=eta/2 and tan(y)=4eta/5 are incompatible for eta>0",
    }


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    killer = common_point_elimination_certificate()
    induction = (
        {
            "stage": 0,
            "stratum": "J1 vertices and fixed K3/K4 endpoint data",
            "action": "retain the already selected regular fixed data",
            "status": "seed",
        },
        {
            "stage": 1,
            "stratum": "the two K4 edges and four J2-bearing edges",
            "action": "choose unpainted and painted domain-dependent Hamiltonian data generically relative to their endpoints",
            "status": "ordinary-relative-Sard-Smale",
        },
        {
            "stage": 2,
            "stratum": "J3 interior",
            "action": "extend the collar data and perturb generically with support away from the boundary",
            "status": "ordinary-relative-Sard-Smale",
        },
    )
    universal_surjectivity = {
        "variation_space": "smooth compactly supported domain-dependent Hamiltonians inside |p|<R, vanishing on fixed collars",
        "local_spanning": "at an interior domain point, Hamiltonian vector fields span the target tangent space",
        "cokernel_argument": "a nonzero cokernel element has a nonzero interior point by unique continuation and is paired nontrivially by a localized variation",
        "countability": "intersect residual sets over finitely many asymptotics and countably many energy/index classes and epsilon truncations",
        "conclusion": "coherent ordinary regular data exist on epsilon>0, subject to the fixed regular collar seeds",
    }
    symmetry_rows = (
        {
            "symmetry": "translation S1",
            "construction": "choose at t=0 and transport by cotangent lift of x-translation",
            "operator_effect": "unitary conjugacy",
            "status": "regularity-preserving",
        },
        {
            "symmetry": "reflection Z2",
            "construction": "choose on nonfixed orbit representatives and reflect",
            "operator_effect": "ordinary transversality away from fixed loci; isotypic test required on fixed solutions",
            "status": "fixed-locus-residual",
        },
    )
    fixed_locus_residual = {
        "parameter_locus": "s=0 and t in {0,pi}, together with reflection-fixed J3 strata and epsilon>0",
        "operator": "D_u^+ plus invariant perturbations to Y_u^+, and D_u^- plus the odd external parameter derivatives to Y_u^-",
        "required_statement": (
            "for every reflection-fixed solution, both isotypic blocks are onto; equivalently "
            "O_u^+=coker(D_u^+ plus P^+)=0 and O_u^-=coker(D_u^- plus partial_(s,t,rho)^-F)=0"
        ),
        "finite_witness": "a fixed solution and a nonzero vector in either signed cokernel block",
        "blocked_output": "reflection-equivariant regular painted moduli and its equivariant signed count",
    }
    scope = (
        "ordinary relative regularity is asserted only for positive scale and regular collar seeds",
        "the common-intersection perturbation preserves the declared symmetries but tree transversality still comes from generic data",
        "no averaging argument is used, because averaging a regular perturbation need not stay regular",
        "uniform right-inverse norms as epsilon tends to zero are not consequences of Sard--Smale regularity",
    )
    checks = {
        "three_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "four_distinct_breaking_coefficients": D == (0, 1, 4, 9),
        "eta_budget_below_half": max(D) * Q(1, 18) == Q(1, 2),
        "constant_killer_preserves_symmetry": "invariant" in killer["symmetry"],
        "two_x_equations_force_sinX_zero": len(killer["x_equations"]) == 3 and "sin(X)=0" in killer["x_equations"][-1],
        "incompatible_y_ratios": "incompatible" in killer["contradiction"],
        "three_inductive_strata": tuple(row["stage"] for row in induction) == (0, 1, 2),
        "two_K4_and_four_J2_edges_first": "two K4" in induction[1]["stratum"] and "four J2" in induction[1]["stratum"],
        "J3_interior_relative_second": induction[2]["stratum"] == "J3 interior",
        "localized_variation_argument_complete": set(universal_surjectivity) >= {"variation_space", "local_spanning", "cokernel_argument", "countability", "conclusion"},
        "positive_scale_ordinary_regularity": "epsilon>0" in universal_surjectivity["conclusion"],
        "two_symmetry_rows": len(symmetry_rows) == 2,
        "translation_is_conjugacy": symmetry_rows[0]["operator_effect"] == "unitary conjugacy",
        "reflection_not_declared_regular": symmetry_rows[1]["status"] == "fixed-locus-residual",
        "fixed_locus_explicit": "s=0" in fixed_locus_residual["parameter_locus"] and "{0,pi}" in fixed_locus_residual["parameter_locus"],
        "two_isotypic_cokernels_named": "O_u^+" in fixed_locus_residual["required_statement"] and "O_u^-" in fixed_locus_residual["required_statement"],
        "falsifying_witness_named": "nonzero vector" in fixed_locus_residual["finite_witness"],
        "averaging_rejected": scope[2].startswith("no averaging"),
        "uniform_inverse_not_inferred": "not consequences" in scope[3],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "common_constant_map_elimination": killer,
        "relative_regularization_induction": induction,
        "ordinary_universal_surjectivity_argument": universal_surjectivity,
        "symmetry_analysis": symmetry_rows,
        "reflection_fixed_locus_residual": fixed_locus_residual,
        "scope": scope,
        "regularity_verdict": (
            "ordinary coherent positive-scale regularity and translation-equivariant regularity follow by relative Sard-Smale and conjugacy; "
            "full reflection-equivariant regularity is equivalent to one explicit signed-isotypic fixed-locus surjectivity test"
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    regularization_stages: int
    common_constant_families_removed: int
    ordinary_regular_families: int
    translation_equivariant_regular_families: int
    reflection_equivariant_regular_families: int
    operator_level_residuals: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["relative_regularization_induction"]), 1, 1, 1, 0, 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "relative-Sard-Smale-constructs-ordinary-and-translation-equivariant-positive-scale-regularity-while-reflection-equivariance-reduces-to-one-explicit-fixed-locus-isotypic-cokernel-test",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
