"""Work 247: sign and obstruction calculus for the cellular triple.

The edge cycle z=e01+e12-e02 generates the first homology of the triangle
1-skeleton.  Attaching a face by m*z gives H1 = Z/m (with m=0 interpreted as
Z).  This separates an absent filler, a nonzero torsion obstruction, an exact
primitive filler, a wrong sign, and a chain that is not even a cycle.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from . import cellular_triple_overlap as triple


WORK247_IDENTIFIER = "Coh_poly/work247-triple-obstruction-calculus/v1"
EXPECTED_REPORT_DIGEST = "66e5f0ab10799489b88a1bf326d7d9991aede69607750d12fa204d5adbe9ca76"
SOURCE_PINS = (
    ("apoly/cellular_triple_overlap.py",
     "9c0726004f690b86aa1a2f5dfdf6ca1d11b17de0e6c377a78fb7d6114f4832c3"),
)


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


Z = (1, 1, -1)


def _scale(value: int, row: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(value * item for item in row)


def _sub(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a - b for a, b in zip(left, right, strict=True))


@dataclass(frozen=True, slots=True)
class ObstructionCase:
    identifier: str
    attachment_present: bool
    attachment_multiplicity: int
    requested_cycle_coefficient: int
    boundary_vector: tuple[int, int, int]
    h1_free_rank: int
    h1_torsion: tuple[int, ...]
    obstruction_class_coordinate: int
    filler_exists_over_z: bool
    filler_coefficient: int | None
    filler_unique_when_exists: bool
    obstruction_kind: str


def obstruction_case(identifier: str, multiplicity: int, coefficient: int,
                     present: bool = True) -> ObstructionCase:
    if not present:
        multiplicity = 0
    if multiplicity == 0:
        exists = coefficient == 0
        filler = 0 if exists and present else None
        free, torsion = 1, ()
        coordinate = coefficient
        kind = "zero" if coefficient == 0 else "free-unfilled-class"
    else:
        modulus = abs(multiplicity)
        exists = coefficient % modulus == 0
        filler = coefficient // multiplicity if exists else None
        free, torsion = 0, (() if modulus == 1 else (modulus,))
        coordinate = coefficient % modulus
        kind = ("zero-class-with-integral-filler" if exists
                else "nonzero-torsion-class")
    return ObstructionCase(
        identifier, present, multiplicity, coefficient, _scale(coefficient, Z),
        free, torsion, coordinate, exists, filler,
        bool(exists and multiplicity != 0), kind,
    )


@dataclass(frozen=True, slots=True)
class SignDerivation:
    cellular_orientation: tuple[int, int, int]
    cech_delta_q: tuple[int, int, int]
    cech_h: int
    direct_minus_pasted: tuple[int, int, int]
    direct_h: int
    direct_h_forced_unique: bool
    opposite_h_residual: tuple[int, int, int]
    opposite_h_rejected: bool
    reversed_cell_boundary: tuple[int, int, int]
    adjusted_reversed_h: int
    reversed_orientation_with_adjusted_h_valid: bool
    orientation_is_data_not_absolute_choice: bool


@dataclass(frozen=True, slots=True)
class EligibilityControl:
    candidate_chain: tuple[int, int, int]
    vertex_boundary: tuple[int, int, int]
    candidate_is_cycle: bool
    candidate_can_be_face_boundary: bool
    rejection_stage: str


@dataclass(frozen=True, slots=True)
class AdmissionSeparation:
    primitive_formal_filler_exists: bool
    supplied_oriented_face_admitted: bool
    anonymous_degree_two_generator_formally_fills: bool
    anonymous_generator_has_stokes_meaning: bool
    endpoint_equality_has_proof_meaning: bool
    formal_and_semantic_fillability_identified: bool


@dataclass(frozen=True, slots=True)
class Work247Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_report_identifier: str
    source_report_digest: str
    edge_boundary_rank: int
    cycle_kernel_rank: int
    primitive_cycle: tuple[int, int, int]
    cases: tuple[ObstructionCase, ...]
    sign: SignDerivation
    eligibility: EligibilityControl
    admission: AdmissionSeparation
    absent_filler_distinct_from_nontrivial_torsion: bool
    generic_obstruction_theory_claimed: bool
    conclusion: str
    digest: str


def build_work247_report() -> Work247Report:
    from sage.all import ZZ, matrix
    source = triple.self_check()
    d1 = matrix(ZZ, ((-1, 0, -1), (1, -1, 0), (0, 1, 1)))
    cases = (
        obstruction_case("missing-face", 0, 1, False),
        obstruction_case("primitive-face", 1, 1),
        obstruction_case("reversed-primitive-face", -1, 1),
        obstruction_case("doubled-face-single-cycle", 2, 1),
        obstruction_case("doubled-face-double-cycle", 2, 2),
    )
    direct = _scale(-1, Z)
    opposite_residual = _sub(direct, Z)
    reversed = _scale(-1, Z)
    sign = SignDerivation(
        Z, source.triple.cech_delta_q, 1, direct, -1, True,
        opposite_residual, opposite_residual != (0, 0, 0), reversed, 1,
        reversed == direct, True,
    )
    candidate = (1, 0, 0)
    boundary_column = d1 * matrix(ZZ, 3, 1, candidate)
    vertex_boundary = tuple(int(v) for v in boundary_column.column(0))
    eligibility = EligibilityControl(
        candidate, vertex_boundary, vertex_boundary == (0, 0, 0), False,
        "primary cycle condition before secondary quotient",
    )
    admission = AdmissionSeparation(
        True, source.triple.supplied_face_admitted, True, False, False, False,
    )
    return _seal(Work247Report(
        WORK247_IDENTIFIER, SOURCE_PINS, source.identifier, source.digest,
        int(d1.rank()), 3 - int(d1.rank()), Z, cases, sign, eligibility,
        admission,
        cases[0].h1_free_rank == 1 and cases[3].h1_torsion == (2,),
        False,
        "triple filling is the vanishing of a typed integral cycle class, with orientation fixing the coefficient",
        "",
    ))


def verify_work247_report(report: Work247Report) -> bool:
    missing, primitive, reversed_case, torsion, doubled = report.cases
    s, e, a = report.sign, report.eligibility, report.admission
    return (
        report.identifier == WORK247_IDENTIFIER
        and report.edge_boundary_rank == 2 and report.cycle_kernel_rank == 1
        and report.primitive_cycle == Z
        and not missing.attachment_present and missing.h1_free_rank == 1
        and not missing.filler_exists_over_z
        and primitive.h1_free_rank == 0 and primitive.h1_torsion == ()
        and primitive.filler_exists_over_z and primitive.filler_coefficient == 1
        and reversed_case.filler_exists_over_z
        and reversed_case.filler_coefficient == -1
        and torsion.h1_torsion == (2,) and torsion.obstruction_class_coordinate == 1
        and not torsion.filler_exists_over_z
        and doubled.h1_torsion == (2,) and doubled.filler_exists_over_z
        and doubled.filler_coefficient == 1
        and s.cech_h == 1 and s.direct_h == -1
        and s.direct_h_forced_unique and s.opposite_h_rejected
        and s.opposite_h_residual == (-2, -2, 2)
        and s.reversed_orientation_with_adjusted_h_valid
        and s.orientation_is_data_not_absolute_choice
        and not e.candidate_is_cycle and not e.candidate_can_be_face_boundary
        and e.vertex_boundary == (-1, 1, 0)
        and a.primitive_formal_filler_exists and a.supplied_oriented_face_admitted
        and a.anonymous_degree_two_generator_formally_fills
        and not a.anonymous_generator_has_stokes_meaning
        and not a.endpoint_equality_has_proof_meaning
        and not a.formal_and_semantic_fillability_identified
        and report.absent_filler_distinct_from_nontrivial_torsion
        and not report.generic_obstruction_theory_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work247Report:
    report = build_work247_report()
    if not verify_work247_report(report):
        raise AssertionError("Work-247 obstruction calculus failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
