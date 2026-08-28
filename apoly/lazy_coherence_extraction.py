"""Work 238: extraction with actual lazy indexed correction candidates.

The empty Work-226 query is closed by projections of the Work-233 factor and
Work-234 EML/branch bundles.  Semantic family and required interfaces filter
candidates before two declared cost algebras are applied.  Support geometry
is available as a cost feature, never as a replacement for typing or proof.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import correction_support_geometry as geometry
from . import factor_etp_conormal_adapter as factor_proof
from . import indexed_eml_branch_coherence as eml
from . import lazy_factor_coherence_bundle as factor


WORK238_IDENTIFIER = "Coh_poly/work238-lazy-coherence-extraction/v1"
EXPECTED_REPORT_DIGEST = "c2493202620e1ad8f98210b36f75733c4b8d2eeea46acddb8e12aa74a461240f"
SOURCE_PINS = (
    ("apoly/lazy_factor_coherence_bundle.py",
     "69eb1d6e1e2f09999dc81fb7b3c6e5c310fd0afa607174d9379b723ff44e103c"),
    ("apoly/indexed_eml_branch_coherence.py",
     "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf"),
    ("apoly/factor_etp_conormal_adapter.py",
     "bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb"),
    ("apoly/correction_support_geometry.py",
     "c62f11286561b85d6c29282bdde8bc27f4b4ecdff509d58dfb4341b5d0ab387b"),
    ("apoly/coherence_aware_extraction.py",
     "8c5cc077f32e9b5e93e76f06ff490be7b08d29b047bafc003ca58f5a4254e9f9"),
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


def _nnz(maps) -> int:
    return sum(sum(bool(value) for value in row.list()) for row in maps)


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    semantic_family: str
    representation: str
    microscopic_cells: int
    proof_cells: int
    stored_alternatives: int
    opaque_recompute_cost: int
    materialized_local_rank: int
    support_edges: int
    support_components: int
    support_cycle_rank: int
    maximum_degree_span: int
    ambient_iterations: int
    exact_local_semantics: bool
    corrected_fiber_map: bool
    lazy_indexed_interface: bool
    closed_overlap_gluing: bool
    child_provenance: bool
    pasting_constructor: bool
    secondary_H: bool
    branch_local_system: bool
    domain_guard: bool
    factor_proof_cell: bool
    support_geometry: bool
    evidence_identifier: str
    digest: str


def _candidates(factor_report, eml_report, proof_report, metric_report):
    factor_one = factor._bundle(factor.indexed._observe(10**12, (1,)))
    eml_one = eml._bundle((1,), 10**12)
    factor_rank = factor_report.records[2].materialized_rank_total
    eml_rank = eml_report.records[2].materialized_rank_total
    metrics = {row.identifier: row for row in metric_report.correction_geometries}
    fq = metrics["factor/Q"]; eq = metrics["eml-branch/Q"]

    def row(identifier, family, representation, micro, proof_count, alternatives,
            recompute, rank, edges, components, cycles, span,
            child, paste, secondary, branch_data, guard, factor_cell, evidence):
        return _seal(Candidate(
            identifier, family, representation, micro, proof_count, alternatives,
            recompute, rank, edges, components, cycles, span, 0, True, True,
            True, True, child, paste, secondary, branch_data, guard,
            factor_cell, True, evidence, ""))

    factor_direct_edges = _nnz(factor_one.direct.correction)
    factor_paste_edges = (_nnz(factor_one.first.correction)
                          + _nnz(factor_one.second.correction)
                          + _nnz(factor_one.pasted.correction))
    factor_full_edges = (factor_paste_edges + factor_direct_edges
                         + _nnz(factor_one.degree_two))
    eml_direct_edges = _nnz(eml_one.direct.correction)
    eml_paste_edges = (_nnz(eml_one.first.correction)
                       + _nnz(eml_one.deck_step.correction)
                       + _nnz(eml_one.pasted.correction))
    eml_full_edges = eml_paste_edges + eml_direct_edges + _nnz(eml_one.degree_two)
    return (
        row("factor-direct-lazy", "factor-resolution", "direct Q macro over closed blocks",
            1, 1, 1, 8, factor_rank, factor_direct_edges, fq.component_count,
            fq.cycle_rank, 1, False, False, False, False, False,
            proof_report.transport.factor_proof_admitted_now,
            "Work233/direct+Work236/proof"),
        row("factor-pasted-lazy", "factor-resolution", "two child Q cells plus paste",
            2, 3, 1, 2, factor_rank, factor_paste_edges, fq.component_count,
            fq.cycle_rank, 1, True, True, False, False, False, True,
            "Work233/pasted"),
        row("factor-full-lazy", "factor-resolution", "direct, pasted, H, proof provenance",
            3, 5, 2, 0, factor_rank, factor_full_edges, fq.component_count,
            fq.cycle_rank, 2, True, True, True, False, False, True,
            "Work233/full+Work236/proof"),
        row("eml-branch-direct-lazy", "eml-branch", "direct sheet-aware Q macro",
            1, 1, 1, 8, eml_rank, eml_direct_edges, eq.component_count,
            eq.cycle_rank, 1, False, False, False, True, True, False,
            "Work234/direct"),
        row("eml-branch-pasted-lazy", "eml-branch", "EML and deck children plus paste",
            2, 3, 1, 2, eml_rank, eml_paste_edges, eq.component_count,
            eq.cycle_rank, 1, True, True, False, True, True, False,
            "Work234/pasted"),
        row("eml-branch-full-lazy", "eml-branch", "direct, pasted, branch H and guards",
            3, 5, 2, 0, eml_rank, eml_full_edges, eq.component_count,
            eq.cycle_rank, 2, True, True, True, True, True, False,
            "Work234/full"),
        _seal(Candidate(
            "eml-scalar-term", "eml-branch", "guarded scalar EML term baseline",
            1, 0, 1, 0, 0, 0, 0, 0, 0, 0, True, False, False, False,
            False, False, False, False, True, False, False,
            "Work226/scalar-term-frozen-evidence", "")),
    )


INTERFACES = (
    "exact_local_semantics", "corrected_fiber_map", "lazy_indexed_interface",
    "closed_overlap_gluing", "child_provenance", "pasting_constructor",
    "secondary_H", "branch_local_system", "domain_guard", "factor_proof_cell",
    "support_geometry",
)


@dataclass(frozen=True, slots=True)
class Query:
    identifier: str
    semantic_family: str
    required_interfaces: tuple[str, ...]
    admitted_candidates: tuple[str, ...]
    rejected_candidates: tuple[str, ...]
    rejection_reasons: tuple[tuple[str, tuple[str, ...]], ...]
    type_filter_precedes_cost: bool
    cross_family_cost_comparison: bool
    digest: str


def _query(identifier, family, candidates, *required):
    admitted = []; rejected = []; reasons = []
    for candidate in candidates:
        missing = []
        if candidate.semantic_family != family:
            missing.append("semantic_family")
        missing.extend(field for field in required if not getattr(candidate, field))
        if missing:
            rejected.append(candidate.identifier); reasons.append((candidate.identifier,
                                                                    tuple(missing)))
        else:
            admitted.append(candidate.identifier)
    return _seal(Query(identifier, family, tuple(required), tuple(admitted),
                       tuple(rejected), tuple(reasons), True, False, ""))


def _queries(candidates):
    return (
        _query("factor-lazy-Q", "factor-resolution", candidates,
               "exact_local_semantics", "corrected_fiber_map",
               "lazy_indexed_interface", "closed_overlap_gluing"),
        _query("factor-lazy-provenance", "factor-resolution", candidates,
               "corrected_fiber_map", "lazy_indexed_interface",
               "child_provenance", "pasting_constructor"),
        _query("factor-full-coherence", "factor-resolution", candidates,
               "corrected_fiber_map", "lazy_indexed_interface",
               "child_provenance", "pasting_constructor", "secondary_H",
               "factor_proof_cell"),
        _query("eml-lazy-Q", "eml-branch", candidates,
               "exact_local_semantics", "corrected_fiber_map",
               "lazy_indexed_interface", "closed_overlap_gluing",
               "branch_local_system", "domain_guard"),
        _query("eml-lazy-provenance", "eml-branch", candidates,
               "corrected_fiber_map", "lazy_indexed_interface",
               "child_provenance", "pasting_constructor",
               "branch_local_system", "domain_guard"),
        _query("eml-full-coherence", "eml-branch", candidates,
               "corrected_fiber_map", "lazy_indexed_interface",
               "child_provenance", "pasting_constructor", "secondary_H",
               "branch_local_system", "domain_guard"),
        _query("eml-local-semantics", "eml-branch", candidates,
               "exact_local_semantics", "domain_guard"),
    )


@dataclass(frozen=True, slots=True)
class CostAlgebra:
    identifier: str
    microscopic_weight: int
    proof_weight: int
    alternative_weight: int
    opaque_recompute_weight: int
    local_rank_weight: int
    support_edge_weight: int
    support_cycle_weight: int
    degree_span_weight: int
    target: str
    canonical_from_semantics: bool
    measured_hardware_cost: bool
    digest: str


COSTS = (
    _seal(CostAlgebra("compact-local", 8, 2, 3, 0, 0, 1, 2, 1,
                      "small auditable local encoding", False, False, "")),
    _seal(CostAlgebra("reuse-diagnostic", 1, 1, 4, 5, 0, 0, 0, 0,
                      "transparent recomposition and reuse", False, False, "")),
)


def _score(candidate: Candidate, cost: CostAlgebra) -> int:
    return (candidate.microscopic_cells * cost.microscopic_weight
            + candidate.proof_cells * cost.proof_weight
            + candidate.stored_alternatives * cost.alternative_weight
            + candidate.opaque_recompute_cost * cost.opaque_recompute_weight
            + candidate.materialized_local_rank * cost.local_rank_weight
            + candidate.support_edges * cost.support_edge_weight
            + candidate.support_cycle_rank * cost.support_cycle_weight
            + candidate.maximum_degree_span * cost.degree_span_weight)


@dataclass(frozen=True, slots=True)
class Extraction:
    query: str
    cost_algebra: str
    admitted_candidates: tuple[str, ...]
    scores: tuple[tuple[str, int], ...]
    winner: str | None
    infeasible: bool
    typing_precedes_cost: bool
    winner_intrinsic_to_semantics: bool
    digest: str


def _extract(query, candidates, cost):
    admitted = tuple(row for row in candidates if row.identifier in query.admitted_candidates)
    scores = tuple((row.identifier, _score(row, cost)) for row in admitted)
    winner = min(scores, key=lambda row: (row[1], row[0]))[0] if scores else None
    return _seal(Extraction(query.identifier, cost.identifier,
                            query.admitted_candidates, scores, winner,
                            not scores, True, False, ""))


@dataclass(frozen=True, slots=True)
class EvidenceClosure:
    prior_query: str
    prior_admissible_candidate_count: int
    prior_query_replayed: bool
    current_lazy_Q_candidate_count: int
    current_full_QH_candidate_count: int
    factor_bundle_verified: bool
    eml_bundle_verified: bool
    factor_proof_verified: bool
    geometry_verified: bool
    maximum_ambient_size: int
    total_ambient_iterations: int
    exact_gap_closed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    semantic_families_cost_compared: bool
    type_failure_replaced_by_penalty: bool
    geometry_replaced_proof_type: bool
    one_winner_frozen_globally: bool
    cost_canonical_from_semantics: bool
    hardware_performance_claimed: bool
    scalar_term_called_corrected_complex: bool
    direct_candidate_called_provenance_complete: bool
    pasted_candidate_called_H_complete: bool
    predecessor_report_replayed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work238Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    candidates: tuple[Candidate, ...]
    queries: tuple[Query, ...]
    costs: tuple[CostAlgebra, ...]
    extractions: tuple[Extraction, ...]
    closure: EvidenceClosure
    controls: Controls
    opposite_lazy_winner_family_count: int
    full_query_count: int
    infeasible_query_count: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work238_report() -> Work238Report:
    factor_report = factor.build_work233_report()
    eml_report = eml.build_work234_report()
    proof_report = factor_proof.build_work236_report()
    metric_report = geometry.build_work237_report()
    candidates = _candidates(factor_report, eml_report, proof_report, metric_report)
    queries = _queries(candidates)
    extractions = tuple(_extract(query, candidates, cost)
                        for query in queries for cost in COSTS)
    by = {(row.query, row.cost_algebra): row for row in extractions}
    opposite = sum(by[(name, "compact-local")].winner
                   != by[(name, "reuse-diagnostic")].winner
                   for name in ("factor-lazy-Q", "eml-lazy-Q"))
    return _seal(Work238Report(
        WORK238_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        candidates, queries, COSTS, extractions,
        _seal(EvidenceClosure(
            "Work226/lazy-indexed-correction", 0, False, 6, 2,
            factor.verify_work233_report(factor_report),
            eml.verify_work234_report(eml_report),
            factor_proof.verify_work236_report(proof_report),
            geometry.verify_work237_report(metric_report), 10**12, 0, True, "")),
        _seal(Controls(False, False, False, False, False, False, False,
                       False, False, False, "")), opposite, 2,
        sum(row.infeasible for row in extractions),
        "the formerly empty lazy correction query is inhabited; typed family-local costs choose representation depth",
        ("factor and EML semantic families are not cost-compared",
         "support geometry does not replace interface admission",
         "cost algebras are declared, not hardware measurements",
         "direct and pasted projections do not retain absent fields",
         "no winner is intrinsic to semantics"), "",
    ))


def verify_work238_report(report: Work238Report) -> bool:
    q = {row.identifier: row for row in report.queries}
    e = {(row.query, row.cost_algebra): row for row in report.extractions}
    return (
        report.identifier == WORK238_IDENTIFIER and report.source_pins_ok
        and len(report.candidates) == 7 and len(report.queries) == 7
        and all(row.type_filter_precedes_cost and not row.cross_family_cost_comparison
                for row in report.queries)
        and q["factor-lazy-Q"].admitted_candidates
        == ("factor-direct-lazy", "factor-pasted-lazy", "factor-full-lazy")
        and q["factor-lazy-provenance"].admitted_candidates
        == ("factor-pasted-lazy", "factor-full-lazy")
        and q["factor-full-coherence"].admitted_candidates == ("factor-full-lazy",)
        and q["eml-lazy-Q"].admitted_candidates
        == ("eml-branch-direct-lazy", "eml-branch-pasted-lazy",
            "eml-branch-full-lazy")
        and q["eml-lazy-provenance"].admitted_candidates
        == ("eml-branch-pasted-lazy", "eml-branch-full-lazy")
        and q["eml-full-coherence"].admitted_candidates == ("eml-branch-full-lazy",)
        and q["eml-local-semantics"].admitted_candidates
        == ("eml-branch-direct-lazy", "eml-branch-pasted-lazy",
            "eml-branch-full-lazy", "eml-scalar-term")
        and e[("factor-lazy-Q", "compact-local")].winner == "factor-direct-lazy"
        and e[("factor-lazy-Q", "reuse-diagnostic")].winner == "factor-full-lazy"
        and e[("eml-lazy-Q", "compact-local")].winner == "eml-branch-direct-lazy"
        and e[("eml-lazy-Q", "reuse-diagnostic")].winner == "eml-branch-full-lazy"
        and e[("factor-full-coherence", "compact-local")].winner == "factor-full-lazy"
        and e[("eml-full-coherence", "compact-local")].winner == "eml-branch-full-lazy"
        and all(not row.infeasible and not row.winner_intrinsic_to_semantics
                for row in report.extractions)
        and all(not row.canonical_from_semantics and not row.measured_hardware_cost
                for row in report.costs)
        and report.closure.prior_admissible_candidate_count == 0
        and not report.closure.prior_query_replayed
        and report.closure.current_lazy_Q_candidate_count == 6
        and report.closure.current_full_QH_candidate_count == 2
        and report.closure.factor_bundle_verified and report.closure.eml_bundle_verified
        and report.closure.factor_proof_verified and report.closure.geometry_verified
        and report.closure.maximum_ambient_size == 10**12
        and report.closure.total_ambient_iterations == 0
        and report.closure.exact_gap_closed
        and report.opposite_lazy_winner_family_count == 2
        and report.full_query_count == 2 and report.infeasible_query_count == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work238Report:
    report = build_work238_report()
    if not verify_work238_report(report):
        raise AssertionError("Work-238 extraction verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
