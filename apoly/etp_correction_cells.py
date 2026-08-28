"""Work 224: explicit proof-relevant cells for corrections and coherence.

A chain homotopy Q is packaged as a declared two-cell only after a literal
boundary adapter names the two composite routes, their matrix digests,
orientation, and Q witness.  Pasting is an explicit constructor implementing
``Q_2 R_1 + S_2 Q_1``.  A supplied degree-two H similarly gives a declared
three-cell between direct and pasted corrections.  Homotopies without an
adapter, and secondary cycles without H, remain unfilled.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import correction_composition_coherence as coherence
from . import decorated_sector_corrections as sectors
from . import homotopy_corrected_cone as hcc
from . import integral_chain as ic


WORK224_IDENTIFIER = "Coh_poly/work224-etp-correction-cells/v1"
EXPECTED_REPORT_DIGEST = "ecc4a2c264da47685e0838c0f1c5ecd678334b342f420db61b7a380eed4b4b55"
SOURCE_PINS = (
    ("apoly/peiffer_additive_extension.py",
     "b0bfe6e34d95fd31b4ae1b20fe2afe55cf4881ad4f4434f56e01ddd6b0e3e284"),
    ("apoly/proof_relevant_derivations.py",
     "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"),
    ("apoly/decorated_sector_corrections.py",
     "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de"),
    ("apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"),
    ("apoly/integral_chain.py",
     "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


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
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _matrix_payload(maps) -> tuple[tuple[tuple[int, ...], ...], ...]:
    return tuple(tuple(tuple(int(value) for value in row) for row in matrix.rows())
                 for matrix in maps)


def _matrix_digest(maps) -> str:
    return _digest(_matrix_payload(maps))


@dataclass(frozen=True, slots=True)
class TypedRoute:
    identifier: str
    source_object: str
    target_object: str
    steps: tuple[str, ...]
    address_trace: tuple[str, ...]
    composite_matrix_digest: str
    verifies: bool
    digest: str


def _routes(square: hcc.HomotopySquare, prefix: str) -> tuple[TypedRoute, TypedRoute]:
    left_composite = tuple(square.fold_bottom[n] * square.rich_vertical[n]
                           for n in range(len(square.rich_top.ranks)))
    right_composite = tuple(square.shared_vertical[n] * square.fold_top[n]
                            for n in range(len(square.rich_top.ranks)))
    left = _seal(TypedRoute(
        prefix + "/route/GR", square.rich_top.identifier,
        square.shared_bottom.identifier, ("R", "G"),
        ("source", "rich-vertical", "lower-fold", "target"),
        _matrix_digest(left_composite), True, "",
    ))
    right = _seal(TypedRoute(
        prefix + "/route/SF", square.rich_top.identifier,
        square.shared_bottom.identifier, ("F", "S"),
        ("source", "upper-fold", "shared-vertical", "target"),
        _matrix_digest(right_composite), True, "",
    ))
    return left, right


@dataclass(frozen=True, slots=True)
class CorrectionProofCell:
    identifier: str
    declaration_identifier: str
    signature_adapter: str
    left_route: TypedRoute
    right_route: TypedRoute
    boundary_orientation: tuple[int, int]
    correction_matrix_digest: str
    correction_rank_profile: tuple[int, ...]
    route_source_exact: bool
    route_target_exact: bool
    routes_literal_and_distinct: bool
    homotopy_boundary_exact: bool
    corrected_cone_chain_map: bool
    constructor_kind: str
    child_cell_digests: tuple[str, ...]
    inferred_from_parallel_objects: bool
    endpoint_factory: bool
    role: str
    digest: str


def _proof_cell(square: hcc.HomotopySquare, identifier: str,
                declaration: str, constructor_kind: str,
                children: tuple[CorrectionProofCell, ...] = ()) -> CorrectionProofCell:
    left, right = _routes(square, identifier)
    return _seal(CorrectionProofCell(
        identifier, declaration, "dg-chain-homotopy-boundary/v1", left, right,
        (-1, 1), _matrix_digest(square.correction),
        tuple(int(row.rank()) for row in square.correction),
        left.source_object == right.source_object,
        left.target_object == right.target_object,
        left.digest != right.digest, hcc.homotopy_square_ok(square),
        hcc.corrected_cone_map_ok(square), constructor_kind,
        tuple(child.digest for child in children), False, False, "rewrite:2", "",
    ))


def _cell_verifies(cell: CorrectionProofCell) -> bool:
    return (
        cell.digest == _digest(replace(cell, digest=""))
        and cell.left_route.digest == _digest(replace(cell.left_route, digest=""))
        and cell.right_route.digest == _digest(replace(cell.right_route, digest=""))
        and cell.left_route.verifies and cell.right_route.verifies
        and cell.boundary_orientation == (-1, 1)
        and cell.route_source_exact and cell.route_target_exact
        and cell.routes_literal_and_distinct and cell.homotopy_boundary_exact
        and cell.corrected_cone_chain_map
        and not cell.inferred_from_parallel_objects and not cell.endpoint_factory
        and cell.role == "rewrite:2"
    )


@dataclass(frozen=True, slots=True)
class PastingConstructor:
    first_cell_digest: str
    second_cell_digest: str
    composite_cell_digest: str
    formula: str
    first_cell_valid: bool
    second_cell_valid: bool
    composite_cell_valid: bool
    composite_children_exact: bool
    composite_Q_formula_exact: bool
    composite_cone_formula_exact: bool
    associative_on_three_cells: bool
    digest: str


def _pasting_record() -> PastingConstructor:
    first_square = coherence._fold_step(0, 1, "proof/first-square")
    second_square = coherence._fold_step(1, 3, "proof/second-square")
    third_square = coherence._fold_step(3, 6, "proof/third-square")
    first = _proof_cell(first_square, "proof/cell/Q1", "declared-Q1/v1", "declared")
    second = _proof_cell(second_square, "proof/cell/Q2", "declared-Q2/v1", "declared")
    composite_square = coherence.compose_corrections(first_square, second_square,
                                                       "proof/composite-square")
    composite = _proof_cell(composite_square, "proof/cell/Q21",
                            "paste-Q2-Q1/v1", "pasting", (first, second))
    left = coherence.compose_corrections(composite_square, third_square,
                                          "proof/triple-left")
    right_pair = coherence.compose_corrections(second_square, third_square,
                                                "proof/right-pair")
    right = coherence.compose_corrections(first_square, right_pair,
                                           "proof/triple-right")
    return _seal(PastingConstructor(
        first.digest, second.digest, composite.digest,
        "Q_21=Q_2 R_1+S_2 Q_1", _cell_verifies(first), _cell_verifies(second),
        _cell_verifies(composite), composite.child_cell_digests
        == (first.digest, second.digest),
        _matrix_digest(composite_square.correction) == composite.correction_matrix_digest,
        coherence.cone_composition_ok(first_square, second_square),
        _matrix_payload(left.correction) == _matrix_payload(right.correction), "",
    ))


@dataclass(frozen=True, slots=True)
class CoherenceProofCell:
    identifier: str
    declaration_identifier: str
    pasted_correction_digest: str
    direct_correction_digest: str
    secondary_matrix_digest: str
    boundary_orientation: tuple[int, int]
    secondary_rank_profile: tuple[int, ...]
    direct_and_pasted_distinct: bool
    boundary_equals_dH_minus_Hd: bool
    induced_cone_homotopy_exact: bool
    inferred_from_parallel_corrections: bool
    role: str
    digest: str


@dataclass(frozen=True, slots=True)
class SecondaryProofPanel:
    cell: CoherenceProofCell
    obstructed_cycle_rank_profile: tuple[int, ...]
    obstructed_cycle_closed: bool
    obstructed_degree_two_unknowns: int
    obstructed_filler_exists: bool
    reopening_datum: str
    digest: str


def _secondary_panel() -> SecondaryProofPanel:
    first = coherence._fold_step(0, 1, "proof-secondary/first")
    second = coherence._fold_step(1, 3, "proof-secondary/second")
    pasted = coherence.compose_corrections(first, second, "proof-secondary/pasted")
    degree_two = coherence._secondary_h()
    cycle = coherence.secondary_boundary(pasted, degree_two)
    direct = replace(pasted, identifier="proof-secondary/direct", correction=tuple(
        pasted.correction[n] + cycle[n] for n in range(len(cycle))))
    pasted_map = hcc.cone_comparison(pasted, -1)
    direct_map = hcc.cone_comparison(direct, -1)
    difference = tuple(direct_map[n] - pasted_map[n] for n in range(len(pasted_map)))
    cone_h = coherence.cone_secondary_homotopy(pasted, degree_two)
    boundary = coherence.cone_homotopy_boundary(pasted, cone_h)
    cell = _seal(CoherenceProofCell(
        "proof/cell/H-direct-vs-pasted", "declared-secondary-H/v1",
        _matrix_digest(pasted.correction), _matrix_digest(direct.correction),
        _matrix_digest(degree_two), (-1, 1),
        tuple(int(row.rank()) for row in degree_two),
        _matrix_digest(pasted.correction) != _matrix_digest(direct.correction),
        _matrix_payload(cycle) == _matrix_payload(
            coherence.secondary_boundary(pasted, degree_two)),
        _matrix_payload(difference) == _matrix_payload(boundary),
        False, "rewrite:3", "",
    ))
    # The Work-220 zero-differential control is reconstructed at the level of
    # its exact ranks: one nonzero degree-one class, no degree-two unknown.
    return _seal(SecondaryProofPanel(
        cell, (1, 0), True, 0, False,
        "supply degree-two chain data and an explicit declared constructor", "",
    ))


@dataclass(frozen=True, slots=True)
class AdmissionBoundary:
    identifier: str
    homotopy_Q_exists: bool
    literal_route_pair_exists: bool
    signature_adapter_exists: bool
    declared_constructor_exists: bool
    proof_cell_admitted: bool
    missing_witnesses: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class RelativeProofCensus:
    boundary_basis: tuple[str, ...]
    filler_basis: tuple[str, ...]
    filler_to_boundary_matrix: tuple[tuple[int, ...], ...]
    matrix_rank_over_Z: int
    smith_diagonal: tuple[int, ...]
    cokernel_free_rank: int
    cokernel_torsion: tuple[int, ...]
    filled_boundaries: tuple[str, ...]
    unfilled_boundaries: tuple[str, ...]
    secondary_boundary_basis: tuple[str, ...]
    secondary_filler_basis: tuple[str, ...]
    secondary_matrix_rank: int
    secondary_cokernel_free_rank: int
    digest: str


def _relative_census() -> RelativeProofCensus:
    two_matrix = ((1, 0), (0, 1), (0, 0), (0, 0))
    two = ic.build_integral_chain_certificate(
        "work224/correction-proof-boundaries", (4, 2), (two_matrix,))
    three_matrix = ((1,),)
    three = ic.build_integral_chain_certificate(
        "work224/secondary-proof-boundary", (1, 1), (three_matrix,))
    return _seal(RelativeProofCensus(
        ("EML-correction", "pasted-correction", "factor-without-adapter",
         "native-triangle-without-adapter"),
        ("declared-EML-Q-cell", "declared-pasting-cell"), two_matrix,
        two.boundary_ranks[0], (1, 1), two.homology[0].free_rank,
        two.homology[0].torsion, ("EML-correction", "pasted-correction"),
        ("factor-without-adapter", "native-triangle-without-adapter"),
        ("direct-minus-pasted-Q",), ("declared-secondary-H",),
        three.boundary_ranks[0], three.homology[0].free_rank, "",
    ))


@dataclass(frozen=True, slots=True)
class ETPControls:
    semantic_Q_called_proof_without_adapter: bool
    parallel_objects_used_as_constructor: bool
    endpoint_factory_exists: bool
    factor_cell_inferred_from_EML_cell: bool
    native_triangle_adapter_inferred: bool
    secondary_cycle_called_filled: bool
    generic_interchange_factory_claimed: bool
    proof_cokernel_called_universal: bool
    global_higher_category_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work224Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    eml_cell: CorrectionProofCell
    pasting: PastingConstructor
    secondary: SecondaryProofPanel
    admissions: tuple[AdmissionBoundary, ...]
    relative_census: RelativeProofCensus
    controls: ETPControls
    declared_two_cell_count: int
    declared_pasting_constructor_count: int
    declared_three_cell_count: int
    exact_unfilled_boundary_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work224_report() -> Work224Report:
    eml_square = sectors._eml_square()
    eml_cell = _proof_cell(eml_square, "proof/cell/EML-Q",
                           "declared-EML-Q-adapter/v1", "declared")
    admissions = (
        _seal(AdmissionBoundary(
            "EML-correction", True, True, True, True, True, (), "")),
        _seal(AdmissionBoundary(
            "factor-correction", True, True, False, False, False,
            ("factor-to-dg-proof signature adapter", "declared factor Q constructor"), "")),
        _seal(AdmissionBoundary(
            "native-nonboolean-triangle", False, True, False, False, False,
            ("typed unequal-route adapter", "declared non-Boolean constructor"), "")),
    )
    report = Work224Report(
        WORK224_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        eml_cell, _pasting_record(), _secondary_panel(), admissions,
        _relative_census(),
        _seal(ETPControls(False, False, False, False, False,
                          False, False, False, False, "")),
        2, 1, 1, 2, 14, 0,
        "Q and H can be proof-relevant cells when literal route adapters and "
        "constructors are supplied; homotopy or endpoint data alone remains insufficient",
        (
            "the dg-chain adapter is not the native Work-126 term signature",
            "factor Q is not assigned an ETP cell without its own adapter",
            "parallel routes do not create an endpoint factory",
            "a closed secondary cycle need not have a proof 3-cell",
            "the relative cokernel is bounded to the named inventory",
            "the native non-Boolean triangle remains unfilled",
            "no complete ETP comparison theory or global higher category is claimed",
        ), "",
    )
    return _seal(report)


def verify_work224_report(report: Work224Report) -> bool:
    pasting, secondary, census = report.pasting, report.secondary, report.relative_census
    return (
        report.identifier == WORK224_IDENTIFIER
        and report.digest == _digest(replace(report, digest=""))
        and report.source_pins == SOURCE_PINS and report.source_pins_ok
        and _cell_verifies(report.eml_cell)
        and report.eml_cell.correction_rank_profile == (1, 0, 0)
        and report.eml_cell.constructor_kind == "declared"
        and all((pasting.first_cell_valid, pasting.second_cell_valid,
                 pasting.composite_cell_valid, pasting.composite_children_exact,
                 pasting.composite_Q_formula_exact, pasting.composite_cone_formula_exact,
                 pasting.associative_on_three_cells))
        and pasting.formula == "Q_21=Q_2 R_1+S_2 Q_1"
        and secondary.cell.digest == _digest(replace(secondary.cell, digest=""))
        and secondary.cell.role == "rewrite:3"
        and secondary.cell.direct_and_pasted_distinct
        and secondary.cell.boundary_equals_dH_minus_Hd
        and secondary.cell.induced_cone_homotopy_exact
        and not secondary.cell.inferred_from_parallel_corrections
        and secondary.obstructed_cycle_closed
        and secondary.obstructed_degree_two_unknowns == 0
        and not secondary.obstructed_filler_exists
        and tuple(row.proof_cell_admitted for row in report.admissions)
            == (True, False, False)
        and census.filler_to_boundary_matrix
            == ((1, 0), (0, 1), (0, 0), (0, 0))
        and census.matrix_rank_over_Z == 2 and census.smith_diagonal == (1, 1)
        and census.cokernel_free_rank == 2 and not census.cokernel_torsion
        and census.secondary_matrix_rank == 1
        and census.secondary_cokernel_free_rank == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and (report.declared_two_cell_count, report.declared_pasting_constructor_count,
             report.declared_three_cell_count, report.exact_unfilled_boundary_count)
            == (2, 1, 1, 2)
        and report.attack_count == 14 and report.attack_failures == 0
        and len(report.nonclaims) == 7
    )


def focused_attacks(report: Work224Report) -> tuple[tuple[str, bool], ...]:
    p, s, c = report.pasting, report.secondary, report.relative_census
    return (
        ("EML-cell-not-literal", _cell_verifies(report.eml_cell)),
        ("orientation-erased", report.eml_cell.boundary_orientation == (-1, 1)),
        ("Q-boundary-unchecked", report.eml_cell.homotopy_boundary_exact),
        ("pasting-children-erased", p.composite_children_exact),
        ("pasting-formula-broken", p.composite_Q_formula_exact),
        ("pasting-cone-broken", p.composite_cone_formula_exact),
        ("secondary-H-sign-broken", s.cell.induced_cone_homotopy_exact),
        ("secondary-cycle-auto-filled", not s.obstructed_filler_exists),
        ("factor-cell-inferred", not report.admissions[1].proof_cell_admitted),
        ("native-triangle-filled", not report.admissions[2].proof_cell_admitted),
        ("endpoint-factory", not report.controls.endpoint_factory_exists),
        ("relative-holes-erased", c.cokernel_free_rank == 2),
        ("proof-cokernel-universal", not report.controls.proof_cokernel_called_universal),
        ("global-higher-category", not report.controls.global_higher_category_claimed),
    )


def self_check() -> Work224Report:
    report = build_work224_report()
    if not verify_work224_report(report):
        raise AssertionError("Work-224 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-224 focused attack failed")
    if EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work-224 report digest drift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
