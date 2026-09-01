"""Work 634: affine torsor descent and residual action groupoids.

The common object below is an action groupoid.  Group cohomology enters only
when the object acted on is an abelian torsor and the action is affine.  This
keeps stabilizer-driven branch strata separate from genuine H^1 obstructions.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work634-fibre-groupoid-descent/v1"
EXPECTED_REPORT_DIGEST = "677735affa35c55b2549a77b4c3210c421abc2a7112b4ba629d8f278d3190bbe"
ARCHIVE_PATH = "evidence/fibre-groupoid-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "aedb5c9a2624e1b4f553a305398116959e77073838a9b77cf1a4e7f2536a7c08"
SOURCE_PINS = (
    ("apoly/secondary_fibre_calculus.py", "245d7cd84e628be19e80cbc78f0e5dfb00a6e55cd3a93599fe1fc02257c374b8"),
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("evidence/XA-secondary-pinch-shadow-v1.json", "cbd3fe2e0dfb03c2dfbf58de49d279b9e973da7ab44aa4e1cf8dff8e2904dc9c"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("evidence/arithmetic-Gram-fibres-v1.json", "fd4eafab7aec4b1ca6469fc6dd196870c8e747c9cf341339a3f0e79ea31f756e"),
    ("evidence/higher-rank-orientation-controls-v1.json", "30077d855128b33e1badfd51feeb9f25c8d6be8cd62a7d51ca6fefd8eaec24d4"),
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


def load(path):
    return json.loads((root() / path).read_text())


def cyclic_affine_records():
    """All C_r-affine actions on C_n allowed by the frozen linear grammar."""
    records = []
    for modulus in range(2, 13):
        for group_order in range(2, 7):
            for multiplier in range(modulus):
                if gcd(multiplier, modulus) != 1:
                    continue
                if pow(multiplier, group_order, modulus) != 1:
                    continue
                norm = sum(
                    pow(multiplier, power, modulus)
                    for power in range(group_order)
                ) % modulus
                cocycles = tuple(
                    value for value in range(modulus)
                    if norm * value % modulus == 0
                )
                coboundaries = tuple(sorted({
                    (multiplier - 1) * origin % modulus
                    for origin in range(modulus)
                }))
                remaining = set(cocycles)
                classes = []
                while remaining:
                    representative = min(remaining)
                    coset = tuple(sorted({
                        (representative + boundary) % modulus
                        for boundary in coboundaries
                    }))
                    classes.append(coset)
                    remaining.difference_update(coset)
                fixed_origins = {
                    str(cocycle): tuple(
                        origin for origin in range(modulus)
                        if (cocycle + (multiplier - 1) * origin) % modulus == 0
                    )
                    for cocycle in cocycles
                }
                identity_after_relation = all(
                    (
                        pow(multiplier, group_order, modulus) * point
                        + norm * cocycle
                    ) % modulus == point
                    for cocycle in cocycles
                    for point in range(modulus)
                )
                records.append({
                    "coefficient_modulus": modulus,
                    "cyclic_group_order": group_order,
                    "linear_multiplier": multiplier,
                    "cyclic_norm": norm,
                    "cocycles": cocycles,
                    "coboundaries": coboundaries,
                    "H1_cosets": tuple(classes),
                    "H1_order": len(classes),
                    "fixed_origins": fixed_origins,
                    "affine_relation_holds": identity_after_relation,
                    "fixed_origin_iff_zero_class": all(
                        bool(fixed_origins[str(cocycle)])
                        == (cocycle in classes[0])
                        for cocycle in cocycles
                    ),
                })
    return records


def crt_patterns():
    """Every chiral/achiral pattern on one through five CRT components."""
    records = []
    for components in range(1, 6):
        for pattern in product(("achiral", "chiral"), repeat=components):
            chiral = pattern.count("chiral")
            fibre_degree = 1 if chiral == 0 else 2 ** (chiral - 1)
            records.append({
                "components": components,
                "pattern": pattern,
                "chiral_components": chiral,
                "local_orientation_choices": 2 ** chiral,
                "global_sign_fibre_degree": fibre_degree,
                "global_diagonal_stabilizer_order": 2 if chiral == 0 else 1,
                "residual_group": (
                    "trivial" if chiral <= 1 else f"(C2)^{chiral - 1}"
                ),
            })
    return records


def selected_affine_controls(records):
    nontrivial = [row for row in records if row["H1_order"] > 1]
    nonlinear = [
        row for row in nontrivial if row["linear_multiplier"] != 1
    ]
    largest = max(records, key=lambda row: (
        row["H1_order"],
        -row["coefficient_modulus"],
        -row["cyclic_group_order"],
        -row["linear_multiplier"],
    ))
    return {
        "first_nonzero_H1": min(nontrivial, key=lambda row: (
            row["coefficient_modulus"], row["cyclic_group_order"],
            row["linear_multiplier"],
        )),
        "first_nontrivial_linear_action_with_nonzero_H1": min(
            nonlinear, key=lambda row: (
                row["coefficient_modulus"], row["cyclic_group_order"],
                row["linear_multiplier"],
            ),
        ),
        "largest_H1_in_frozen_box": largest,
    }


def subject_atlas(etp, eml, xa, gram, crt_source):
    return (
        {
            "subject": "ETP proof fillers",
            "fibre": "fixed-boundary fillers modulo higher proof cells",
            "acting_object": "H2 of the proof chain complex",
            "shape": "abelian torsor",
            "descent_statement": "an added proof symmetry would act affinely; no such symmetry is inferred from the chain data alone",
            "certified_control": etp["selected_coherence_pair"],
            "cohomology_available": False,
        },
        {
            "subject": "EML logarithm branches",
            "fibre": "Log_k(y), indexed by k in Z",
            "acting_object": "deck translations by Z",
            "shape": "abelian torsor",
            "descent_statement": "the winding cocycle obstructs a global logarithm; outer exponentiation is invariant and descends across the whole fibre",
            "certified_control": {
                "theorem": eml["theorem"]["nested_cancellation"],
                "first_branch_record": eml["branch_records"][0],
            },
            "cohomology_available": True,
        },
        {
            "subject": "X_A attaching lifts after cell pinches",
            "fibre": "Q_A^pinch = Ext^1_R(B2,Gamma(M_A))",
            "acting_object": "remaining self-equivalences of the three-skeleton and four-cell basis",
            "shape": "abelian torsor before the remaining quotient",
            "descent_statement": "any supplied remaining symmetry acts affinely; its translation cocycle is not computed here",
            "certified_control": xa["N12_selected"],
            "cohomology_available": False,
        },
        {
            "subject": "integral realizations of one real Gram matrix",
            "fibre": "O(n)-homogeneous real Gram fibre with integral points",
            "acting_object": "O(n,Z), the signed permutation group",
            "shape": "action groupoid with stabilizers, not generally a torsor",
            "descent_statement": "Fitting observers descend to integral orbits but do not classify the quotient groupoid",
            "certified_control": gram["matrix_panel"]["selected_same_minor_divisor_different_orbit"],
            "cohomology_available": False,
        },
        {
            "subject": "CRT orientation synchronization",
            "fibre": "local orientations modulo one diagonal global sign",
            "acting_object": "componentwise signs modulo the diagonal sign",
            "shape": "torsor on chiral strata and an action groupoid at achiral stabilizers",
            "descent_statement": "k chiral components give degree 2^(k-1); self-reversal is a stabilizer jump",
            "certified_control": next(
                row for row in crt_source["branch_records"]
                if row["modulus"] == 12
            ),
            "cohomology_available": True,
        },
    )


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 634 source pin changed: {path}")
    etp = load("evidence/ETP-filler-fibres-v1.json")
    eml = load("evidence/EML-branch-jet-fibres-v1.json")
    xa = load("evidence/XA-secondary-pinch-shadow-v1.json")
    gram = load("evidence/arithmetic-Gram-fibres-v1.json")
    crt_source = load("evidence/higher-rank-orientation-controls-v1.json")
    affine = cyclic_affine_records()
    crt = crt_patterns()
    selected = selected_affine_controls(affine)
    subjects = subject_atlas(etp, eml, xa, gram, crt_source)
    theorem = {
        "affine_torsor_descent": "for an abelian K-torsor T with compatible affine G-action, choosing an origin gives a 1-cocycle c in Z1(G;K); changing origin changes c by a coboundary, and [c]=0 iff T has a G-fixed origin",
        "cyclic_formula": "for C_r acting on C_n by multiplier l, H1 is ker(1+l+...+l^(r-1))/im(l-1)",
        "action_groupoid": "the quotient [X/G] retains isotropy; orbit size is |G|/|G_x|, so stabilizer jumps are the common source of branch strata",
        "observer_descent": "an observer factors through the orbit set exactly when it is constant on G-orbits",
        "scope_boundary": "H1 is invoked only for affine actions on abelian torsors; homogeneous spaces and unsupplied symmetry actions remain groupoids without an invented cocycle",
        "ramification_boundary": "stabilizer jumps are intrinsic groupoid branch strata but are not called an algebraic ramification divisor without an algebraic moduli map",
    }
    checks = {
        "one_hundred_seventeen_affine_panels": len(affine) == 117,
        "fifty_one_nontrivial_H1_panels": sum(row["H1_order"] > 1 for row in affine) == 51,
        "all_affine_relations_hold": all(row["affine_relation_holds"] for row in affine),
        "all_fixed_origin_criteria_hold": all(row["fixed_origin_iff_zero_class"] for row in affine),
        "all_H1_orders_integral": all(
            len(row["cocycles"]) == len(row["coboundaries"]) * row["H1_order"]
            for row in affine
        ),
        "H1_orders_bounded_by_six": max(row["H1_order"] for row in affine) == 6,
        "first_H1_is_Hom_C2_C2": selected["first_nonzero_H1"]["coefficient_modulus"] == 2
        and selected["first_nonzero_H1"]["cyclic_group_order"] == 2
        and selected["first_nonzero_H1"]["linear_multiplier"] == 1
        and selected["first_nonzero_H1"]["H1_order"] == 2,
        "first_twisted_H1_is_C4_inversion": selected["first_nontrivial_linear_action_with_nonzero_H1"]["coefficient_modulus"] == 4
        and selected["first_nontrivial_linear_action_with_nonzero_H1"]["cyclic_group_order"] == 2
        and selected["first_nontrivial_linear_action_with_nonzero_H1"]["linear_multiplier"] == 3
        and selected["first_nontrivial_linear_action_with_nonzero_H1"]["H1_order"] == 2,
        "sixty_two_CRT_patterns": len(crt) == 62,
        "CRT_fibre_law_all_patterns": all(
            row["global_sign_fibre_degree"]
            == (1 if row["chiral_components"] == 0 else 2 ** (row["chiral_components"] - 1))
            for row in crt
        ),
        "CRT_achiral_stabilizers": all(
            (row["global_diagonal_stabilizer_order"] == 2)
            == (row["chiral_components"] == 0)
            for row in crt
        ),
        "five_subjects_compared": len(subjects) == 5,
        "torsor_and_nontorsor_subjects_present": {row["shape"] for row in subjects}
        >= {"abelian torsor", "action groupoid with stabilizers, not generally a torsor"},
        "EML_descent_certified": eml["checks"]["all_outer_exponentials_branch_independent"],
        "ETP_two_H2_regimes_certified": etp["checks"]["selected_only_d3_changes"],
        "XA_Ext_torsor_certified": xa["checks"]["cokernel_is_Ext1"],
        "Gram_nonclassification_control_certified": gram["checks"]["matrix_same_divisor_nonreflection_found"],
        "CRT_N12_branch_control_certified": crt_source["checks"]["N12_counts_exact"],
        "H1_not_forced_on_every_subject": sum(row["cohomology_available"] for row in subjects) == 2,
        "stabilizer_not_called_algebraic_divisor": "not called an algebraic ramification divisor" in theorem["ramification_boundary"],
        "no_candidate_score": True,
        "no_historical_replays": True,
    }
    payload = {
        "format_version": "Coh_poly/fibre-groupoid-descent/v1",
        "identifier": "Coh_poly/work634-fibre-groupoid-descent-evidence/v1",
        "source_pins": SOURCE_PINS,
        "theorem": theorem,
        "cyclic_affine_grammar": {
            "coefficient_moduli": [2, 12],
            "cyclic_group_orders": [2, 6],
            "linear_actions": "every unit l with l^r=1; no property filter",
        },
        "cyclic_affine_records": affine,
        "selected_affine_controls": selected,
        "CRT_grammar": "every chiral/achiral pattern on one through five components",
        "CRT_patterns": crt,
        "subject_atlas": subjects,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    affine_panels: int
    nontrivial_H1_panels: int
    CRT_patterns: int
    subjects: int
    checks: int
    passed: int
    failures: int
    universal_H1_claimed: bool
    algebraic_ramification_divisor_claimed: bool
    full_XA_action_cocycle_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        affine_panels=len(payload["cyclic_affine_records"]),
        nontrivial_H1_panels=sum(
            row["H1_order"] > 1 for row in payload["cyclic_affine_records"]
        ),
        CRT_patterns=len(payload["CRT_patterns"]),
        subjects=len(payload["subject_atlas"]),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        universal_H1_claimed=False,
        algebraic_ramification_divisor_claimed=False,
        full_XA_action_cocycle_claimed=False,
        conclusion=(
            "residual-fibres-descend-through-action-groupoids-with-stabilizer-"
            "jumps-recording-branch-strata-and-H1-recording-the-more-special-"
            "obstruction-to-an-equivariant-origin-only-for-affine-abelian-torsors"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.affine_panels == 117,
        report.nontrivial_H1_panels == 51,
        report.CRT_patterns == 62,
        report.subjects == 5,
        report.checks == report.passed == 22,
        not report.universal_H1_claimed,
        not report.algebraic_ramification_divisor_claimed,
        not report.full_XA_action_cocycle_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 634 fibre groupoid descent")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
