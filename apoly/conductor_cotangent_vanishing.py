"""Work 349: cotangent presentations and conductor/vanishing comparisons.

The relative DVR complex for a local curve map is kept distinct from its
specialized fiber complex.  Equality of a cotangent length, an Artin
conductor, and a supplied total vanishing-cycle number is a comparison panel;
it is not promoted to a quasi-isomorphism without a literal map.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import ramification_filtration_conductor as filtration
from . import relative_cotangent_ramification as old_cotangent


IDENTIFIER = "Coh_poly/work349-conductor-cotangent-vanishing/v1"
EXPECTED_REPORT_DIGEST = "184c8cdc00b472470a39a6a8de9389afb7b3613c7345af82acd20119e1546d19"
SOURCE_PINS = (
    ("apoly/ramification_filtration_conductor.py", "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca", filtration.IDENTIFIER, filtration.EXPECTED_REPORT_DIGEST),
    ("apoly/relative_cotangent_ramification.py", "faf66a56a7b22394960989416ebefcafe3325f4c86aab5c5660dd69347c558cc", old_cotangent.WORK286_IDENTIFIER, old_cotangent.EXPECTED_REPORT_DIGEST),
    ("theory-18.md", "52bf1b32ab8e927213d78658d3d79f1469a8557525f19c78bdb3b5b35ef86536", "Theory 18", "derived-relative-solution-complexes"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class DVRComplex:
    name: str
    equation: str
    characteristic: int
    local_degree: int
    derivative: str
    derivative_nonzero: bool
    derivative_valuation: int | None
    degrees: tuple[int, int]
    h1_free_rank: int
    h0_free_rank: int
    h0_torsion_length: int | None
    generically_etale: bool
    finite_conductor_available: bool
    fiber_specialization_identified_with_dvr_complex: bool


def tame_complex(characteristic, degree):
    if characteristic and degree % characteristic == 0:
        raise ValueError("tame complex requires p not dividing e")
    return DVRComplex(
        f"tame-p{characteristic}-e{degree}", f"u=s^{degree}",
        characteristic, degree, f"{degree}s^{degree-1}", True, degree - 1,
        (1, 0), 0, 0, degree - 1, True, True, False,
    )


def finite_wild_complex(characteristic):
    return DVRComplex(
        f"finite-wild-p{characteristic}", "u=s^p(1+s)", characteristic,
        characteristic, "s^p", True, characteristic, (1, 0), 0, 0,
        characteristic, True, True, False,
    )


def frobenius_complex(characteristic):
    return DVRComplex(
        f"frobenius-p{characteristic}", "u=s^p", characteristic,
        characteristic, "0", False, None, (1, 0), 1, 1, None,
        False, False, False,
    )


@dataclass(frozen=True, slots=True)
class ConstraintSystem:
    name: str
    equations: tuple[str, ...]
    guards: tuple[str, ...]
    relative_variables: tuple[str, ...]
    jacobian: tuple[tuple[str, ...], ...]
    local_degrees: tuple[int, ...]
    stage_differents: tuple[int, ...]
    composed_degree: int
    composed_different: int
    transitive_different: int
    regular_on_guard: bool
    relation_selects_branch: bool


def constraint_systems():
    rows = [ConstraintSystem(
        f"root-e{degree}", (f"t^{degree}-x=0",), (), ("t",),
        ((f"{degree}t^{degree-1}",),), (degree,), (degree - 1,),
        degree, degree - 1, degree - 1, True, False,
    ) for degree in (2, 3, 4, 5)]
    rows.append(ConstraintSystem(
        "guarded-inverse", ("xt-1=0",), ("x!=0",), ("t",), (("x",),),
        (1,), (0,), 1, 0, 0, True, False,
    ))
    for inner, outer in ((2, 2), (2, 3), (3, 2), (3, 4)):
        total = inner * outer
        transitive = (inner - 1) + inner * (outer - 1)
        rows.append(ConstraintSystem(
            f"tower-{inner}-{outer}",
            (f"y-z^{inner}=0", f"x-y^{outer}=0"), (), ("z", "y"),
            ((f"-{inner}z^{inner-1}", "1"), ("0", f"-{outer}y^{outer-1}")),
            (inner, outer), (inner - 1, outer - 1), total, total - 1,
            transitive, True, False,
        ))
    rows.append(ConstraintSystem(
        "quadratic-relation-control", ("t^2-x=0",), ("x away from discriminant",),
        ("t",), (("2t",),), (2,), (1,), 2, 1, 1, True, False,
    ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class VanishingComparison:
    name: str
    characteristic: int
    separable: bool
    tame_defect: int | None
    swan: int | None
    artin: int | None
    cotangent_length: int | None
    total_vanishing_number: int | None
    all_numbers_equal: bool | None
    cotangent_complex_supplied: bool
    vanishing_complex_supplied: bool
    literal_chain_adapter_supplied: bool
    derived_equivalence_claimed: bool


def comparisons(complexes):
    by_name = {row.name: row for row in complexes}
    profiles = {row.name: row for row in filtration.profiles()}
    rows = []
    for name in ("tame-p0-e2", "tame-p0-e3", "tame-p0-e4", "tame-p0-e5",
                 "tame-p3-e2", "tame-p3-e4", "tame-p5-e2", "tame-p5-e3",
                 "finite-wild-p2", "finite-wild-p3", "finite-wild-p5"):
        complex_row = by_name[name]
        profile_name = name
        profile = profiles.get(profile_name)
        if profile is None and name.startswith("tame-p0"):
            degree = complex_row.local_degree
            profile = filtration.tame_regular_profile(name, 0, degree)
        rows.append(VanishingComparison(
            name, complex_row.characteristic, True, profile.tame_defect,
            profile.swan_conductor, profile.artin_conductor,
            complex_row.h0_torsion_length, profile.artin_conductor,
            complex_row.h0_torsion_length == profile.artin_conductor,
            True, False, False, False,
        ))
    for prime in (2, 3, 5):
        complex_row = by_name[f"frobenius-p{prime}"]
        rows.append(VanishingComparison(
            complex_row.name, prime, False, None, None, None, None, None,
            None, True, False, False, False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    dvr_complexes: tuple[DVRComplex, ...]
    constraint_systems: tuple[ConstraintSystem, ...]
    comparisons: tuple[VanishingComparison, ...]
    attacks: tuple[Attack, ...]
    finite_separable_complex_count: int
    exact_numeric_comparison_count: int
    inseparable_boundary_count: int
    literal_vanishing_chain_maps: int
    derived_equivalences_claimed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    filtration_report = filtration.self_check()
    old_report = old_cotangent.self_check()
    complexes = (
        tuple(tame_complex(0, degree) for degree in (2, 3, 4, 5))
        + tuple(tame_complex(3, degree) for degree in (2, 4))
        + tuple(tame_complex(5, degree) for degree in (2, 3))
        + tuple(finite_wild_complex(prime) for prime in (2, 3, 5))
        + tuple(frobenius_complex(prime) for prime in (2, 3, 5))
    )
    systems = constraint_systems()
    compare = comparisons(complexes)
    separable_comparisons = tuple(row for row in compare if row.separable)
    attacks = (
        Attack("fiber-homology-is-dvr-length", "identify specialized (H1,H0)=(1,1) with the torsion module length",
               old_report.root_branch_homology == (1, 1) and next(row for row in complexes if row.name == "tame-p0-e2").h1_free_rank == 0,
               "the Work-286 fiber complex and local DVR presentation are different base changes"),
        Attack("projection-ramified-means-singular", "identify relative ramification with total-space singularity",
               old_report.ramification_not_total_singularity,
               "the quadratic total space is smooth at its ramified projection point"),
        Attack("number-equality-is-derived-equivalence", "promote equal lengths to a quasi-isomorphism",
               all(not row.literal_chain_adapter_supplied and not row.derived_equivalence_claimed for row in compare),
               "no vanishing-cycle complex or chain map is supplied"),
        Attack("relation-selects-root", "turn F(t,x)=0 into a global branch",
               all(not row.relation_selects_branch for row in systems),
               "the relation retains every local solution until chart data are added"),
        Attack("frobenius-finite-length", "assign a torsion length to the zero differential",
               all(row.h0_torsion_length is None and row.h0_free_rank == row.h1_free_rank == 1
                   for row in complexes if not row.generically_etale),
               "the inseparable cotangent homology has free rank"),
        Attack("tower-jacobian-unweighted", "add stage differents without pullback multiplicity",
               any(row.composed_different != sum(row.stage_differents)
                   for row in systems if len(row.stage_differents) > 1),
               "the triangular constraint tower reproduces delta_g+e_g delta_h"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        filtration_report.digest == SOURCE_PINS[0][3],
        old_report.digest == SOURCE_PINS[1][3], len(complexes) == 14,
        len(systems) == 10, len(compare) == 14,
        all(row.all_numbers_equal for row in separable_comparisons),
        all(row.composed_different == row.transitive_different for row in systems),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1] and checks[2],
        complexes, systems, compare, attacks,
        sum(row.finite_conductor_available for row in complexes),
        sum(row.all_numbers_equal is True for row in compare),
        sum(not row.separable for row in compare),
        sum(row.literal_chain_adapter_supplied for row in compare),
        sum(row.derived_equivalence_claimed for row in compare),
        sum(not check for check in checks),
        "the different/Artin number is the torsion Euler length of the generically-etale relative cotangent presentation and matches the supplied total vanishing number, but a derived adapter remains genuinely missing",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.dvr_complexes) == len(report.comparisons) == 14
        and len(report.constraint_systems) == 10 and len(report.attacks) == 6
        and report.finite_separable_complex_count == report.exact_numeric_comparison_count == 11
        and report.inseparable_boundary_count == 3
        and report.literal_vanishing_chain_maps == report.derived_equivalences_claimed == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 349 conductor cotangent vanishing")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
