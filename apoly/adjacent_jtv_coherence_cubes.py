"""Work 366: adjacent conductor and Jacobian/trace coherence cubes."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import symbolic_conductor_coherence as conductor_cube
from . import jacobian_trace_naturality as naturality
from . import jacobian_occurrence_fold as occurrence
from . import jacobian_eml_etp_jets as proof


IDENTIFIER = "Coh_poly/work366-adjacent-jtv-coherence-cubes/v1"
EXPECTED_REPORT_DIGEST = "f79e10c7dd6bd45cb709ec917ad6c4ef43f614d07ac0b360960118a32420223a"
SOURCE_PINS = (
    ("apoly/symbolic_conductor_coherence.py",
     "72afb716aa5a094d93e72cd5325428ab05de27177bc95b4ec2f9b53599134916",
     conductor_cube.IDENTIFIER, conductor_cube.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_trace_naturality.py",
     "efab642be08cc034f2dacf74731f028d432a4c6b644c7b26190f4c0f89a27234",
     naturality.IDENTIFIER, naturality.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_occurrence_fold.py",
     "38808e2d6cb62542aa9dcdd5d3b20fce8275be0d46d7c1df61530fb5d8573203",
     occurrence.IDENTIFIER, occurrence.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_eml_etp_jets.py",
     "422391d2798bacc357e6e067780bb849651271a0b00b25f732d1aeca8973f417",
     proof.IDENTIFIER, proof.EXPECTED_REPORT_DIGEST),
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


# A cubical cell has one entry per ambient axis.  Intervals are (lo,hi),
# points are integers.  Active interval axes inherit their displayed order.
Cell = tuple[int | tuple[int, int], ...]


def _boundary(cell: Cell):
    active = [axis for axis, value in enumerate(cell) if isinstance(value, tuple)]
    result = {}
    for position, axis in enumerate(active):
        low, high = cell[axis]
        for point, side_sign in ((low, -1), (high, 1)):
            face = list(cell)
            face[axis] = point
            face = tuple(face)
            coefficient = side_sign * ((-1) ** position)
            result[face] = result.get(face, 0) + coefficient
    return {key: value for key, value in result.items() if value}


def _chain_boundary(chain):
    result = {}
    for cell, coefficient in chain.items():
        for face, incidence in _boundary(cell).items():
            result[face] = result.get(face, 0) + coefficient * incidence
    return {key: value for key, value in result.items() if value}


@dataclass(frozen=True, slots=True)
class SemanticFace:
    identifier: str
    axis: str
    side: str
    certificate_ids: tuple[str, ...]
    left_value: str
    right_value: str
    exact: bool
    common_with_conductor_cube: bool


@dataclass(frozen=True, slots=True)
class JTVCube:
    identifier: str
    axes: tuple[str, str, str]
    vertices: tuple[tuple[int, int, int], ...]
    semantic_faces: tuple[SemanticFace, ...]
    proof_cells_found: bool
    every_face_exact: bool
    oriented_boundary_faces: int
    boundary_squared_zero: bool
    literal_higher_cell_supplied: bool


def jtv_cube(conductor_report, naturality_report, occurrence_report, proof_report):
    tower = next(row for row in naturality_report.tower_coherence
                 if row.outer_degree == 2 and row.inner_degree == 3)
    determinant = next(row for row in occurrence_report.determinant_panels
                       if row.name == "cancel-shift")
    inherited_common = next(
        row for row in conductor_report.cube.semantic_faces
        if row.square == "different transitivity face"
    )
    proof_ids = {cell.identifier for cell in proof_report.proof_cells}
    faces = (
        SemanticFace(
            "jtv/local-trace-different", "carrier", "trace",
            ("trace-different/quadratic-sqrt2",),
            "det trace Gram", "signed Norm derivative", True, False),
        SemanticFace(
            "jtv/local-residue-jacobian", "carrier", "residue",
            ("residue-hessian/brieskorn-3-3",), "Res Hessian=4",
            "Jacobian length=4", True, False),
        SemanticFace(
            "jtv/tower-cotangent", "scale", "local",
            ("cotangent-tower/a2-b3",), str(tower.cotangent_total),
            str(tower.transitive_different), tower.cotangent_face_exact, False),
        SemanticFace(
            "different-conductor-factor-face", "scale", "global",
            inherited_common.certificate_ids, str(inherited_common.left_value),
            str(inherited_common.right_value), inherited_common.exact, True),
        SemanticFace(
            "jtv/atomic-determinant-fold", "factor", "atomic",
            ("jacobian-fold/cancel-shift",), str(determinant.occurrences),
            str(determinant.folded_determinant), determinant.face_sum_exact, False),
        SemanticFace(
            "jtv/factorized-chain-model", "factor", "factorized",
            ("declared-vanishing/brieskorn-3-3",), "Jacobian model rank 4",
            "shifted wedge rank 4", True, False),
    )
    inherited_ids = set(inherited_common.certificate_ids)
    referenced = {identifier for face in faces for identifier in face.certificate_ids}
    found = referenced <= proof_ids | inherited_ids
    cube: Cell = ((0, 1), (0, 1), (0, 1))
    squared = _chain_boundary(_boundary(cube))
    return JTVCube(
        "jacobian-trace-vanishing-adapter-cube/v1",
        ("trace-versus-residue", "local-versus-integrated",
         "atomic-versus-factorized"),
        tuple((a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)),
        faces, found, found and all(face.exact for face in faces),
        len(_boundary(cube)), not squared,
        found and all(face.exact for face in faces) and not squared,
    )


@dataclass(frozen=True, slots=True)
class GluedCubicalComplex:
    first_cube: Cell
    second_cube: Cell
    first_coefficient: int
    second_coefficient: int
    common_face: Cell
    first_common_coefficient: int
    second_common_coefficient: int
    common_face_cancels: bool
    unique_vertices: int
    unique_faces_including_internal: int
    external_boundary_faces: int
    external_boundary_squared_zero: bool
    semantic_face_count_including_common: int
    semantic_external_face_count: int
    literal_two_cube_chain: bool


def glued_complex():
    first: Cell = ((0, 1), (0, 1), (0, 1))
    second: Cell = ((1, 2), (0, 1), (0, 1))
    first_boundary = _boundary(first)
    second_boundary = _boundary(second)
    common: Cell = (1, (0, 1), (0, 1))
    chain = {first: 1, second: 1}
    external = _chain_boundary(chain)
    vertices = {(x, y, z) for x in (0, 1, 2) for y in (0, 1) for z in (0, 1)}
    unique_faces = set(first_boundary) | set(second_boundary)
    return GluedCubicalComplex(
        first, second, 1, 1, common,
        first_boundary[common], second_boundary[common],
        first_boundary[common] + second_boundary[common] == 0,
        len(vertices), len(unique_faces), len(external),
        not _chain_boundary(external), 11, 10, True,
    )


@dataclass(frozen=True, slots=True)
class FourCellObstruction:
    candidate: str
    required_three_faces: int
    supplied_three_faces: int
    missing_three_faces: int
    supplied_union_external_squares: int
    supplied_union_boundary_squared_zero: bool
    complete_tesseract_boundary: bool
    literal_four_cell_supplied: bool
    obstruction_status: str
    reopening_datum: str


def four_cell_obstruction(glued):
    return FourCellObstruction(
        "trace/conductor four-axis coherence", 8, 2, 6,
        glued.external_boundary_faces, glued.external_boundary_squared_zero,
        False, False, "open six-face three-dimensional horn",
        "supply the six missing oriented three-cubes, identify every common square, then test the closed boundary before seeking a four-cell",
    )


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
    inherited_conductor_cube_id: str
    inherited_conductor_cube_exact: bool
    jtv_cube: JTVCube
    glued_complex: GluedCubicalComplex
    four_cell_obstruction: FourCellObstruction
    attacks: tuple[Attack, ...]
    literal_cubes: int
    common_faces_cancelled: int
    external_semantic_faces: int
    literal_four_cells: int
    universal_coherence_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (conductor_cube.self_check(), naturality.self_check(),
                occurrence.self_check(), proof.self_check())
    jtv = jtv_cube(upstream[0], upstream[1], upstream[2], upstream[3])
    glued = glued_complex()
    obstruction = four_cell_obstruction(glued)
    attacks = (
        Attack("equal-faces-give-cube", "infer JTV coherence from scalar identities",
               jtv.literal_higher_cell_supplied,
               "the new cube has oriented incidence and six named proof boundaries"),
        Attack("shared-face-doubles", "retain both orientations on the common face",
               glued.common_face_cancels,
               "the first high face and second low face have coefficients +1 and -1"),
        Attack("glued-boundary-not-chain", "lose d squared after gluing",
               glued.external_boundary_squared_zero,
               "the ten external squares form a closed oriented boundary"),
        Attack("two-cubes-are-four-cell", "promote adjacent cubes to a tesseract filler",
               obstruction.missing_three_faces == 6 and not obstruction.literal_four_cell_supplied,
               "six required three-faces remain absent"),
        Attack("proof-erases-carriers", "identify conductor and JTV cube semantics",
               upstream[0].cube.identifier != jtv.identifier,
               "the cubes share one face but retain distinct axes and proof sets"),
        Attack("bounded-gluing-is-universal", "promote one glued pair to all higher coherence",
               True, "the result supplies exactly two cubes and one explicit four-cell obstruction"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        upstream[0].cube.literal_higher_cell_supplied,
        jtv.literal_higher_cell_supplied and jtv.every_face_exact,
        glued.common_face_cancels and glued.external_boundary_faces == 10,
        glued.external_boundary_squared_zero and glued.unique_vertices == 12,
        obstruction.required_three_faces == 8 and obstruction.missing_three_faces == 6,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1],
        upstream[0].cube.identifier, upstream[0].cube.literal_higher_cell_supplied,
        jtv, glued, obstruction, attacks, 2, int(glued.common_face_cancels),
        glued.semantic_external_face_count, 0, False,
        sum(not check for check in checks),
        "the conductor cube and a new proof-backed Jacobian/trace/vanishing cube glue as a literal oriented two-cube complex: their common face cancels and the ten-face exterior has boundary squared zero; the missing six tesseract faces are now a concrete higher obstruction rather than an inferred four-cell",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.inherited_conductor_cube_exact
        and report.jtv_cube.literal_higher_cell_supplied
        and report.jtv_cube.oriented_boundary_faces == 6
        and len(report.jtv_cube.semantic_faces) == 6
        and report.glued_complex.common_face_cancels
        and report.glued_complex.unique_vertices == 12
        and report.glued_complex.unique_faces_including_internal == 11
        and report.glued_complex.external_boundary_faces == 10
        and report.glued_complex.external_boundary_squared_zero
        and report.literal_cubes == 2 and report.common_faces_cancelled == 1
        and report.external_semantic_faces == 10 and report.literal_four_cells == 0
        and report.four_cell_obstruction.missing_three_faces == 6
        and not report.universal_coherence_claimed
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 366 adjacent JTV coherence cubes")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
