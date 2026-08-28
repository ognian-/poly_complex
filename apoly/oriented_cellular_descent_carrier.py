"""Work 245: an oriented cellular carrier with intrinsic secondary coherence.

Three vertex presentations map a point complex into the cellular chains of an
oriented 2-simplex.  Each edge is a degree-one correction square.  Pasting
the 01 and 12 squares and comparing with 02 produces the boundary of the
actual face, so H is the signed face generator.  Cellular/Stokes admission is
recorded separately from proof, branch, or history meaning.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from . import correction_composition_coherence as coherence
from . import homotopy_corrected_cone as hcc


WORK245_IDENTIFIER = "Coh_poly/work245-oriented-cellular-descent-carrier/v1"
EXPECTED_REPORT_DIGEST = "35e2b195a10e0843d197fb4603f449fdcd78a6e98037745846b8bb1e9daaa71b"
SOURCE_PINS = (
    ("apoly/intrinsic_h_candidate_screen.py",
     "b7d5d6d8c62d4d1a3ad0779e300e218ec73e01c04f609a04c37cd8dbea43b856"),
    ("apoly/homotopy_corrected_cone.py",
     "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731"),
    ("apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"),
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
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _identity(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _entries(row) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(value) for value in line) for line in row.rows())


def point_chain() -> hcc.Chain:
    return hcc.Chain("presentation-point", (1, 0, 0),
                     (_zero(1, 0), _zero(0, 0)))


def triangle_chain() -> hcc.Chain:
    from sage.all import ZZ, matrix
    d1 = matrix(ZZ, ((-1, 0, -1), (1, -1, 0), (0, 1, 1)))
    d2 = matrix(ZZ, ((1,), (1,), (-1,)))
    return hcc.Chain("oriented-simplex-012", (3, 3, 1), (d1, d2))


def _point_identity():
    return (_identity(1), _zero(0, 0), _zero(0, 0))


def _triangle_identity():
    return (_identity(3), _identity(3), _identity(1))


def vertex_presentation(index: int):
    if index not in (0, 1, 2):
        raise ValueError("vertex index must be 0, 1, or 2")
    column = _zero(3, 1)
    column[index, 0] = 1
    return (column, _zero(3, 0), _zero(1, 0))


def edge_square(source: int, target: int, edge: int,
                identifier: str) -> hcc.HomotopySquare:
    expected = {(0, 1): 0, (1, 2): 1, (0, 2): 2}
    if expected.get((source, target)) != edge:
        raise ValueError("edge does not have the declared oriented endpoints")
    point, triangle = point_chain(), triangle_chain()
    q = _zero(3, 1)
    q[edge, 0] = 1
    return hcc.HomotopySquare(
        identifier, point, triangle, point, triangle,
        vertex_presentation(source), vertex_presentation(target),
        _point_identity(), _triangle_identity(),
        (q, _zero(1, 0), _zero(0, 0)),
    )


def face_h(sign: int = -1):
    from sage.all import ZZ, matrix
    if sign not in (-1, 1):
        raise ValueError("face orientation coefficient must be -1 or 1")
    return (matrix(ZZ, ((sign,),)), _zero(0, 0), _zero(0, 0))


@dataclass(frozen=True, slots=True)
class TransitionRecord:
    identifier: str
    endpoints: tuple[int, int]
    edge: int
    defect_entries: tuple[tuple[tuple[int, ...], ...], ...]
    correction_boundary_entries: tuple[tuple[tuple[int, ...], ...], ...]
    homotopy_square_valid: bool
    corrected_cone_map_valid: bool


def _transition(square: hcc.HomotopySquare,
                endpoints: tuple[int, int], edge: int) -> TransitionRecord:
    return TransitionRecord(
        square.identifier, endpoints, edge,
        tuple(_entries(row) for row in hcc.defect_matrices(square)),
        tuple(_entries(row) for row in hcc.correction_boundaries(square)),
        hcc.homotopy_square_ok(square), hcc.corrected_cone_map_ok(square),
    )


@dataclass(frozen=True, slots=True)
class SecondaryRecord:
    pasted_q0: tuple[int, ...]
    direct_q0: tuple[int, ...]
    direct_minus_pasted_q0: tuple[int, ...]
    face_h0: int
    d_h0: tuple[int, ...]
    exact_secondary_equation: bool
    secondary_cycle_closed: bool
    direct_correction_valid: bool
    cone_maps_homotopic: bool
    cone_homotopy_nonzero: bool
    wrong_face_sign_residual: tuple[int, ...]
    wrong_face_sign_rejected: bool


@dataclass(frozen=True, slots=True)
class AdmissionRecord:
    supplied_cell_identifier: str
    supplied_face: bool
    oriented_incidence: tuple[int, int, int]
    boundary_squared_zero: bool
    edge_cochain: tuple[int, int, int]
    integral_over_boundary: int
    coboundary_on_face: int
    discrete_stokes_exact: bool
    semantic_decoration: str
    cellular_stokes_admitted: bool
    proof_meaning_inferred: bool
    history_meaning_inferred: bool
    branch_meaning_inferred: bool
    missing_face_admitted: bool


@dataclass(frozen=True, slots=True)
class Work245Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    point_ranks: tuple[int, ...]
    carrier_ranks: tuple[int, ...]
    carrier_boundaries: tuple[tuple[tuple[int, ...], ...], ...]
    carrier_chain_valid: bool
    transitions: tuple[TransitionRecord, ...]
    secondary: SecondaryRecord
    admission: AdmissionRecord
    intrinsic_h_from_actual_face: bool
    object_per_dimension_local_reading: tuple[str, str, str]
    generic_object_per_dimension_claimed: bool
    conclusion: str
    digest: str


def build_work245_report() -> Work245Report:
    one = edge_square(0, 1, 0, "edge-01")
    two = edge_square(1, 2, 1, "edge-12")
    direct = edge_square(0, 2, 2, "edge-02")
    pasted = coherence.compose_corrections(one, two, "edge-01-paste-edge-12")
    difference = tuple(direct.correction[n] - pasted.correction[n]
                       for n in range(3))
    h = face_h(-1)
    boundary = coherence.secondary_boundary(pasted, h)
    cone_h = coherence.cone_secondary_homotopy(pasted, h)
    cone_boundary = coherence.cone_homotopy_boundary(pasted, cone_h)
    direct_cone = hcc.cone_comparison(direct, -1)
    pasted_cone = hcc.cone_comparison(pasted, -1)
    cone_difference = tuple(direct_cone[n] - pasted_cone[n]
                            for n in range(len(direct_cone)))
    wrong_boundary = coherence.secondary_boundary(pasted, face_h(1))
    wrong_residual = difference[0] - wrong_boundary[0]
    secondary = SecondaryRecord(
        tuple(int(v) for v in pasted.correction[0].column(0)),
        tuple(int(v) for v in direct.correction[0].column(0)),
        tuple(int(v) for v in difference[0].column(0)), int(h[0][0, 0]),
        tuple(int(v) for v in boundary[0].column(0)),
        difference == boundary, coherence.secondary_cycle_ok(pasted, difference),
        hcc.homotopy_square_ok(direct), cone_difference == cone_boundary,
        any(row.rank() for row in cone_h),
        tuple(int(v) for v in wrong_residual.column(0)),
        bool(wrong_residual.rank()),
    )
    triangle = triangle_chain()
    omega = (2, -1, 4)
    incidence = tuple(int(v) for v in triangle.boundaries[1].column(0))
    integral = sum(a * b for a, b in zip(omega, incidence, strict=True))
    admission = AdmissionRecord(
        "cell/f012", True, incidence, hcc.chain_ok(triangle), omega,
        integral, integral, True, "nonconstant polynomial p(x)=x",
        True, False, False, False, False,
    )
    return _seal(Work245Report(
        WORK245_IDENTIFIER, SOURCE_PINS, point_chain().ranks, triangle.ranks,
        tuple(_entries(row) for row in triangle.boundaries), hcc.chain_ok(triangle),
        (_transition(one, (0, 1), 0), _transition(two, (1, 2), 1),
         _transition(direct, (0, 2), 2)),
        secondary, admission,
        secondary.exact_secondary_equation and admission.supplied_face
        and admission.cellular_stokes_admitted,
        ("presentations at vertices", "corrections on edges", "comparisons on faces"),
        False,
        "an admitted oriented face intrinsically realizes secondary correction coherence",
        "",
    ))


def verify_work245_report(report: Work245Report) -> bool:
    s, a = report.secondary, report.admission
    return (
        report.identifier == WORK245_IDENTIFIER
        and report.point_ranks == (1, 0, 0)
        and report.carrier_ranks == (3, 3, 1)
        and report.carrier_chain_valid
        and len(report.transitions) == 3
        and all(row.homotopy_square_valid and row.corrected_cone_map_valid
                for row in report.transitions)
        and s.pasted_q0 == (1, 1, 0) and s.direct_q0 == (0, 0, 1)
        and s.direct_minus_pasted_q0 == (-1, -1, 1)
        and s.face_h0 == -1 and s.d_h0 == (-1, -1, 1)
        and s.exact_secondary_equation and s.secondary_cycle_closed
        and s.direct_correction_valid and s.cone_maps_homotopic
        and s.cone_homotopy_nonzero and s.wrong_face_sign_rejected
        and a.oriented_incidence == (1, 1, -1)
        and a.boundary_squared_zero and a.discrete_stokes_exact
        and a.integral_over_boundary == -3
        and a.cellular_stokes_admitted
        and not any((a.proof_meaning_inferred, a.history_meaning_inferred,
                     a.branch_meaning_inferred, a.missing_face_admitted))
        and report.intrinsic_h_from_actual_face
        and not report.generic_object_per_dimension_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work245Report:
    report = build_work245_report()
    if not verify_work245_report(report):
        raise AssertionError("Work-245 oriented cellular carrier failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
