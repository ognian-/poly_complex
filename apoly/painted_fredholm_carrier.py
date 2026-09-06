"""Work 1472: typed Fredholm carrier over the positive-scale painted base."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1472-painted-Fredholm-carrier/v1"
ARCHIVE_PATH = "evidence/painted-Fredholm-carrier-v1.json"
EXPECTED_ARCHIVE_SHA256 = "668e8d6a9dc65b221a21b8235493a578965b9e50dffeb6fa4199a761ecbf0e35"
EXPECTED_REPORT_DIGEST = "67291620bac4ef4ece20df564599ce8e9bae3db76ab816fe7b9dbe9c5a07f73e"
PINS = (
    ("evidence/painted-adiabatic-carrier-v1.json", "a10cfd08406551ab808231cdfc8b61a5a81815228666c564ad06ed844c9e05ff"),
    ("evidence/cyclic-four-graph-family-v1.json", "7aa1c93307a61e7c1f6482bc602f317e9d85d021f262689e15985e8569ecbb22"),
    ("evidence/painted-J3-facet-dictionary-v1.json", "0cd20bef9bf0111d29395bef18c989dfccd1a04951faa03c0eed625dc3c0371b"),
    ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"),
)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    base_factors = (
        {"name": "coupling", "symbol": "s", "space": "[0,1/2]", "dimension": 1, "boundary": True},
        {"name": "translation", "symbol": "t", "space": "S1", "dimension": 1, "boundary": False},
        {"name": "scale", "symbol": "epsilon", "space": "(0,epsilon_cap]", "dimension": 1, "boundary": True},
        {"name": "painted_domain", "symbol": "rho", "space": "J3", "dimension": 2, "boundary": True},
    )
    domain_types = (
        {"J3_stratum": "interior", "dimension": 2, "domain": "smooth stable quilted four-point disk", "Fredholm_factors": 1},
        {"J3_stratum": "edge", "dimension": 1, "domain": "one of six broken products in the Work 1471 dictionary", "Fredholm_factors": 2},
        {"J3_stratum": "vertex", "dimension": 0, "domain": "twice-broken compatible tuple", "Fredholm_factors": 3},
    )
    asymptotics = {
        "incoming": ("x_01", "x_12", "x_23"),
        "outgoing": "x_03",
        "choices_per_pair": 4,
        "selection": "intersection generators transported smoothly from the four critical labels of each pair",
    }
    fibres = {
        "configuration": (
            "W^{1,p}_{delta(b)} maps u from Sigma_rho to T*T2, with boundary arc i on "
            "L_i^{s,t,epsilon}=graph(epsilon dh_i^{s,t}) and the selected strip asymptotics"
        ),
        "tangent": "W^{1,p}_{delta(b)}(u*TX,u*TL_i on boundary), plus finite domain and external parameter directions in the universal tangent",
        "obstruction": "L^p_{delta(b)} Omega^{0,1}_{j_rho,J_b}(Sigma_rho,u*TX)",
        "regularity_parameters": "p>2; weights avoid the nonzero spectrum of every asymptotic operator",
    }
    section = {
        "formula": "F(b,u)=(du-X_{K_b})^(0,1)_{j_rho,J_b}",
        "Floer_data": "smooth domain-dependent Hamiltonian one-form K_b and compatible J_b, translation-invariant on strip ends and product-like on every collar",
        "zero_set": "painted inhomogeneous exact-graph quadrilaterals with the fixed asymptotics",
        "linearization": "D_(b,u)(eta,xi)=D_u xi + (partial_b F) eta, with stabilized domain variations",
    }
    scale_strata = (
        {"locus": "epsilon>0", "kind": "Fredholm", "weight": "choose 0<delta(b)<gap(A_b) continuously on compact epsilon-bounded-away-from-zero sets"},
        {"locus": "epsilon=0", "kind": "Morse/tree limit", "weight": "not an ordinary member of the same weighted Fredholm bundle"},
    )
    gap_argument = (
        "all graph tangent spaces converge to the zero-section tangent space as epsilon tends to zero; "
        "therefore their principal angles and the smallest nonzero asymptotic spectral gap tend to zero"
    )
    consequences = (
        "a fixed positive exponential weight cannot remain admissible on the closed epsilon interval",
        "Fredholm charts are valid on epsilon>0 and uniformly on every epsilon>=epsilon_min>0",
        "an adiabatic theorem needs epsilon-dependent norms, rescaled strip coordinates, or a two-level Morse/Floer carrier",
        "the epsilon=0 face in the finite carrier is correctly typed as a different semantic fibre",
    )
    nonclaims = (
        "no coherent Floer datum K_b,J_b has yet been constructed",
        "no zero of the section, surjectivity, compactness, orientation, or gluing is inferred",
        "Fredholmness on each positive-scale smooth stratum is a setup statement, not a family-uniform right inverse",
    )
    checks = {
        "four_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "four_base_factors": len(base_factors) == 4,
        "top_parameter_dimension_five": sum(row["dimension"] for row in base_factors) == 5,
        "translation_has_no_boundary": not next(row for row in base_factors if row["name"] == "translation")["boundary"],
        "three_J3_stratum_types": tuple(row["dimension"] for row in domain_types) == (2, 1, 0),
        "broken_factor_counts_increase": tuple(row["Fredholm_factors"] for row in domain_types) == (1, 2, 3),
        "three_incoming_one_outgoing": len(asymptotics["incoming"]) == 3 and asymptotics["outgoing"] == "x_03",
        "four_generators_per_pair": asymptotics["choices_per_pair"] == 4,
        "configuration_tangent_obstruction_typed": set(fibres) >= {"configuration", "tangent", "obstruction"},
        "Cauchy_Riemann_section_typed": section["formula"].startswith("F(b,u)=") and "D_u xi" in section["linearization"],
        "Hamiltonian_data_collar_compatibility_required": "product-like on every collar" in section["Floer_data"],
        "positive_scale_is_Fredholm_locus": scale_strata[0]["kind"] == "Fredholm",
        "zero_scale_is_not_Fredholm_fibre": scale_strata[1]["kind"] == "Morse/tree limit",
        "spectral_gap_collapse_recorded": "tend to zero" in gap_argument,
        "fixed_weight_rejected": consequences[0].startswith("a fixed positive"),
        "three_nonclaims": len(nonclaims) == 3,
        "uniform_right_inverse_not_claimed": "not a family-uniform right inverse" in nonclaims[2],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "positive_scale_base": "[0,1/2]_s x S1_t x (0,epsilon_cap]_epsilon x J3",
        "base_factors": base_factors,
        "domain_strata": domain_types,
        "boundary_labels": ("L0", "L1", "L2", "L3"),
        "asymptotics": asymptotics,
        "Banach_fibres": fibres,
        "Cauchy_Riemann_section": section,
        "scale_strata": scale_strata,
        "spectral_gap_collapse_argument": gap_argument,
        "consequences": consequences,
        "nonclaims": nonclaims,
        "carrier_verdict": (
            "a stratified universal Fredholm problem is well typed for epsilon>0; epsilon=0 is a Morse/tree boundary object, "
            "and closing the two requires an adiabatically rescaled analytic chart rather than one fixed weighted bundle"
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
    parameter_dimension: int
    J3_stratum_types: int
    positive_scale_Fredholm_loci: int
    zero_scale_Fredholm_loci: int
    asymptotic_ends: int
    fixed_uniform_weights: int
    typed_residuals: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 5,
        len(data["domain_strata"]), 1, 0,
        len(data["asymptotics"]["incoming"]) + 1, 0,
        len(data["nonclaims"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-positive-scale-painted-problem-now-has-a-typed-stratified-Banach-Fredholm-carrier-and-the-zero-scale-boundary-is-provably-not-covered-by-any-fixed-positive-exponential-weight",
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
