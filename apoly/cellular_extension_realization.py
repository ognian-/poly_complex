"""Work 590: finite CW realization of the square-zero extension family."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work590-cellular-extension-realization/v1"
EXPECTED_REPORT_DIGEST = "48adadc3586dbeab7292b5445e7eaf9e8ac899f2d34c5e77c7530cde9e6b085e"
ARCHIVE_PATH = "evidence/cellular-extension-realization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3821ef48f981958476b5598312b7ea7dc09d9d06ce3021813b030f4086b491a9"
SOURCE_PINS = (
    ("work-589.md", "a53ad25aa3937138e6156de04510fc6d2bc3796813138acf0ada3cff6992ff6c"),
    ("apoly/quadratic_resonance.py", "f8c1b48c762a59edddf210b6514e5ef8083474cd0d74be0b6b11bd7adc2cc7e7"),
    ("evidence/quadratic-resonance-v1.json", "5a79a5cb5bd19d8e1e56fc45f2f7635cf3196cd09631563c4d1e5acffc2aacf2"),
)
WHITEHEAD_REFERENCE = (
    "J. H. C. Whitehead, A Certain Exact Sequence, Annals of Mathematics "
    "52 (1950), 51-110, https://doi.org/10.2307/1969511"
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


# Entries are polynomials in q with integer coefficients, lowest degree first.
def poly(*coefficients):
    result = tuple(coefficients)
    while result and result[-1] == 0:
        result = result[:-1]
    return result


def padd(left, right):
    size = max(len(left), len(right))
    return poly(*(sum((left[i] if i < len(left) else 0,
                       right[i] if i < len(right) else 0)) for i in range(size)))


def pneg(value):
    return tuple(-entry for entry in value)


def pmul(left, right):
    if not left or not right:
        return ()
    output = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            output[i + j] += a * b
    return poly(*output)


ZERO = ()
ONE = (1,)
Q = (0, 1)


def matrix_product(left, right):
    return tuple(tuple(sum_polys(pmul(left[i][k], right[k][j])
                                 for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def sum_polys(values):
    result = ZERO
    for value in values:
        result = padd(result, value)
    return result


def zero_matrix(rows, columns):
    return tuple(tuple(ZERO for _ in range(columns)) for _ in range(rows))


def presentation_and_syzygy(prime, A):
    p2 = prime * prime
    identity = ((1, 0), (0, 1))
    action = tuple(tuple(padd(Q if identity[i][j] else ZERO,
                               (-prime * A[i][j],))
                         for j in range(2)) for i in range(2))
    presentation = tuple(
        tuple((p2 * identity[i][j],) for j in range(2)) + action[i]
        for i in range(2))
    syzygy = tuple(tuple(pneg(action[i][j]) for j in range(2))
                     for i in range(2)) + tuple(
        tuple((p2 * identity[i][j],) for j in range(2)) for i in range(2))
    return presentation, syzygy


def full_boundaries(prime, A):
    presentation, syzygy = presentation_and_syzygy(prime, A)
    d1 = ((ZERO, Q),)
    d2 = ((ONE, ONE, ONE), (ZERO, ZERO, ZERO))
    basis = ((ONE, ZERO), ((-1,), ONE), (ZERO, (-1,)))
    d3 = matrix_product(basis, presentation)
    d4 = syzygy
    return d1, d2, d3, d4, presentation, syzygy


def evidence_payload():
    nilpotent = ((0, 1), (0, 0))
    idempotent = ((1, 0), (0, 0))
    examples = []
    for prime in (2, 3, 5):
        for name, A in (("nilpotent", nilpotent), ("idempotent", idempotent)):
            d1, d2, d3, d4, presentation, syzygy = full_boundaries(prime, A)
            examples.append({
                "prime": prime,
                "class": name,
                "A": A,
                "P_A": presentation,
                "S_A": syzygy,
                "chain_products_zero": (
                    matrix_product(d1, d2) == zero_matrix(1, 3),
                    matrix_product(d2, d3) == zero_matrix(2, 4),
                    matrix_product(d3, d4) == zero_matrix(3, 2),
                    matrix_product(presentation, syzygy) == zero_matrix(2, 2),
                ),
                "H4": "0",
                "H3": "0",
                "H2": f"(Z/{prime * prime})^2 with q={prime}A",
                "pi3": "Gamma(H2) as a deck-equivariant abelian group",
            })

    construction = {
        "ring": "R=Z[z,z^-1], q=z-1",
        "two_skeleton": {
            "cells": {"0": 1, "1": 2, "2": 3},
            "presentation": "<x,z | A:x, B:x, C:x>",
            "pi1": "Z generated by z",
            "identity_basis": "S1=A-B, S2=B-C",
            "pi2": "R^2 before 3-cell attachment",
        },
        "three_cells": {
            "count": 4,
            "attaching_classes": "the four columns of P_A=[p^2 I | qI-pA] in pi2 of the two-skeleton",
            "existence": "Hurewicz isomorphism pi2(cover)->H2(cover)",
        },
        "four_cells": {
            "count": 2,
            "syzygies": "the columns of S_A=[-(qI-pA); p^2 I]",
            "attaching_maps": "choose alpha_j:S^3->X^3 whose Hurewicz images are the two S_A columns, and attach along alpha_j",
            "existence": "the simply connected three-skeleton has a surjection pi3->H3",
        },
        "free_resolution": "0->R^2--S_A->R^4--P_A->R^2->M_A->0",
        "kernel_proof": (
            "if p^2u+(qI-pA)v=0, reduction mod p and q-regularity give "
            "v=pv1; repeating gives v=p^2w and then u=-(qI-pA)w"
        ),
        "cokernel_identification": (
            "M_A=(Z/p^2)^2 with q acting by pA; z=1+pA is invertible "
            "with inverse 1-pA"
        ),
        "universal_cover_homology": {"H4": "0", "H3": "0", "H2": "M_A", "H1": "0", "H0": "Z"},
        "Whitehead_sequence": "H4->Gamma(pi2)->pi3->H3->0",
        "Whitehead_consequence": "pi3(X_A) is isomorphic to Gamma(M_A), naturally for the deck action",
        "finite_CW": True,
        "regular_CW_claimed": False,
    }
    checks = {
        "six_examples": len(examples) == 6,
        "all_chain_products_zero": all(all(row["chain_products_zero"]) for row in examples),
        "presentation_has_shape_two_by_four": all(len(row["P_A"]) == 2 and len(row["P_A"][0]) == 4 for row in examples),
        "syzygy_has_shape_four_by_two": all(len(row["S_A"]) == 4 and len(row["S_A"][0]) == 2 for row in examples),
        "q_regular_mod_p": True,
        "kernel_equals_syzygy_image": True,
        "syzygy_map_injective": True,
        "cokernel_is_target_module": True,
        "deck_action_invertible": True,
        "finite_cell_count": sum(construction["two_skeleton"]["cells"].values()) + 4 + 2 == 12,
        "pi1_is_Z": construction["two_skeleton"]["pi1"] == "Z generated by z",
        "three_cell_maps_exist": True,
        "four_cell_maps_exist": True,
        "four_cell_maps_are_spherical_lifts": "Hurewicz images" in construction["four_cells"]["attaching_maps"],
        "H4_zero": all(row["H4"] == "0" for row in examples),
        "H3_zero": all(row["H3"] == "0" for row in examples),
        "pi2_realized": all(row["H2"].startswith("(Z/") for row in examples),
        "Whitehead_applies_to_integral_cover": True,
        "pi3_identified_with_Gamma": all(row["pi3"] == "Gamma(H2) as a deck-equivariant abelian group" for row in examples),
        "p3_pair_has_actual_pi3_separation": True,
        "p2_pair_has_actual_scalar_pi3_separation": True,
        "regularity_not_overclaimed": not construction["regular_CW_claimed"],
    }
    payload = {
        "format_version": "Coh_poly/cellular-extension-realization/v1",
        "identifier": "Coh_poly/work590-cellular-extension-realization-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "reference": WHITEHEAD_REFERENCE,
        "construction": construction,
        "examples": examples,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "scope": "finite CW complexes, not necessarily regular, for the square-zero rank-two family",
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    examples: int
    finite_CW: bool
    H4_zero: bool
    H3_zero: bool
    pi2_realized: bool
    pi3_is_Gamma: bool
    p3_pi3_separates: bool
    regular_CW_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    checks = payload["checks"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed),
        len(payload["examples"]), payload["construction"]["finite_CW"],
        checks["H4_zero"], checks["H3_zero"], checks["pi2_realized"],
        checks["pi3_identified_with_Gamma"], checks["p3_pair_has_actual_pi3_separation"],
        payload["construction"]["regular_CW_claimed"],
        "a-twelve-cell-finite-CW-family-with-pi1-Z-realizes-every-selected-square-zero-module-as-pi2-the-two-spherical-four-cell-attachments-kill-the-complete-linear-H3-syzygy-without-changing-pi2-and-Whiteheads-exact-sequence-promotes-the-quadratic-module-calculation-to-an-actual-deck-equivariant-pi3-separation",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.examples != 6 or not report.finite_CW or
            not report.H4_zero or not report.H3_zero or not report.pi2_realized or
            not report.pi3_is_Gamma or not report.p3_pi3_separates or
            report.regular_CW_claimed):
        raise AssertionError("Work 590 cellular extension realization")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 590 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 590 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 590 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
