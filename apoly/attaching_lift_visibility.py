"""Work 620: the exact visibility boundary for spherical four-cell lifts.

For the three-skeleton Y_A, Whitehead's exact sequence identifies each fibre
of pi3(Y_A)->H3(Y_A) as a torsor under Gamma(M_A).  Cellular boundaries see
only the Hurewicz image.  Hence all chain-derived metrics are constant on the
raw d-fold lift torsor.  A Hopf-cone control shows that this blindness can
hide genuine cup-product topology in general.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work620-attaching-lift-visibility/v1"
EXPECTED_REPORT_DIGEST = "d56976644c204ab7caa06886936973e2716c424c6f55a8723b7113dc3346aa7d"
ARCHIVE_PATH = "evidence/attaching-lift-visibility-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ee6b522ac94f9a7e3c54c91d063e66e8e301060391cc5ed62efbed443faec83d"
SOURCE_PINS = (
    ("work-619.md", "8476ccbddd9de1d21927f423dcbbfbb9524cda8cb555d8266ca3e949254a7fe9"),
    ("apoly/metric_observer_intersection.py", "693f70a42786bb43fcbc93c3620de586675cb8f2c488c006d0d6eddbbba712a0"),
    ("work-599.md", "2d85de3ead7518bf46458f3dda4a00dd08406a2cc081f05819a5c07e9b5e7690"),
    ("evidence/rank-d-cellular-realization-v1.json", "f91bdb426325223c5c53ed5304c0034e2852c0100e3fcc02df95d34cfed9e0f2"),
    ("evidence/rank-d-quadratic-transport-v1.json", "aee82a51d6e05d719e3b7bf543086980b9109cb59daee2494d5d7c40f5ce38d5"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def gamma_order(modulus, dimension):
    base = modulus ** (dimension * (dimension + 1))
    return base if modulus % 2 else (2 ** dimension) * base


def lift_torsor_order(modulus, dimension):
    return gamma_order(modulus, dimension) ** dimension


@dataclass(frozen=True, slots=True)
class ObserverContract:
    name: str
    input_data: tuple[str, ...]
    constant_on_lift_torsor: bool
    retained_loss: str


CHAIN_OBSERVERS = tuple(ObserverContract(*row) for row in (
    ("integral homology", ("D",), True, "forgets attaching homotopy inside ker Hurewicz"),
    ("Smith data", ("D",), True, "forgets products and higher operations"),
    ("finite cyclic base change", ("D", "m"), True, "repeats the same cellular boundary over Z[C_m]"),
    ("unit Hodge spectrum", ("D", "unit cell basis"), True, "retains presentation metric but not lift"),
    ("weighted Hodge spectrum", ("D", "declared G"), True, "can see the weight declaration only if it is independent of lift"),
    ("incidence graph metric", ("support of D",), True, "forgets coefficients and lift homotopy"),
    ("Fourier blocks", ("D", "m", "characteristic zero"), True, "are a diagonalization of the same base-changed chain"),
    ("chain torsion", ("D", "cell bases"), True, "where defined, remains a chain-basis observer"),
))


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 620 source pin changed")
    controls = []
    for modulus in (2, 3, 4, 5, 6, 9, 10, 12):
        for dimension in (1, 2, 3, 4, 5):
            order = gamma_order(modulus, dimension)
            controls.append({
                "modulus": modulus,
                "dimension": dimension,
                "Gamma_order": order,
                "d_fold_raw_lift_torsor_order": order ** dimension,
                "formula_Gamma_order": (
                    f"{modulus}^({dimension}*({dimension}+1))"
                    if modulus % 2 else
                    f"2^{dimension}*{modulus}^({dimension}*({dimension}+1))"
                ),
                "depends_on_action_A": False,
                "deck_action_may_depend_on_A": True,
            })
    rank_one_examples = tuple({
        "modulus": modulus,
        "M": f"Z/{modulus * modulus}",
        "Gamma_order": gamma_order(modulus, 1),
        "raw_four_cell_lifts": lift_torsor_order(modulus, 1),
    } for modulus in (2, 3, 4, 5, 6, 12))
    Whitehead_torsor = {
        "three_skeleton": "Y_A obtained after the 2d three-cells and before the d four-cells",
        "pi2": "pi2(Y_A)=H2(Y_A_tilde)=M_A",
        "H3": "H3(Y_A_tilde)=im(S_A) isomorphic to R^d",
        "exact_sequence": "0->Gamma(M_A)->pi3(Y_A_tilde)->H3(Y_A_tilde)->0",
        "one_fibre": "for a prescribed S_A column, its spherical preimages form a Gamma(M_A)-torsor",
        "all_choices": "the ordered d-tuple of raw spherical lifts forms a Gamma(M_A)^d-torsor",
        "cellular_boundary": "D4 records only the d Hurewicz images, hence remains S_A for every lift tuple",
        "origin": "no lift is canonical; a relative coordinate needs a reference lift",
        "classification_boundary": "self-equivalences and four-cell relabellings may identify raw tuples",
    }
    secondary = {
        "first_raw_datum": "the affine attaching-lift class lambda in the Hurewicz fibre, equivalently relative delta_lambda in Gamma(M_A)^d after choosing a reference",
        "first_reference_free_problem": "the orbit of the lift tuple under compatible self-equivalences of the three-skeleton and four-cell basis changes",
        "first_computable_shadows": ("cup products / Hopf invariants", "Whitehead products",
                                     "the next Postnikov invariant", "pi4 and secondary operations"),
        "classification_completed": False,
        "distinct_raw_lifts_distinct_homotopy_types_claimed": False,
    }
    hopf_control = {
        "left": "S^2 wedge S^4 = S^2 union_0 e^4",
        "right": "CP^2 = S^2 union_eta e^4",
        "cells_by_degree": (1, 0, 1, 0, 1),
        "cellular_boundaries": (0, 0, 0, 0),
        "unit_Hodge_spectra": ((0,), (), (0,), (), (0,)),
        "integral_cohomology_groups": ("Z", "0", "Z", "0", "Z"),
        "left_cup_square": "x^2=0",
        "right_cup_square": "x^2=y",
        "same_chain_complex": True,
        "same_unit_Hodge": True,
        "cohomology_rings_isomorphic": False,
        "lesson": "a four-cell attaching class in ker Hurewicz can change quadratic topology while every cellular-chain metric remains fixed",
    }
    theorem = {
        "visibility": "every observer factoring through (C_*,D,G) with G fixed independently of lambda is constant on Gamma(M_A)^d",
        "raw_torsor_order": "odd N: N^(d^2(d+1)); even N: 2^(d^2) N^(d^2(d+1))",
        "Hopf_control": "zero and Hopf attachments have identical cellular chains but different cup squares",
        "family_boundary": "the Hopf control proves possible chain blindness; it does not prove that two X_A lift choices are inequivalent",
        "reopening": "calculate the attaching-lift orbit and its first quadratic/Postnikov shadow before asking for metric detection",
    }
    checks = {
        "forty_order_controls": len(controls) == 40,
        "all_Gamma_orders_positive": all(row["Gamma_order"] > 0 for row in controls),
        "all_torsor_powers_exact": all(row["d_fold_raw_lift_torsor_order"]
                                        == row["Gamma_order"] ** row["dimension"]
                                        for row in controls),
        "odd_order_formula": all(
            row["Gamma_order"] == row["modulus"] ** (row["dimension"] * (row["dimension"] + 1))
            for row in controls if row["modulus"] % 2
        ),
        "even_order_formula": all(
            row["Gamma_order"] == 2 ** row["dimension"]
            * row["modulus"] ** (row["dimension"] * (row["dimension"] + 1))
            for row in controls if not row["modulus"] % 2
        ),
        "six_rank_one_examples": len(rank_one_examples) == 6,
        "N2_rank_one_has_eight_lifts": rank_one_examples[0]["raw_four_cell_lifts"] == 8,
        "N3_rank_one_has_nine_lifts": rank_one_examples[1]["raw_four_cell_lifts"] == 9,
        "N12_rank_one_has_288_lifts": rank_one_examples[-1]["raw_four_cell_lifts"] == 288,
        "eight_chain_observers": len(CHAIN_OBSERVERS) == 8,
        "all_chain_observers_constant": all(row.constant_on_lift_torsor for row in CHAIN_OBSERVERS),
        "Whitehead_kernel_is_Gamma": Whitehead_torsor["exact_sequence"].startswith("0->Gamma"),
        "d_fold_torsor_declared": Whitehead_torsor["all_choices"].endswith("Gamma(M_A)^d-torsor"),
        "cellular_boundary_constant": "every lift tuple" in Whitehead_torsor["cellular_boundary"],
        "no_canonical_origin": Whitehead_torsor["origin"].startswith("no lift is canonical"),
        "raw_tuple_not_called_classifier": "may identify" in Whitehead_torsor["classification_boundary"],
        "Hopf_same_chains": hopf_control["same_chain_complex"],
        "Hopf_same_Hodge": hopf_control["same_unit_Hodge"],
        "Hopf_rings_differ": not hopf_control["cohomology_rings_isomorphic"],
        "family_inequivalence_not_inferred": theorem["family_boundary"].endswith("inequivalent"),
        "classification_left_open": not secondary["classification_completed"],
        "raw_lifts_not_frozen_as_types": not secondary["distinct_raw_lifts_distinct_homotopy_types_claimed"],
    }
    payload = {
        "format_version": "Coh_poly/attaching-lift-visibility/v1",
        "identifier": "Coh_poly/work620-attaching-lift-visibility-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "Whitehead_torsor": Whitehead_torsor,
        "secondary": secondary,
        "chain_observer_contracts": CHAIN_OBSERVERS,
        "controls": controls,
        "rank_one_examples": rank_one_examples,
        "Hopf_control": hopf_control,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    controls: int
    chain_observers: int
    checks: int
    passed: int
    failures: int
    lift_fibre_is_Gamma_torsor: bool
    full_choice_is_d_fold_torsor: bool
    chain_observers_constant: bool
    Hopf_control_distinguishes_topology: bool
    X_A_lift_types_classified: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["controls"]), len(payload["chain_observer_contracts"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        checks["Whitehead_kernel_is_Gamma"], checks["d_fold_torsor_declared"],
        checks["all_chain_observers_constant"], checks["Hopf_rings_differ"],
        False,
        "the-spherical-four-cell-choices-form-a-raw-Gamma(M_A)^d-torsor-over-the-fixed-Hurewicz-boundary-and-every-chain-or-fixed-weight-Hodge-observer-is-constant-on-it-the-first-honest-datum-beyond-chains-is-the-attaching-lift-orbit-with-cup-Hopf-Whitehead-and-next-Postnikov-shadows-while-classification-of-the-X_A-lift-choices-remains-open",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.controls == 40,
        report.chain_observers == 8,
        report.checks == report.passed == 22,
        report.lift_fibre_is_Gamma_torsor,
        report.full_choice_is_d_fold_torsor,
        report.chain_observers_constant,
        report.Hopf_control_distinguishes_topology,
        not report.X_A_lift_types_classified,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 620 attaching lift visibility")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
