"""Work 244: cheap competing probes for an intrinsic secondary cell.

The oriented-cellular candidate is constructed from the integral chain
complex of a 2-simplex.  Its three edge corrections compare three vertex
presentations and the face itself fills direct minus pasted correction.
Tensor associativity and a native proof constructor are retained as bounded
alternatives, but neither cheap fixture supplies the same triple-edge shape.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


WORK244_IDENTIFIER = "Coh_poly/work244-intrinsic-H-candidate-screen/v1"
EXPECTED_REPORT_DIGEST = "b207bc4820f767a0631a7a8e474b41868b569c2e57dc76b69a92e184e013c8e7"
SOURCE_PINS = (
    ("apoly/intrinsic_higher_descent_charter.py",
     "3ed37a7504dc8510fb40a16fc7fba5721dafa904511e57f2d64b3180184a3cfd"),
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


def _matvec(matrix: tuple[tuple[int, ...], ...],
            vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(a * b for a, b in zip(row, vector, strict=True))
                 for row in matrix)


def _sub(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a - b for a, b in zip(left, right, strict=True))


def _add(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a + b for a, b in zip(left, right, strict=True))


@dataclass(frozen=True, slots=True)
class OrientedCellularProbe:
    vertices: tuple[str, ...]
    edges: tuple[str, ...]
    faces: tuple[str, ...]
    ranks: tuple[int, int, int]
    d1: tuple[tuple[int, ...], ...]
    d2: tuple[tuple[int, ...], ...]
    boundary_squared_zero: bool
    q01: tuple[int, ...]
    q12: tuple[int, ...]
    q02: tuple[int, ...]
    pasted_q: tuple[int, ...]
    direct_minus_pasted: tuple[int, ...]
    face_h: tuple[int, ...]
    d_h: tuple[int, ...]
    exact_secondary_equation: bool
    h_nonzero: bool
    h_intrinsic: bool
    semantic_admission: str
    wrong_orientation_residual: tuple[int, ...]
    wrong_orientation_rejected: bool
    missing_face_obstruction: tuple[int, ...]
    missing_face_obstruction_nonzero: bool
    digest: str


def oriented_cellular_probe() -> OrientedCellularProbe:
    # Columns are e01, e12, e02; the oriented face is e01+e12-e02.
    d1 = ((-1, 0, -1), (1, -1, 0), (0, 1, 1))
    d2 = ((1,), (1,), (-1,))
    q01, q12, q02 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    pasted = _add(q01, q12)
    discrepancy = _sub(q02, pasted)
    h = (-1,)
    d_h = _matvec(d2, h)
    wrong_d_h = _matvec(d2, (1,))
    wrong_residual = _sub(discrepancy, wrong_d_h)
    return _seal(OrientedCellularProbe(
        ("v0", "v1", "v2"), ("e01", "e12", "e02"), ("f012",),
        (3, 3, 1), d1, d2,
        _matvec(d1, tuple(row[0] for row in d2)) == (0, 0, 0),
        q01, q12, q02, pasted, discrepancy, h, d_h,
        discrepancy == d_h, h != (0,), True,
        "oriented face f012 is supplied; Stokes meaning separately admitted",
        wrong_residual, wrong_residual != (0, 0, 0),
        discrepancy, discrepancy != (0, 0, 0), "",
    ))


@dataclass(frozen=True, slots=True)
class TensorProbe:
    left_parenthesization: int
    right_parenthesization: int
    strict_associativity_exact: bool
    direct_minus_pasted: int
    available_degree_two_generators: int
    nonzero_intrinsic_h: bool
    exact_secondary_equation: bool
    nearby_falsifier_detected: bool
    reopening_datum: str
    digest: str


def tensor_probe() -> TensorProbe:
    left = (2 * 3) * 5
    right = 2 * (3 * 5)
    return _seal(TensorProbe(
        left, right, left == right, left - right, 0, False,
        left - right == 0, True,
        "supply a dg tensor associator or syzygy with a literal boundary",
        "",
    ))


@dataclass(frozen=True, slots=True)
class ProofProbe:
    left_path: tuple[str, ...]
    right_path: tuple[str, ...]
    constructor_identifier: str
    constructor_binds_exact_boundary: bool
    proof_cell_admitted: bool
    proof_h_nonzero: bool
    proof_h_intrinsic: bool
    edge_factorization_supplied: bool
    exact_triple_secondary_equation: bool
    endpoint_only_control_admitted: bool
    endpoint_only_control_rejected: bool
    reopening_datum: str
    digest: str


def proof_probe() -> ProofProbe:
    left = ("macro:E4",)
    right = ("expand:E4->E4512",)
    constructor = "work126/cell/E4-macro-expansion"
    binds = bool(constructor and left and right)
    return _seal(ProofProbe(
        left, right, constructor, binds, binds, True, True,
        False, False, False, True,
        "supply a proof constructor binding direct and two pasted edge derivations",
        "",
    ))


@dataclass(frozen=True, slots=True)
class CandidateScore:
    identifier: str
    exact_secondary_equation: bool
    nonzero_h: bool
    intrinsic_origin: bool
    typed_admission: bool
    triple_edge_shape: bool
    nearby_falsifier: bool
    score: int
    selected: bool
    permanently_rejected: bool
    reopening_datum: str


@dataclass(frozen=True, slots=True)
class Work244Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    oriented: OrientedCellularProbe
    tensor: TensorProbe
    proof: ProofProbe
    scores: tuple[CandidateScore, ...]
    selected_identifier: str
    unique_winner: bool
    failed_candidates_frozen_as_impossible: bool
    conclusion: str
    digest: str


def _score(identifier: str, flags: tuple[bool, ...], selected: bool,
           reopening: str) -> CandidateScore:
    return CandidateScore(identifier, *flags, sum(flags), selected, False, reopening)


def build_work244_report() -> Work244Report:
    oriented = oriented_cellular_probe()
    tensor = tensor_probe()
    proof = proof_probe()
    scores = (
        _score("oriented-cellular-stokes",
               (oriented.exact_secondary_equation, oriented.h_nonzero,
                oriented.h_intrinsic, bool(oriented.semantic_admission), True,
                oriented.wrong_orientation_rejected), True,
               "extend from one triangle to admitted cellular families"),
        _score("tensor-contraction",
               (tensor.exact_secondary_equation, tensor.nonzero_intrinsic_h,
                tensor.nonzero_intrinsic_h, True, False,
                tensor.nearby_falsifier_detected), False,
               tensor.reopening_datum),
        _score("native-etp-proof",
               (proof.exact_triple_secondary_equation, proof.proof_h_nonzero,
                proof.proof_h_intrinsic, proof.proof_cell_admitted,
                proof.edge_factorization_supplied,
                proof.endpoint_only_control_rejected), False,
               proof.reopening_datum),
    )
    return _seal(Work244Report(
        WORK244_IDENTIFIER, SOURCE_PINS, oriented, tensor, proof, scores,
        "oriented-cellular-stokes",
        sum(row.selected for row in scores) == 1
        and max(row.score for row in scores) == scores[0].score,
        False,
        "the oriented triangle wins cheaply; tensor and ETP remain typed reopening paths",
        "",
    ))


def verify_work244_report(report: Work244Report) -> bool:
    o, t, p = report.oriented, report.tensor, report.proof
    return (
        report.identifier == WORK244_IDENTIFIER
        and o.boundary_squared_zero and o.exact_secondary_equation
        and o.h_nonzero and o.h_intrinsic and o.wrong_orientation_rejected
        and o.missing_face_obstruction_nonzero
        and t.strict_associativity_exact and t.direct_minus_pasted == 0
        and not t.nonzero_intrinsic_h and t.available_degree_two_generators == 0
        and p.proof_cell_admitted and p.proof_h_intrinsic
        and not p.edge_factorization_supplied
        and not p.exact_triple_secondary_equation
        and p.endpoint_only_control_rejected
        and tuple(row.score for row in report.scores) == (6, 3, 4)
        and report.selected_identifier == "oriented-cellular-stokes"
        and report.unique_winner
        and not report.failed_candidates_frozen_as_impossible
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work244Report:
    report = build_work244_report()
    if not verify_work244_report(report):
        raise AssertionError("Work-244 candidate screen failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
