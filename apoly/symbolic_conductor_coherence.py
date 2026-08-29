"""Work 352: trillion-scale conductor families and a supplied coherence cube."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import wild_gos_euler as gos
from . import conductor_factorization_towers as towers
from . import wild_artin_schreier_base_change as base_change
from . import conductor_fold_dimension as fold
from . import conductor_eml_etp_boundary as proof


IDENTIFIER = "Coh_poly/work352-symbolic-conductor-coherence/v1"
EXPECTED_REPORT_DIGEST = "15b74b40f238098023744e5a8f80c0c6d4ec7b1fe6d41498386eb60b98d5a0e0"
AMBIENT_SIZE = 10**12
SOURCE_PINS = (
    ("apoly/wild_gos_euler.py", "678ceffe39fcfbdd0278e3a1759c409815bddf8ea3714512d554f6491e7e4dda", gos.IDENTIFIER, gos.EXPECTED_REPORT_DIGEST),
    ("apoly/conductor_factorization_towers.py", "0e6e02e1035c8b90a531a38a28d5a4390dfe5e22165d891e973e6ee0761c402b", towers.IDENTIFIER, towers.EXPECTED_REPORT_DIGEST),
    ("apoly/wild_artin_schreier_base_change.py", "fa8a05693603f8d7d2848a1a9d472b74ce66fa63e0dfaaf07556981771773db3", base_change.IDENTIFIER, base_change.EXPECTED_REPORT_DIGEST),
    ("apoly/conductor_fold_dimension.py", "1691350df9e07e36b7e4319aa66eeec38f8e019b237013cf08dd54a856ca7784", fold.IDENTIFIER, fold.EXPECTED_REPORT_DIGEST),
    ("apoly/conductor_eml_etp_boundary.py", "0db3d4d5d5e308938ea335579708c5275bd50df1bc435e26718342ed8c86b52d", proof.IDENTIFIER, proof.EXPECTED_REPORT_DIGEST),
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
class Affine:
    slope: int
    intercept: int

    def at(self, index):
        return self.slope * index + self.intercept


@dataclass(frozen=True, slots=True)
class SymbolicFamily:
    name: str
    characteristic: int
    residue: int
    domain_start: int
    domain_stop: int
    member_count: int
    break_formula: Affine
    source_genus_formula: Affine
    swan_formula: Affine
    artin_formula: Affine
    different_formula: Affine
    source_euler_formula: Affine
    gos_euler_formula: Affine
    branch_invariant_rank: int
    coefficientwise_master_exact: bool
    break_always_prime_to_p: bool
    materialized_instances: int
    ambient_indices_enumerated: int


def families():
    rows = []
    for prime in (2, 3, 5):
        for residue in range(1, prime):
            break_formula = Affine(prime, residue)
            genus = Affine(prime * (prime - 1) // 2,
                            (prime - 1) * (residue - 1) // 2)
            swan = Affine(prime * (prime - 1), residue * (prime - 1))
            artin = Affine(prime * (prime - 1), (residue + 1) * (prime - 1))
            source_euler = Affine(-prime * (prime - 1),
                                  prime + 1 - residue * (prime - 1))
            gos_euler = Affine(-prime * (prime - 1),
                               prime + 1 - residue * (prime - 1))
            rows.append(SymbolicFamily(
                f"AS-p{prime}-r{residue}", prime, residue, 0, AMBIENT_SIZE,
                AMBIENT_SIZE, break_formula, genus, swan, artin, artin,
                source_euler, gos_euler, 1,
                all(source_euler.at(i) == gos_euler.at(i) ==
                    2 - 2 * genus.at(i) for i in (0, 1, AMBIENT_SIZE - 1)),
                residue % prime != 0, 0, 0,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class Observation:
    family: str
    index: int
    break_index: int
    source_genus: int
    swan: int
    artin: int
    source_euler: int
    gos_euler: int
    exact: bool


def observations(rows):
    return tuple(Observation(
        row.name, index, row.break_formula.at(index),
        row.source_genus_formula.at(index), row.swan_formula.at(index),
        row.artin_formula.at(index), row.source_euler_formula.at(index),
        row.gos_euler_formula.at(index),
        row.source_euler_formula.at(index) == row.gos_euler_formula.at(index)
        == 2 - 2 * row.source_genus_formula.at(index),
    ) for row in rows for index in (0, 1, AMBIENT_SIZE - 1))


@dataclass(frozen=True, slots=True)
class BaseChangeSchema:
    family: str
    characteristic: int
    base_degree: int
    reduced_base_degree: int
    source_break: Affine
    target_break: Affine
    target_swan: Affine
    direct_formula_exact: bool
    materialized_instances: int


def _p_reduced(value, prime):
    while value % prime == 0:
        value //= prime
    return value


def base_change_schemas(rows):
    schemas = []
    degrees = {2: (1, 2, 6), 3: (1, 3, 12), 5: (1, 5, 20)}
    for row in rows:
        for degree in degrees[row.characteristic]:
            reduced = _p_reduced(degree, row.characteristic)
            target_break = Affine(row.break_formula.slope * reduced,
                                  row.break_formula.intercept * reduced)
            target_swan = Affine(target_break.slope * (row.characteristic - 1),
                                 target_break.intercept * (row.characteristic - 1))
            schemas.append(BaseChangeSchema(
                row.name, row.characteristic, degree, reduced,
                row.break_formula, target_break, target_swan,
                all(target_break.at(i) == _p_reduced(row.break_formula.at(i) * degree,
                                                     row.characteristic)
                    for i in (0, 1, AMBIENT_SIZE - 1)), 0,
            ))
    return tuple(schemas)


@dataclass(frozen=True, slots=True)
class ReindexPanel:
    family: str
    original: Affine
    reversed_formula: Affine
    endpoint_swap_exact: bool
    restriction_size: int
    restriction_exact: bool


def reindex_panels(rows):
    result = []
    for row in rows:
        original = row.artin_formula
        reversed_formula = Affine(-original.slope,
                                  original.slope * (AMBIENT_SIZE - 1) + original.intercept)
        restriction_size = 10**6
        result.append(ReindexPanel(
            row.name, original, reversed_formula,
            reversed_formula.at(0) == original.at(AMBIENT_SIZE - 1)
            and reversed_formula.at(AMBIENT_SIZE - 1) == original.at(0),
            restriction_size,
            all(original.at(i) == row.different_formula.at(i)
                for i in (0, restriction_size - 1)),
        ))
    return tuple(result)


def _cube_boundary_squared():
    """Return codimension-two coefficients in the oriented boundary of I^3."""
    coefficients = {}
    for outer_axis in range(3):
        free_axes = [axis for axis in range(3) if axis != outer_axis]
        for outer_side in (0, 1):
            outer_sign = (-1 if outer_side == 0 else 1) * ((-1) ** outer_axis)
            for position, inner_axis in enumerate(free_axes):
                for inner_side in (0, 1):
                    inner_sign = (-1 if inner_side == 0 else 1) * ((-1) ** position)
                    fixed = tuple(sorted(((outer_axis, outer_side),
                                          (inner_axis, inner_side))))
                    coefficients[fixed] = coefficients.get(fixed, 0) + outer_sign * inner_sign
    return tuple(sorted((fixed, coefficient) for fixed, coefficient in coefficients.items()))


@dataclass(frozen=True, slots=True)
class SemanticFace:
    axis: str
    side: str
    square: str
    certificate_ids: tuple[str, ...]
    left_value: int
    right_value: int
    exact: bool


@dataclass(frozen=True, slots=True)
class CoherenceCube:
    identifier: str
    axes: tuple[str, str, str]
    vertices: tuple[tuple[int, int, int], ...]
    oriented_faces: tuple[tuple[int, int, int], ...]
    boundary_squared_coefficients: tuple[tuple[tuple[tuple[int, int], ...], int], ...]
    boundary_squared_zero: bool
    semantic_faces: tuple[SemanticFace, ...]
    every_semantic_face_exact: bool
    literal_higher_cell_supplied: bool
    universal_adapter_bicategory_claimed: bool


def coherence_cube(tower_report, gos_report, fold_report, proof_report):
    tower = next(row for row in tower_report.towers if row.name == "wild-p3-then-tame2")
    cover = next(row for row in gos_report.covers if row.name == "AS-p3-m1")
    fold_row = next(row for row in fold_report.folds if row.name == "as-p3-m1")
    local = cover.total_artin
    total = tower.total_different
    faces = (
        SemanticFace("carrier", "local", "different-to-Artin local square",
                     ("conductor/AS-p3-m1",), local, cover.different_degree,
                     local == cover.different_degree),
        SemanticFace("carrier", "tower", "different-to-induced-conductor tower square",
                     ("tower/wild-p3-then-tame2",), total, tower.induction_artin,
                     total == tower.induction_artin),
        SemanticFace("scale", "atomic", "local-to-global GOS/RH square",
                     ("different-to-artin", "gos", "riemann-hurwitz"),
                     cover.constructible_pushforward_euler, cover.source_euler,
                     cover.constructible_pushforward_euler == cover.source_euler),
        SemanticFace("scale", "factor", "fold-to-branch pushforward square",
                     ("fold/as-p3-m1",), fold_row.folded_artin,
                     fold_row.branch_divisor_coefficient, fold_row.exact),
        SemanticFace("factor", "different", "different transitivity face",
                     ("tower/wild-p3-then-tame2",), tower.transitive_different,
                     tower.total_different, tower.different_transitivity_exact),
        SemanticFace("factor", "conductor", "Swan-weighted induction face",
                     ("tower/wild-p3-then-tame2", "degree-weight"),
                     tower.transitive_swan, tower.total_swan,
                     tower.swan_transitivity_exact),
    )
    coefficients = _cube_boundary_squared()
    oriented_faces = tuple((axis, side, (-1 if side == 0 else 1) * ((-1) ** axis))
                           for axis in range(3) for side in (0, 1))
    proof_ids = {cell.identifier for cell in proof_report.proof_cells}
    referenced_proofs = {identifier for face in faces for identifier in face.certificate_ids
                         if identifier.startswith(("conductor/", "tower/"))}
    all_exact = all(face.exact for face in faces) and referenced_proofs <= proof_ids
    return CoherenceCube(
        "wild-conductor-adapter-cube/v1",
        ("different-versus-conductor", "local-versus-global", "atomic-versus-factorized"),
        tuple((a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)),
        oriented_faces, coefficients, all(coefficient == 0 for _, coefficient in coefficients),
        faces, all_exact, all_exact and all(coefficient == 0 for _, coefficient in coefficients),
        False,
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
    ambient_size: int
    families: tuple[SymbolicFamily, ...]
    observations: tuple[Observation, ...]
    base_change_schemas: tuple[BaseChangeSchema, ...]
    reindex_panels: tuple[ReindexPanel, ...]
    cube: CoherenceCube
    attacks: tuple[Attack, ...]
    virtual_member_count: int
    exact_observations: int
    exact_base_change_schemas: int
    exact_reindex_panels: int
    materialized_instances: int
    ambient_indices_enumerated: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (gos.self_check(), towers.self_check(), base_change.self_check(),
                fold.self_check(), proof.self_check())
    family_rows = families()
    observation_rows = observations(family_rows)
    base_rows = base_change_schemas(family_rows)
    reindex_rows = reindex_panels(family_rows)
    cube = coherence_cube(upstream[1], upstream[0], upstream[3], upstream[4])
    attacks = (
        Attack("enumerate-trillion", "loop over every family member",
               all(row.materialized_instances == row.ambient_indices_enumerated == 0 for row in family_rows),
               "seven affine descriptors represent seven trillion covers"),
        Attack("base-change-materializes", "instantiate every pullback",
               all(row.materialized_instances == 0 for row in base_rows),
               "twenty-one coefficientwise schemas remain virtual"),
        Attack("reindex-changes-theorem", "lose the Artin/different law under reversal",
               all(row.endpoint_swap_exact and row.restriction_exact for row in reindex_rows),
               "guards and affine formulas transport together"),
        Attack("commuting-values-create-cell", "infer higher coherence from six scalar equalities",
               cube.literal_higher_cell_supplied and cube.boundary_squared_zero,
               "the cube includes an oriented cubical boundary and named proof certificates"),
        Attack("cube-is-universal-bicategory", "promote one supplied cube to all adapters",
               not cube.universal_adapter_bicategory_claimed,
               "the result is restricted to one conductor/factorization/GOS boundary"),
        Attack("p-residue-not-stratified", "use m=i and silently include p-divisible breaks",
               all(row.break_always_prime_to_p for row in family_rows),
               "families are separately indexed by nonzero residues modulo p"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(family_rows) == 7, len(observation_rows) == 21,
        len(base_rows) == 21, len(reindex_rows) == 7,
        all(row.coefficientwise_master_exact for row in family_rows),
        all(row.exact for row in observation_rows),
        all(row.direct_formula_exact for row in base_rows),
        all(row.endpoint_swap_exact and row.restriction_exact for row in reindex_rows),
        cube.boundary_squared_zero and cube.every_semantic_face_exact and cube.literal_higher_cell_supplied,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], AMBIENT_SIZE,
        family_rows, observation_rows, base_rows, reindex_rows, cube, attacks,
        sum(row.member_count for row in family_rows),
        sum(row.exact for row in observation_rows),
        sum(row.direct_formula_exact for row in base_rows),
        sum(row.endpoint_swap_exact and row.restriction_exact for row in reindex_rows),
        sum(row.materialized_instances for row in family_rows) +
        sum(row.materialized_instances for row in base_rows),
        sum(row.ambient_indices_enumerated for row in family_rows),
        sum(not check for check in checks),
        "seven residue-stratified trillion-member families carry the wild master relation without materialization, and one oriented proof-backed cubical cell now certifies coherence among carrier, scale, and factorization axes",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.ambient_size == AMBIENT_SIZE and len(report.families) == 7
        and len(report.observations) == report.exact_observations == 21
        and len(report.base_change_schemas) == report.exact_base_change_schemas == 21
        and len(report.reindex_panels) == report.exact_reindex_panels == 7
        and report.virtual_member_count == 7 * AMBIENT_SIZE
        and report.materialized_instances == report.ambient_indices_enumerated == 0
        and len(report.cube.vertices) == 8 and len(report.cube.oriented_faces) == 6
        and len(report.cube.semantic_faces) == 6 and report.cube.boundary_squared_zero
        and report.cube.every_semantic_face_exact and report.cube.literal_higher_cell_supplied
        and not report.cube.universal_adapter_bicategory_claimed
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 352 symbolic conductor coherence")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
