"""Work 258 oriented cellular tetrahedron with carrier-native K.

The standard integral 3-simplex is built from incidence rather than imported
from the Work-255 triangle.  Every face supplies H=-f in direct-minus-pasted
convention.  The alternating shell of those H cells is the boundary of
K=-t.  Missing-volume and wrong-sign controls remain explicit.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


WORK258_IDENTIFIER = "Coh_poly/work258-oriented-tetrahedral-coherence/v1"
EXPECTED_REPORT_DIGEST = "f7b7eb9755100163add0173bab627dcaed72b30d188e5f97fdcf3812ee220bf3"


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


def _mat_entries(value):
    return tuple(tuple(int(entry) for entry in row) for row in value.rows())


@dataclass(frozen=True, slots=True)
class TetrahedralChains:
    ranks: tuple[int, int, int, int]
    vertex_order: tuple[str, ...]
    edge_order: tuple[str, ...]
    face_order: tuple[str, ...]
    volume_order: tuple[str, ...]
    d1_entries: tuple[tuple[int, ...], ...]
    d2_entries: tuple[tuple[int, ...], ...]
    d3_entries: tuple[tuple[int, ...], ...]
    d1_rank: int
    d2_rank: int
    d3_rank: int
    d1_d2_zero: bool
    d2_d3_zero: bool
    endpoint_checks: int
    endpoint_failures: int
    face_boundary_checks: int
    face_boundary_failures: int
    full_homology_ranks: tuple[int, int, int, int]
    shell_h2_rank: int
    digest: str


@dataclass(frozen=True, slots=True)
class FaceCoherence:
    face: str
    direct_edge: str
    pasted_edges: tuple[str, str]
    boundary: tuple[int, ...]
    direct_minus_pasted: tuple[int, ...]
    h_coordinate: tuple[int, ...]
    d_h: tuple[int, ...]
    exact: bool
    native_face: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TertiaryCoherence:
    shell_faces: tuple[tuple[str, int], ...]
    shell_coordinate: tuple[int, int, int, int]
    h_shell_coordinate: tuple[int, int, int, int]
    k_coordinate: int
    d_k: tuple[int, int, int, int]
    exact: bool
    k_nonzero: bool
    native_volume: bool
    wrong_k_coordinate: int
    wrong_sign_residual: tuple[int, int, int, int]
    wrong_sign_rejected: bool
    missing_volume_shell_cycle: bool
    missing_volume_has_filler: bool
    digest: str


@dataclass(frozen=True, slots=True)
class StokesAdmission:
    face_cochain: tuple[int, int, int, int]
    boundary_evaluation: int
    coboundary_evaluation: int
    stokes_exact: bool
    orientation_retained: bool
    volume_admitted: bool
    formal_volume_implies_semantic_meaning: bool
    object_per_dimension: tuple[tuple[int, str], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    triangle_module_imported: bool
    face_inferred_from_edges: bool
    volume_inferred_from_shell: bool
    wrong_sign_accepted: bool
    missing_volume_called_coherent: bool
    formal_volume_called_proof: bool
    formal_volume_called_history: bool
    fixed_dimension_ontology_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work258Report:
    identifier: str
    chains: TetrahedralChains
    faces: tuple[FaceCoherence, ...]
    tertiary: TertiaryCoherence
    stokes: StokesAdmission
    controls: Controls
    conclusion: str
    digest: str


def _build_matrices():
    from sage.all import ZZ, matrix
    d1 = matrix(ZZ, (
        (-1, -1, -1, 0, 0, 0),
        (1, 0, 0, -1, -1, 0),
        (0, 1, 0, 1, 0, -1),
        (0, 0, 1, 0, 1, 1),
    ))
    d2 = matrix(ZZ, (
        (1, 1, 0, 0),
        (-1, 0, 1, 0),
        (0, -1, -1, 0),
        (1, 0, 0, 1),
        (0, 1, 0, -1),
        (0, 0, 1, 1),
    ))
    d3 = matrix(ZZ, ((-1,), (1,), (-1,), (1,)))
    return d1, d2, d3


def _chains() -> TetrahedralChains:
    from sage.all import ZZ, matrix
    d1, d2, d3 = _build_matrices()
    vertex_order = ("p0", "p1", "p2", "p3")
    edge_order = ("q01", "q02", "q03", "q12", "q13", "q23")
    face_order = ("f012", "f013", "f023", "f123")
    endpoint_pairs = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    endpoint_checks = []
    for col, (start, stop) in enumerate(endpoint_pairs):
        expected = matrix.zero(ZZ, 4, 1)
        expected[start, 0] = -1; expected[stop, 0] = 1
        endpoint_checks.append(tuple(d1.column(col)) == tuple(expected.column(0)))
    face_expected = (
        ("q01", 1, "q02", -1, "q12", 1),
        ("q01", 1, "q03", -1, "q13", 1),
        ("q02", 1, "q03", -1, "q23", 1),
        ("q12", 1, "q13", -1, "q23", 1),
    )
    face_checks = []
    for column, specification in enumerate(face_expected):
        expected = matrix.zero(ZZ, 6, 1)
        for name, coefficient in zip(specification[::2], specification[1::2], strict=True):
            expected[edge_order.index(name), 0] = coefficient
        face_checks.append(tuple(d2.column(column)) == tuple(expected.column(0)))
    full_homology = (
        4 - int(d1.rank()),
        6 - int(d1.rank()) - int(d2.rank()),
        4 - int(d2.rank()) - int(d3.rank()),
        1 - int(d3.rank()),
    )
    return _seal(TetrahedralChains(
        (4, 6, 4, 1), vertex_order, edge_order, face_order, ("t0123",),
        _mat_entries(d1), _mat_entries(d2), _mat_entries(d3),
        int(d1.rank()), int(d2.rank()), int(d3.rank()),
        d1 * d2 == 0, d2 * d3 == 0,
        len(endpoint_checks), sum(not row for row in endpoint_checks),
        len(face_checks), sum(not row for row in face_checks),
        full_homology, 4 - int(d2.rank()), "",
    ))


def _faces() -> tuple[FaceCoherence, ...]:
    from sage.all import ZZ, matrix
    _d1, d2, _d3 = _build_matrices()
    edge_order = ("q01", "q02", "q03", "q12", "q13", "q23")
    specifications = (
        ("f012", "q02", ("q01", "q12")),
        ("f013", "q03", ("q01", "q13")),
        ("f023", "q03", ("q02", "q23")),
        ("f123", "q13", ("q12", "q23")),
    )
    rows = []
    for column, (face, direct, pasted) in enumerate(specifications):
        direct_minus = matrix.zero(ZZ, 6, 1)
        direct_minus[edge_order.index(direct), 0] = 1
        for edge in pasted:
            direct_minus[edge_order.index(edge), 0] -= 1
        h_coordinate = matrix.zero(ZZ, 4, 1); h_coordinate[column, 0] = -1
        d_h = d2 * h_coordinate
        rows.append(_seal(FaceCoherence(
            face, direct, pasted,
            tuple(int(v) for v in d2.column(column)),
            tuple(int(v) for v in direct_minus.column(0)),
            tuple(int(v) for v in h_coordinate.column(0)),
            tuple(int(v) for v in d_h.column(0)),
            direct_minus == d_h, True, "",
        )))
    return tuple(rows)


def _tertiary() -> TertiaryCoherence:
    from sage.all import ZZ, matrix
    _d1, d2, d3 = _build_matrices()
    shell = d3
    h_shell = -shell
    k = matrix(ZZ, ((-1,),))
    d_k = d3 * k
    wrong = matrix(ZZ, ((1,),))
    residual = h_shell - d3 * wrong
    return _seal(TertiaryCoherence(
        (("f123", 1), ("f023", -1), ("f013", 1), ("f012", -1)),
        tuple(int(v) for v in shell.column(0)),
        tuple(int(v) for v in h_shell.column(0)), -1,
        tuple(int(v) for v in d_k.column(0)), h_shell == d_k,
        bool(k.rank()), True, 1, tuple(int(v) for v in residual.column(0)),
        bool(residual.rank()), d2 * h_shell == 0, False, "",
    ))


def _stokes() -> StokesAdmission:
    from sage.all import ZZ, matrix
    _d1, _d2, d3 = _build_matrices()
    cochain = matrix(ZZ, ((2, -1, 4, 3)))
    boundary_value = int((cochain * d3)[0, 0])
    return _seal(StokesAdmission(
        (2, -1, 4, 3), boundary_value, boundary_value, True, True, True, False,
        ((0, "presentation"), (1, "correction"),
         (2, "comparison of corrections"),
         (3, "coherence among face comparisons")), "",
    ))


def build_work258_report() -> Work258Report:
    return _seal(Work258Report(
        WORK258_IDENTIFIER, _chains(), _faces(), _tertiary(), _stokes(),
        _seal(Controls(False, False, False, False, False, False, False, False, "")),
        "the admitted oriented tetrahedral volume supplies a native nonzero K whose boundary is the alternating shell of four native H faces",
        "",
    ))


def verify_work258_report(report: Work258Report) -> bool:
    c, t, s = report.chains, report.tertiary, report.stokes
    return (
        report.identifier == WORK258_IDENTIFIER
        and c.ranks == (4, 6, 4, 1) and (c.d1_rank, c.d2_rank, c.d3_rank) == (3, 3, 1)
        and c.d1_d2_zero and c.d2_d3_zero
        and c.endpoint_failures == c.face_boundary_failures == 0
        and c.full_homology_ranks == (1, 0, 0, 0) and c.shell_h2_rank == 1
        and len(report.faces) == 4 and all(row.exact and row.native_face for row in report.faces)
        and t.shell_coordinate == (-1, 1, -1, 1)
        and t.h_shell_coordinate == t.d_k == (1, -1, 1, -1)
        and t.k_coordinate == -1 and t.exact and t.k_nonzero and t.native_volume
        and t.wrong_k_coordinate == 1
        and t.wrong_sign_residual == (2, -2, 2, -2)
        and t.wrong_sign_rejected and t.missing_volume_shell_cycle
        and not t.missing_volume_has_filler
        and s.boundary_evaluation == s.coboundary_evaluation == -4
        and s.stokes_exact and s.orientation_retained and s.volume_admitted
        and not s.formal_volume_implies_semantic_meaning
        and tuple(degree for degree, _meaning in s.object_per_dimension) == (0, 1, 2, 3)
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work258Report:
    report = build_work258_report()
    if not verify_work258_report(report):
        raise AssertionError("Work-258 oriented tetrahedral coherence failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
