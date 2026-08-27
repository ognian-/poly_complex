"""Work 186: semantic comparison cells versus proof-relevant cells.

Exact guarded diamonds in the factor and EML semantic-state diagrams yield
witnessed semantic comparison cells.  Proof cells remain a separate type and
require a literal constructor plus an exact boundary adapter.  The Work-126
macro/expansion cell supplies one positive proof cell; its E46 Peiffer family
supplies the decisive state-square-without-proof-cell control.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from . import eml_semantic_state as emlstate
from . import factor_semantic_state as factor
from . import proof_relevant_derivations as proof126
from . import semantic_state_core as core


__all__ = [
    "WORK186_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "StateSquare", "SemanticComparisonCell", "SemanticComparisonCensus",
    "ProofInventoryCensus", "AdapterDecision", "HigherBoundaryControl",
    "Work186SemanticProofComparisonsReport", "state_squares",
    "verify_state_square", "semantic_comparison_cell",
    "build_work186_semantic_proof_comparisons_report",
    "verify_work186_semantic_proof_comparisons_report", "focused_attacks",
    "self_check",
]


WORK186_IDENTIFIER = "Coh_poly/work186-semantic-proof-comparisons/v1"
EXPECTED_REPORT_DIGEST = "c6aca818abc24b47e3526665a278bd4d6a0508e7e89806d2b1c95d40b7af7210"
SOURCE_PINS = (
    (
        "apoly/semantic_state_morphisms.py",
        "4b69f2e263236dc47df7b6689fd4a47c30d54a2df94d6721ebc7b3099cd95a99",
    ),
    (
        "apoly/proof_relevant_derivations.py",
        "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75",
    ),
    (
        "apoly/cross_lineage_route_transfer.py",
        "b7c0ef78cc9504fa2ad6971f0bc3c8d99b092565109cd8951ab72b5dd11f0d2f",
    ),
    (
        "apoly/joint_display_work136.py",
        "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15",
    ),
    (
        "apoly/permutohedral_route_witnesses.py",
        "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336",
    ),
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


def _map_semantic_key(mapping: core.GuardedMap) -> tuple[object, ...]:
    return mapping.source_type, mapping.target_type, mapping.table


@dataclass(frozen=True, slots=True)
class StateSquare:
    identifier: str
    sector: str
    source_ideal: core.Ideal
    left_event: int
    right_event: int
    corner_type_tokens: tuple[str, str, str, str]
    left_route_word: tuple[str, str]
    right_route_word: tuple[str, str]
    left_composite: core.GuardedMap
    right_composite: core.GuardedMap
    source_witness: str
    semantic_equal: bool
    route_tokens_distinct: bool
    proof_constructor_supplied: bool
    digest: str


def state_squares(
    diagram: core.SemanticStateDiagram, *, sector: str,
) -> tuple[StateSquare, ...]:
    if not core.diagram_valid(diagram):
        raise ValueError("invalid semantic-state diagram")
    objects = {row.ideal: row for row in diagram.objects}
    rows = []
    for ideal in core.order_ideals(diagram.dependency):
        for left, right in combinations(core.enabled_events(diagram.dependency, ideal), 2):
            left_ideal = tuple(sorted((*ideal, left)))
            right_ideal = tuple(sorted((*ideal, right)))
            target = tuple(sorted((*ideal, left, right)))
            left_map = core.path_composite(diagram, ideal, (left, right))
            right_map = core.path_composite(diagram, ideal, (right, left))
            cell = _seal(StateSquare(
                f"{diagram.identifier}/square/{ideal}/{left}-{right}", sector,
                ideal, left, right,
                (
                    objects[ideal].type_token, objects[left_ideal].type_token,
                    objects[right_ideal].type_token, objects[target].type_token,
                ), left_map.word, right_map.word, left_map, right_map,
                f"supplied enabled-pair square in {diagram.identifier}",
                _map_semantic_key(left_map) == _map_semantic_key(right_map),
                left_map.word != right_map.word, False, "",
            ))
            if not verify_state_square(cell):
                raise AssertionError("invalid constructed state square")
            rows.append(cell)
    return tuple(rows)


def verify_state_square(square: StateSquare) -> bool:
    try:
        return (
            type(square) is StateSquare and bool(square.identifier)
            and bool(square.sector) and square.left_event != square.right_event
            and len(square.corner_type_tokens) == 4
            and len(set(square.corner_type_tokens)) == 4
            and len(square.left_route_word) == len(square.right_route_word) == 2
            and square.left_route_word == tuple(reversed(square.right_route_word))
            and square.route_tokens_distinct
            and square.semantic_equal
            and not square.proof_constructor_supplied
            and _map_semantic_key(square.left_composite)
                == _map_semantic_key(square.right_composite)
            and square.digest == _digest(replace(square, digest=""))
        )
    except (AttributeError, TypeError, ValueError):
        return False


@dataclass(frozen=True, slots=True)
class SemanticComparisonCell:
    identifier: str
    state_square_digest: str
    boundary_words: tuple[tuple[str, ...], tuple[str, ...]]
    equality_witness: str
    exact_guarded_domain: tuple[int, ...]
    event_tokens_quotiented: bool
    proof_role_claimed: bool
    digest: str


def semantic_comparison_cell(square: StateSquare) -> SemanticComparisonCell:
    if not verify_state_square(square):
        raise ValueError("semantic cell needs a valid exact state square")
    result = _seal(SemanticComparisonCell(
        f"semantic-comparison/{square.identifier}", square.digest,
        (square.left_route_word, square.right_route_word),
        "exact equality of typed guarded partial-map composites",
        square.left_composite.domain, False, False, "",
    ))
    return result


def _semantic_cell_valid(cell: SemanticComparisonCell, square: StateSquare) -> bool:
    return (
        type(cell) is SemanticComparisonCell
        and verify_state_square(square)
        and cell.state_square_digest == square.digest
        and cell.boundary_words == (square.left_route_word, square.right_route_word)
        and cell.exact_guarded_domain == square.left_composite.domain
        and not cell.event_tokens_quotiented and not cell.proof_role_claimed
        and cell.digest == _digest(replace(cell, digest=""))
    )


@dataclass(frozen=True, slots=True)
class SemanticComparisonCensus:
    sector: str
    state_square_count: int
    comparison_cell_count: int
    guarded_input_checks: int
    comparison_failures: int
    distinct_boundary_word_pairs: int
    proof_cells_inferred: int


@dataclass(frozen=True, slots=True)
class ProofInventoryCensus:
    named_paths: int
    parallel_family_count: int
    declared_comparison_cell_count: int
    endpoint_cell_factory_exists: bool
    macro_expansion_cell_valid: bool
    macro_boundary_kind: str
    peiffer_path_count: int
    peiffer_path_lengths: tuple[int, ...]
    peiffer_paths_distinct: bool
    peiffer_declared_cell_matches: int
    peiffer_state_square_present: bool
    peiffer_proof_cell_present: bool


@dataclass(frozen=True, slots=True)
class AdapterDecision:
    identifier: str
    boundary_kind: str
    state_square_present: bool
    semantic_equality_witnessed: bool
    proof_constructor_present: bool
    exact_boundary_adapter_present: bool
    semantic_cell_admitted: bool
    proof_cell_admitted: bool
    missing_witness: str


@dataclass(frozen=True, slots=True)
class HigherBoundaryControl:
    identifier: str
    supplied_lower_cells: int
    closed_boundary: bool
    admitted_higher_filler: bool
    inferred_higher_filler: bool
    reopening_witness: str


@dataclass(frozen=True, slots=True)
class Work186SemanticProofComparisonsReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    factor: SemanticComparisonCensus
    eml: SemanticComparisonCensus
    proof_inventory: ProofInventoryCensus
    decisions: tuple[AdapterDecision, ...]
    higher_controls: tuple[HigherBoundaryControl, ...]
    adapter_rule: str
    semantic_equals_proof_claimed: bool
    automatic_filler_factory_claimed: bool
    nonclaims: tuple[str, ...]
    digest: str


def _semantic_census(
    diagram: core.SemanticStateDiagram, sector: str,
) -> SemanticComparisonCensus:
    squares = state_squares(diagram, sector=sector)
    cells = tuple(semantic_comparison_cell(square) for square in squares)
    failures = sum(not _semantic_cell_valid(cell, square)
                   for cell, square in zip(cells, squares, strict=True))
    return SemanticComparisonCensus(
        sector, len(squares), len(cells),
        sum(len(square.left_composite.domain) for square in squares), failures,
        len({(square.left_route_word, square.right_route_word) for square in squares}),
        sum(cell.proof_role_claimed for cell in cells),
    )


def _proof_inventory() -> ProofInventoryCensus:
    # This is a narrow reconstruction of the selected path/cell inventory,
    # not a Work-126 report or gate replay.
    catalogue = proof126.build_derivation_catalogue()
    inventory = proof126.build_coherence_inventory(catalogue)
    paths = {path.identifier: path for path in catalogue.paths}
    peiffer = (
        paths["derive/E46/E4512/peiffer-left-first"],
        paths["derive/E46/E4512/peiffer-right-first"],
    )
    declared = inventory.declared_cells[0]
    expansion = paths["derive/E4/E4512/short"]
    matches = sum(
        declared.expansion_path_digest == path.digest for path in peiffer
    )
    return ProofInventoryCensus(
        len(catalogue.paths), len(inventory.parallel_families),
        len(inventory.declared_cells), inventory.endpoint_cell_factory_exists,
        declared.verifies(inventory.macro, expansion),
        "named macro versus its literal two-step expansion", len(peiffer),
        tuple(len(path.steps) for path in peiffer),
        peiffer[0].digest != peiffer[1].digest
        and peiffer[0].address_trace != peiffer[1].address_trace,
        matches, True, matches > 0,
    )


DECISIONS = (
    AdapterDecision(
        "work186/factor-enabled-pair", "Boolean state square", True, True,
        False, False, True, False,
        "a proof-relevant constructor and boundary adapter",
    ),
    AdapterDecision(
        "work186/eml-expanded-enabled-pair", "Boolean scheduling square",
        True, True, False, False, True, False,
        "a proof-relevant EML comparison constructor",
    ),
    AdapterDecision(
        "work186/etp-peiffer", "two opposite orders of independent rewrites",
        True, True, False, True, True, False,
        "a declared comparison cell for the two Peiffer path digests",
    ),
    AdapterDecision(
        "work186/work126-macro-expansion",
        "named macro versus literal expansion", False, True, True, True,
        False, True, "",
    ),
)


HIGHER_CONTROLS = (
    HigherBoundaryControl(
        "work186/checkerboard-pairwise-not-joint", 12, True, False, False,
        "one source-history or explicit joint-lift token",
    ),
    HigherBoundaryControl(
        "work186/route-hexagon-no-cube", 6, True, False, False,
        "a supplied Boolean three-cell or proof-relevant 3-constructor",
    ),
)


def build_work186_semantic_proof_comparisons_report(
) -> Work186SemanticProofComparisonsReport:
    factor_diagram = factor.build_factor_diagram(identifier="work186/factor")
    eml_diagram = emlstate.build_eml_fixture("expanded").diagram
    return _seal(Work186SemanticProofComparisonsReport(
        WORK186_IDENTIFIER, SOURCE_PINS,
        _semantic_census(factor_diagram, "factor-normalization"),
        _semantic_census(eml_diagram, "guarded-expanded-eml"),
        _proof_inventory(), DECISIONS, HIGHER_CONTROLS,
        "a proof cell is admitted only with a literal proof constructor and an exact adapter matching both typed boundary paths",
        False, False,
        (
            "semantic equality cells retain distinct event-route tokens",
            "a semantic comparison cell is not assigned proof rank",
            "the ETP Peiffer state square has no declared comparison filler",
            "the Work-126 macro cell is not an independent-event state square",
            "parallel endpoints do not invoke an endpoint-cell factory",
            "pairwise comparison cells do not infer a joint higher filler",
            "closed route-dual boundaries do not infer source cells",
            "no semantic/proof cell ontology is identified globally",
        ), "",
    ))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def verify_work186_semantic_proof_comparisons_report(
    report: Work186SemanticProofComparisonsReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work186SemanticProofComparisonsReport:
            return False
        if report.identifier != WORK186_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        if (report.factor.sector, report.factor.state_square_count,
                report.factor.comparison_cell_count,
                report.factor.guarded_input_checks,
                report.factor.comparison_failures,
                report.factor.distinct_boundary_word_pairs,
                report.factor.proof_cells_inferred) != (
                    "factor-normalization", 24, 24, 864, 0, 6, 0):
            return False
        if (report.eml.sector, report.eml.state_square_count,
                report.eml.comparison_cell_count,
                report.eml.guarded_input_checks,
                report.eml.comparison_failures,
                report.eml.distinct_boundary_word_pairs,
                report.eml.proof_cells_inferred) != (
                    "guarded-expanded-eml", 1, 1, 7, 0, 1, 0):
            return False
        proof = report.proof_inventory
        if (proof.named_paths, proof.parallel_family_count,
                proof.declared_comparison_cell_count,
                proof.endpoint_cell_factory_exists,
                proof.macro_expansion_cell_valid,
                proof.peiffer_path_count, proof.peiffer_path_lengths,
                proof.peiffer_paths_distinct, proof.peiffer_declared_cell_matches,
                proof.peiffer_state_square_present,
                proof.peiffer_proof_cell_present) != (
                    22, 2, 1, False, True, 2, (4, 4), True, 0, True, False):
            return False
        if report.decisions != DECISIONS or report.higher_controls != HIGHER_CONTROLS:
            return False
        if sum(row.semantic_cell_admitted for row in report.decisions) != 3:
            return False
        if sum(row.proof_cell_admitted for row in report.decisions) != 1:
            return False
        if any(row.inferred_higher_filler for row in report.higher_controls):
            return False
        if "literal proof constructor" not in report.adapter_rule:
            return False
        if report.semantic_equals_proof_claimed or report.automatic_filler_factory_claimed:
            return False
        if len(report.nonclaims) != 8:
            return False
        return True
    except (AttributeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work186SemanticProofComparisonsReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work186_semantic_proof_comparisons_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("lost-factor-square", replace(report, factor=replace(
            report.factor, state_square_count=23), digest=""), True),
        ("guard-erasure", replace(report, eml=replace(
            report.eml, guarded_input_checks=0), digest=""), True),
        ("semantic-as-proof", replace(report, semantic_equals_proof_claimed=True,
                                      digest=""), True),
        ("peiffer-cell-invented", replace(report, proof_inventory=replace(
            report.proof_inventory, peiffer_proof_cell_present=True), digest=""), True),
        ("endpoint-factory-invented", replace(report, proof_inventory=replace(
            report.proof_inventory, endpoint_cell_factory_exists=True), digest=""), True),
        ("etp-proof-admitted", replace(report, decisions=report.decisions[:2] + (
            replace(report.decisions[2], proof_cell_admitted=True),
        ) + report.decisions[3:], digest=""), True),
        ("joint-filler-inferred", replace(report, higher_controls=(replace(
            report.higher_controls[0], inferred_higher_filler=True),
            report.higher_controls[1]), digest=""), True),
        ("automatic-factory", replace(report, automatic_filler_factory_claimed=True,
                                      digest=""), True),
    )
    return tuple((name, not verify_work186_semantic_proof_comparisons_report(
        _seal(candidate) if reseal else candidate, check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    report = build_work186_semantic_proof_comparisons_report()
    return (
        verify_work186_semantic_proof_comparisons_report(report)
        and all(rejected for _, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work186_semantic_proof_comparisons_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 186 semantic/proof comparison self-check failed")
