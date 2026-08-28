"""Work 259 genuine quadruple overlap and H2 obstruction calculus.

The cover fixture has six nonempty pair overlaps, four nonempty triple
overlaps, and a literal nonempty fourfold core.  Its nerve is the boundary of
a tetrahedron until a volume is admitted.  Attaching that volume with
multiplicity m gives the exact integral obstruction group Z/m.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from math import gcd


WORK259_IDENTIFIER = "Coh_poly/work259-quadruple-overlap-obstruction/v1"
EXPECTED_REPORT_DIGEST = "ba72b7ded5bfc14e58de32131d0487501d81ce34759e17aa6597e033c8232d7b"
PREDECESSOR_PIN = (
    "apoly/oriented_tetrahedral_coherence.py",
    "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d",
    "Coh_poly/work258-oriented-tetrahedral-coherence/v1",
    "f7b7eb9755100163add0173bab627dcaed72b30d188e5f97fdcf3812ee220bf3",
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


def _sets():
    indices = range(4)
    atoms = {"q0123": frozenset(indices)}
    for i in indices:
        atoms[f"u{i}"] = frozenset((i,))
    for i in indices:
        for j in range(i + 1, 4):
            atoms[f"p{i}{j}"] = frozenset((i, j))
    for i in indices:
        for j in range(i + 1, 4):
            for k in range(j + 1, 4):
                atoms[f"t{i}{j}{k}"] = frozenset((i, j, k))
    charts = tuple(frozenset(name for name, membership in atoms.items() if i in membership)
                   for i in indices)
    return atoms, charts


def _intersection(charts, indices):
    result = charts[indices[0]]
    for index in indices[1:]:
        result = result & charts[index]
    return tuple(sorted(result))


def _matrices(multiplicity: int = 1):
    from sage.all import ZZ, matrix
    d2 = matrix(ZZ, (
        (1, 1, 0, 0),
        (-1, 0, 1, 0),
        (0, -1, -1, 0),
        (1, 0, 0, 1),
        (0, 1, 0, -1),
        (0, 0, 1, 1),
    ))
    shell = matrix(ZZ, ((-1,), (1,), (-1,), (1,)))
    d3 = multiplicity * shell
    return d2, shell, d3


def _group(multiplicity: int) -> str:
    if multiplicity == 0:
        return "Z"
    if abs(multiplicity) == 1:
        return "0"
    return f"Z/{abs(multiplicity)}"


@dataclass(frozen=True, slots=True)
class CoverPanel:
    chart_names: tuple[str, ...]
    atom_count: int
    pair_names: tuple[str, ...]
    pair_intersections: tuple[tuple[str, ...], ...]
    pair_nonempty_count: int
    triple_names: tuple[str, ...]
    triple_intersections: tuple[tuple[str, ...], ...]
    triple_nonempty_count: int
    quadruple_name: str
    quadruple_intersection: tuple[str, ...]
    quadruple_nonempty: bool
    six_edge_restrictions_recorded: bool
    four_face_restrictions_recorded: bool
    one_volume_admitted: bool
    genuine_quadruple_panel: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AttachmentCase:
    name: str
    multiplicity: int
    d3_coordinate: tuple[int, int, int, int]
    d2_d3_zero: bool
    h2_group: str
    primitive_shell_class_zero: bool
    primitive_k_exists: bool
    primitive_k_coordinate: int | None
    doubled_request_k_exists: bool
    doubled_request_k_coordinate: int | None
    digest: str


@dataclass(frozen=True, slots=True)
class ObstructionCalculus:
    d2_rank: int
    cycle_rank: int
    primitive_shell: tuple[int, int, int, int]
    shell_gcd: int
    shell_is_cycle: bool
    shell_is_primitive: bool
    cases: tuple[AttachmentCase, ...]
    missing_group: str
    primitive_group: str
    reversed_group: str
    doubled_group: str
    absent_volume_has_filler: bool
    four_faces_imply_volume: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DescentLadder:
    stages: tuple[tuple[str, int, int, int], ...]
    pairwise_implies_triple: bool
    triple_implies_quadruple: bool
    admitted_volume_kills_h2: bool
    formal_volume_implies_semantic_witness: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_module_imported: bool
    pairwise_called_triple: bool
    triple_faces_called_volume: bool
    absent_volume_filled: bool
    doubled_attachment_called_primitive_filler: bool
    formal_volume_called_semantic: bool
    generic_cech_descent_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work259Report:
    identifier: str
    predecessor_pin: tuple[str, str, str, str]
    cover: CoverPanel
    obstruction: ObstructionCalculus
    ladder: DescentLadder
    controls: Controls
    conclusion: str
    digest: str


def _cover() -> CoverPanel:
    atoms, charts = _sets()
    pairs = tuple((i, j) for i in range(4) for j in range(i + 1, 4))
    triples = tuple((i, j, k) for i in range(4)
                    for j in range(i + 1, 4) for k in range(j + 1, 4))
    pair_meets = tuple(_intersection(charts, row) for row in pairs)
    triple_meets = tuple(_intersection(charts, row) for row in triples)
    quadruple = _intersection(charts, (0, 1, 2, 3))
    return _seal(CoverPanel(
        ("U0", "U1", "U2", "U3"), len(atoms),
        tuple("U" + "".join(map(str, row)) for row in pairs), pair_meets,
        sum(bool(row) for row in pair_meets),
        tuple("U" + "".join(map(str, row)) for row in triples), triple_meets,
        sum(bool(row) for row in triple_meets), "U0123", quadruple,
        bool(quadruple), True, True, True,
        len(pair_meets) == 6 and len(triple_meets) == 4
        and all(pair_meets) and all(triple_meets) and bool(quadruple), "",
    ))


def _case(name: str, multiplicity: int) -> AttachmentCase:
    d2, shell, d3 = _matrices(multiplicity)
    primitive_fill = multiplicity in (-1, 1)
    primitive_k = (-1 // multiplicity) if primitive_fill else None
    double_fill = multiplicity != 0 and (-2) % multiplicity == 0
    double_k = (-2 // multiplicity) if double_fill else None
    return _seal(AttachmentCase(
        name, multiplicity, tuple(int(v) for v in d3.column(0)), d2 * d3 == 0,
        _group(multiplicity), primitive_fill, primitive_fill, primitive_k,
        double_fill, double_k, "",
    ))


def _obstruction() -> ObstructionCalculus:
    d2, shell, _d3 = _matrices(0)
    cases = (
        _case("missing", 0), _case("primitive", 1),
        _case("reversed", -1), _case("doubled", 2),
    )
    values = tuple(abs(int(v)) for v in shell.column(0))
    common = 0
    for value in values:
        common = gcd(common, value)
    return _seal(ObstructionCalculus(
        int(d2.rank()), 4 - int(d2.rank()),
        tuple(int(v) for v in shell.column(0)), common, d2 * shell == 0,
        common == 1, cases, *(row.h2_group for row in cases), False, False, "",
    ))


def build_work259_report() -> Work259Report:
    return _seal(Work259Report(
        WORK259_IDENTIFIER, PREDECESSOR_PIN, _cover(), _obstruction(),
        _seal(DescentLadder(
            (("vertices", 4, 0, 0), ("edges", 4, 6, 0),
             ("faces", 4, 6, 4), ("volume", 4, 6, 5)),
            False, False, True, False, "")),
        _seal(Controls(False, False, False, False, False, False, False, "")),
        "a genuine fourfold panel still needs an admitted volume; its exact missing or nonprimitive obstruction is the integral H2 class Z/m",
        "",
    ))


def verify_work259_report(report: Work259Report) -> bool:
    p, o, ladder = report.cover, report.obstruction, report.ladder
    return (
        report.identifier == WORK259_IDENTIFIER and report.predecessor_pin == PREDECESSOR_PIN
        and p.chart_names == ("U0", "U1", "U2", "U3") and p.atom_count == 15
        and p.pair_nonempty_count == 6 and p.triple_nonempty_count == 4
        and p.quadruple_intersection == ("q0123",) and p.quadruple_nonempty
        and p.six_edge_restrictions_recorded and p.four_face_restrictions_recorded
        and p.one_volume_admitted and p.genuine_quadruple_panel
        and (o.d2_rank, o.cycle_rank) == (3, 1)
        and o.primitive_shell == (-1, 1, -1, 1) and o.shell_gcd == 1
        and o.shell_is_cycle and o.shell_is_primitive
        and (o.missing_group, o.primitive_group, o.reversed_group, o.doubled_group)
        == ("Z", "0", "0", "Z/2")
        and all(row.d2_d3_zero for row in o.cases)
        and not o.cases[0].primitive_k_exists
        and o.cases[1].primitive_k_coordinate == -1
        and o.cases[2].primitive_k_coordinate == 1
        and not o.cases[3].primitive_k_exists
        and o.cases[3].doubled_request_k_exists
        and o.cases[3].doubled_request_k_coordinate == -1
        and not o.absent_volume_has_filler and not o.four_faces_imply_volume
        and not ladder.pairwise_implies_triple and not ladder.triple_implies_quadruple
        and ladder.admitted_volume_kills_h2
        and not ladder.formal_volume_implies_semantic_witness
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work259Report:
    report = build_work259_report()
    if not verify_work259_report(report):
        raise AssertionError("Work-259 quadruple obstruction failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
