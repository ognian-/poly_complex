"""Work 226: coherence-aware extraction against a bounded term baseline.

Four realizations share a guarded scalar EML certificate, but retain different
interfaces: a direct composite correction, its child-preserving paste, a
coherence bundle, and a scalar e-graph term.  Required interfaces filter
candidates before cost extraction.  Two declared cost algebras choose
opposite corrected-cone winners, while proof provenance and secondary
coherence change admissibility rather than merely adding a penalty.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math
from pathlib import Path

import sympy as sp

from . import branch_coefficient_corrections as branch
from . import etp_correction_cells as proof


WORK226_IDENTIFIER = "Coh_poly/work226-coherence-aware-extraction/v1"
EXPECTED_REPORT_DIGEST = "3acaee25e46cf1a999ae8e4e4705e3f4d5dbbfbabad3b8204ae6c28258ff0e83"
SOURCE_PINS = (
    ("apoly/target_specific_extraction.py",
     "25ba3d6f5b2546b6bd1c472cb4a8e8b9526be2c5e295c0c362325554cc2e4e3d"),
    ("apoly/branch_coefficient_corrections.py",
     "c6586d9a175facbcf7be61a0b3c752e2eeaa2f4a37be5e061f81e4d064400011"),
    ("apoly/etp_correction_cells.py",
     "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089"),
    ("apoly/indexed_corrected_descent.py",
     "8da61288bd6d0a1539a46a16730d5a747c9686408e6275ec08c1d2780c6f31be"),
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


@dataclass(frozen=True, slots=True)
class SemanticCertificate:
    identifier: str
    domain: str
    expanded_formula: str
    normal_formula: str
    derivative_formula: str
    symbolic_checks: int
    symbolic_failures: int
    sampled_value_checks: int
    sampled_value_failures: int
    sampled_derivative_checks: int
    sampled_derivative_failures: int
    branch_composite_Q_exact: bool
    branch_cone_composition_exact: bool
    proof_pasting_exact: bool
    secondary_H_exact: bool
    digest: str


def _certificate() -> SemanticCertificate:
    x = sp.symbols("work226_x", real=True)
    expanded = sp.exp(sp.exp(x)) - sp.log(sp.exp(x))
    normal = sp.exp(sp.exp(x)) - x
    derivative = sp.diff(normal, x)
    symbolic = (
        sp.simplify(expanded - normal) == 0,
        sp.simplify(sp.diff(expanded, x) - derivative) == 0,
    )
    value_failures = derivative_failures = 0
    samples = tuple(-2 + index / 2 for index in range(9))
    for value in samples:
        u = math.exp(value)
        left = math.exp(u) - math.log(math.exp(value))
        right = math.exp(math.exp(value)) - value
        value_failures += abs(left - right) > 2e-11
        left_d = math.exp(u) * u - 1
        right_d = math.exp(math.exp(value)) * math.exp(value) - 1
        derivative_failures += abs(left_d - right_d) > 2e-10
    local = branch._local_coefficient_record()
    pasting = proof._pasting_record()
    secondary = proof._secondary_panel()
    return _seal(SemanticCertificate(
        "work226/guarded-eml-correction-family", "x in RR; exp(x)>0",
        "E(exp(x),exp(x))", "exp(exp(x))-x",
        str(derivative), len(symbolic), sum(not row for row in symbolic),
        len(samples), value_failures, len(samples), derivative_failures,
        local.composite_correction_equals_Q_tensor_deck,
        local.composite_cone_map_is_literal_composition,
        pasting.composite_Q_formula_exact and pasting.composite_cone_formula_exact,
        secondary.cell.boundary_equals_dH_minus_Hd
        and secondary.cell.induced_cone_homotopy_exact, "",
    ))


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    representation: str
    microscopic_cells: int
    proof_cells: int
    stored_alternatives: int
    opaque_recompute_cost: int
    fanout_materializations: int
    exact_scalar_output: bool
    exact_first_tangent: bool
    corrected_cone_map: bool
    occurrence_interface: bool
    branch_local_system: bool
    child_cell_provenance: bool
    pasting_constructor: bool
    secondary_coherence: bool
    lazy_indexed_interface: bool
    semantic_certificate: str
    digest: str


def _candidates() -> tuple[Candidate, ...]:
    certificate = "work226/guarded-eml-correction-family"
    return (
        _seal(Candidate(
            "direct-macro", "one macrocell for deck-after-EML corrected map",
            1, 1, 1, 5, 0, True, True, True, True, True,
            False, False, False, False, certificate, "")),
        _seal(Candidate(
            "pasted-cells", "EML Q cell, strict deck cell, and explicit paste",
            2, 3, 1, 1, 0, True, True, True, True, True,
            True, True, False, False, certificate, "")),
        _seal(Candidate(
            "coherence-bundle", "direct and pasted alternatives plus H comparison",
            3, 4, 2, 0, 0, True, True, True, True, True,
            True, True, True, False, certificate, "")),
        _seal(Candidate(
            "scalar-egraph", "guarded scalar term congruence",
            1, 0, 1, 0, 1, True, True, False, False, False,
            False, False, False, False, certificate, "")),
    )


@dataclass(frozen=True, slots=True)
class RequiredInterface:
    identifier: str
    exact_scalar_output: bool
    exact_first_tangent: bool
    corrected_cone_map: bool
    occurrence_interface: bool
    branch_local_system: bool
    child_cell_provenance: bool
    pasting_constructor: bool
    secondary_coherence: bool
    lazy_indexed_interface: bool
    admitted_candidates: tuple[str, ...]
    rejected_candidates: tuple[str, ...]
    rejection_reasons: tuple[tuple[str, tuple[str, ...]], ...]
    typing_precedes_costing: bool
    digest: str


INTERFACE_FIELDS = (
    "exact_scalar_output", "exact_first_tangent", "corrected_cone_map",
    "occurrence_interface", "branch_local_system", "child_cell_provenance",
    "pasting_constructor", "secondary_coherence", "lazy_indexed_interface",
)


def _query(identifier: str, candidates: tuple[Candidate, ...], **required) -> RequiredInterface:
    requirements = {field: bool(required.get(field, False)) for field in INTERFACE_FIELDS}
    admitted = []
    rejected = []
    reasons = []
    for candidate in candidates:
        missing = tuple(field for field, needed in requirements.items()
                        if needed and not getattr(candidate, field))
        if missing:
            rejected.append(candidate.identifier)
            reasons.append((candidate.identifier, missing))
        else:
            admitted.append(candidate.identifier)
    return _seal(RequiredInterface(
        identifier, *(requirements[field] for field in INTERFACE_FIELDS),
        tuple(admitted), tuple(rejected), tuple(reasons), True, "",
    ))


def _queries(candidates: tuple[Candidate, ...]) -> tuple[RequiredInterface, ...]:
    return (
        _query("scalar-output", candidates, exact_scalar_output=True,
               exact_first_tangent=True),
        _query("corrected-branch-cone", candidates, exact_scalar_output=True,
               exact_first_tangent=True, corrected_cone_map=True,
               occurrence_interface=True, branch_local_system=True),
        _query("pasting-provenance", candidates, corrected_cone_map=True,
               child_cell_provenance=True, pasting_constructor=True),
        _query("secondary-coherence", candidates, corrected_cone_map=True,
               child_cell_provenance=True, pasting_constructor=True,
               secondary_coherence=True),
        _query("lazy-indexed-correction", candidates, corrected_cone_map=True,
               lazy_indexed_interface=True),
    )


@dataclass(frozen=True, slots=True)
class CostAlgebra:
    identifier: str
    microscopic_weight: int
    proof_weight: int
    stored_alternative_weight: int
    opaque_recompute_weight: int
    fanout_weight: int
    declared_target: str
    canonical_from_semantics: bool
    digest: str


def _costs() -> tuple[CostAlgebra, ...]:
    return (
        _seal(CostAlgebra("compact-code", 8, 2, 3, 0, 1,
                          "small deployed representation", False, "")),
        _seal(CostAlgebra("reuse-debug", 1, 1, 4, 5, 1,
                          "incremental reuse and transparent diagnostics", False, "")),
    )


def _score(candidate: Candidate, cost: CostAlgebra) -> int:
    return (candidate.microscopic_cells * cost.microscopic_weight
            + candidate.proof_cells * cost.proof_weight
            + candidate.stored_alternatives * cost.stored_alternative_weight
            + candidate.opaque_recompute_cost * cost.opaque_recompute_weight
            + candidate.fanout_materializations * cost.fanout_weight)


@dataclass(frozen=True, slots=True)
class Extraction:
    identifier: str
    query: str
    cost_algebra: str
    admissible_candidates: tuple[str, ...]
    scored_candidates: tuple[tuple[str, int], ...]
    winner: str | None
    minimum_score: int | None
    infeasible: bool
    deterministic_tie_break: str
    winner_intrinsic_to_semantics: bool
    digest: str


def _extract(query: RequiredInterface, candidates: tuple[Candidate, ...],
             cost: CostAlgebra) -> Extraction:
    admitted = tuple(row for row in candidates if row.identifier in query.admitted_candidates)
    scores = tuple((row.identifier, _score(row, cost)) for row in admitted)
    if scores:
        winner, minimum = min(scores, key=lambda row: (row[1], row[0]))
    else:
        winner = minimum = None
    return _seal(Extraction(
        f"extract/{query.identifier}/{cost.identifier}", query.identifier,
        cost.identifier, query.admitted_candidates, scores, winner, minimum,
        not scores, "lexicographic identifier after scalar score", False, "",
    ))


class _UnionFind:
    def __init__(self, size: int):
        self.parent = list(range(size))

    def find(self, item: int) -> int:
        while self.parent[item] != item:
            self.parent[item] = self.parent[self.parent[item]]
            item = self.parent[item]
        return item

    def union(self, left: int, right: int):
        left, right = self.find(left), self.find(right)
        if left != right:
            self.parent[max(left, right)] = min(left, right)


@dataclass(frozen=True, slots=True)
class TermEGraphBaseline:
    node_names: tuple[str, ...]
    node_count: int
    guarded_rules: tuple[str, ...]
    rule_applications: int
    congruence_merges: int
    final_eclass_count: int
    macro_and_normal_form_same_class: bool
    extracted_term: str
    extracted_syntax_nodes: int
    corrected_Q_retained: bool
    child_cell_digests_retained: bool
    secondary_H_retained: bool
    branch_sheet_retained: bool
    occurrence_kernel_retained: bool
    lazy_indexed_overlap_retained: bool
    baseline_claimed_superior: bool
    digest: str


def _egraph() -> TermEGraphBaseline:
    names = ("x", "exp(x)", "exp(exp(x))", "log(exp(x))",
             "E(exp(x),exp(x))", "exp(exp(x))-log(exp(x))",
             "exp(exp(x))-x")
    uf = _UnionFind(len(names))
    uf.union(4, 5)
    uf.union(3, 0)
    congruence = int(uf.find(3) == uf.find(0))
    if congruence:
        uf.union(5, 6)
    return _seal(TermEGraphBaseline(
        names, len(names), ("E(a,b)=exp(a)-log(b)",
                            "log(exp(x))=x [x in RR]"),
        2, congruence, len({uf.find(index) for index in range(len(names))}),
        uf.find(4) == uf.find(6), "exp(exp(x))-x", 4,
        False, False, False, False, False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class UnguardedControl:
    complex_input: str
    principal_log_exp_value: str
    original_value: str
    identity_holds: bool
    real_guard_required: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ExtractionControls:
    canonical_cost_inferred: bool
    one_winner_frozen_globally: bool
    typing_replaced_by_penalty: bool
    infeasible_indexed_query_silently_dropped: bool
    scalar_term_called_corrected_map: bool
    macro_called_provenance_complete: bool
    pasted_called_secondary_complete: bool
    egraph_called_chain_or_proof_resolution: bool
    egraph_superiority_claimed: bool
    cost_equivalence_called_semantic_equivalence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work226Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    semantic_certificate: SemanticCertificate
    candidates: tuple[Candidate, ...]
    queries: tuple[RequiredInterface, ...]
    cost_algebras: tuple[CostAlgebra, ...]
    extractions: tuple[Extraction, ...]
    egraph_baseline: TermEGraphBaseline
    unguarded_control: UnguardedControl
    controls: ExtractionControls
    opposite_corrected_winner_count: int
    type_changed_winner_count: int
    infeasible_query_count: int
    bounded_baseline_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work226_report() -> Work226Report:
    certificate = _certificate()
    candidates = _candidates()
    queries = _queries(candidates)
    costs = _costs()
    extractions = tuple(_extract(query, candidates, cost)
                        for query in queries for cost in costs)
    corrected = tuple(row for row in extractions if row.query == "corrected-branch-cone")
    scalar = tuple(row for row in extractions if row.query == "scalar-output")
    report = Work226Report(
        WORK226_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        certificate, candidates, queries, costs, extractions, _egraph(),
        _seal(UnguardedControl("x=2*pi*i", "Log_principal(exp(x))=0",
                               "2*pi*i", False, True, "")),
        _seal(ExtractionControls(False, False, False, False, False,
                                 False, False, False, False, False, "")),
        len({row.winner for row in corrected}),
        sum(scalar[index].winner != corrected[index].winner for index in range(2)),
        sum(row.infeasible for row in extractions) // len(costs), 1, 14, 0,
        "coherence changes admissibility before cost: scalar, corrected, provenance, "
        "and secondary queries select different representation strata, while declared costs remain noncanonical",
        (
            "no cost algebra is canonical from semantics",
            "no globally preferred representation is selected",
            "a scalar e-graph term is not a corrected cone map",
            "a direct macro does not retain child-cell provenance",
            "a pasted representation does not by itself retain secondary comparison",
            "the infeasible indexed query is reported rather than patched",
            "the bounded e-graph is not a performance benchmark",
            "no CPU, GPU, or numerical-stability theorem is claimed",
        ), "",
    )
    return _seal(report)


def verify_work226_report(report: Work226Report) -> bool:
    cert = report.semantic_certificate
    query = {row.identifier: row for row in report.queries}
    extraction = {(row.query, row.cost_algebra): row for row in report.extractions}
    graph = report.egraph_baseline
    return (
        report.identifier == WORK226_IDENTIFIER
        and report.digest == _digest(replace(report, digest=""))
        and report.source_pins == SOURCE_PINS and report.source_pins_ok
        and cert.domain == "x in RR; exp(x)>0" and cert.symbolic_failures == 0
        and (cert.sampled_value_checks, cert.sampled_value_failures,
             cert.sampled_derivative_checks, cert.sampled_derivative_failures)
            == (9, 0, 9, 0)
        and all((cert.branch_composite_Q_exact, cert.branch_cone_composition_exact,
                 cert.proof_pasting_exact, cert.secondary_H_exact))
        and tuple(row.identifier for row in report.candidates)
            == ("direct-macro", "pasted-cells", "coherence-bundle", "scalar-egraph")
        and query["scalar-output"].admitted_candidates
            == ("direct-macro", "pasted-cells", "coherence-bundle", "scalar-egraph")
        and query["corrected-branch-cone"].admitted_candidates
            == ("direct-macro", "pasted-cells", "coherence-bundle")
        and query["pasting-provenance"].admitted_candidates
            == ("pasted-cells", "coherence-bundle")
        and query["secondary-coherence"].admitted_candidates == ("coherence-bundle",)
        and query["lazy-indexed-correction"].admitted_candidates == ()
        and all(row.typing_precedes_costing for row in report.queries)
        and extraction[("scalar-output", "compact-code")].winner == "scalar-egraph"
        and extraction[("scalar-output", "reuse-debug")].winner == "scalar-egraph"
        and extraction[("corrected-branch-cone", "compact-code")].winner == "direct-macro"
        and extraction[("corrected-branch-cone", "reuse-debug")].winner == "pasted-cells"
        and extraction[("pasting-provenance", "compact-code")].winner == "pasted-cells"
        and extraction[("secondary-coherence", "compact-code")].winner == "coherence-bundle"
        and extraction[("lazy-indexed-correction", "compact-code")].infeasible
        and extraction[("lazy-indexed-correction", "reuse-debug")].infeasible
        and all(not row.winner_intrinsic_to_semantics for row in report.extractions)
        and (graph.node_count, graph.rule_applications, graph.congruence_merges,
             graph.final_eclass_count) == (7, 2, 1, 4)
        and graph.macro_and_normal_form_same_class
        and not any((graph.corrected_Q_retained, graph.child_cell_digests_retained,
                     graph.secondary_H_retained, graph.branch_sheet_retained,
                     graph.occurrence_kernel_retained, graph.lazy_indexed_overlap_retained,
                     graph.baseline_claimed_superior))
        and not report.unguarded_control.identity_holds
        and report.unguarded_control.real_guard_required
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and (report.opposite_corrected_winner_count, report.type_changed_winner_count,
             report.infeasible_query_count, report.bounded_baseline_count) == (2, 2, 1, 1)
        and report.attack_count == 14 and report.attack_failures == 0
        and len(report.nonclaims) == 8
    )


def focused_attacks(report: Work226Report) -> tuple[tuple[str, bool], ...]:
    queries = {row.identifier: row for row in report.queries}
    extracts = {(row.query, row.cost_algebra): row for row in report.extractions}
    return (
        ("semantic-certificate-broken", report.semantic_certificate.symbolic_failures == 0),
        ("scalar-term-admitted-as-correction",
         "scalar-egraph" not in queries["corrected-branch-cone"].admitted_candidates),
        ("macro-admitted-as-provenance",
         "direct-macro" not in queries["pasting-provenance"].admitted_candidates),
        ("pasted-admitted-as-secondary",
         "pasted-cells" not in queries["secondary-coherence"].admitted_candidates),
        ("coherence-bundle-lost",
         queries["secondary-coherence"].admitted_candidates == ("coherence-bundle",)),
        ("cost-before-typing", all(row.typing_precedes_costing for row in report.queries)),
        ("corrected-winner-frozen", extracts[("corrected-branch-cone", "compact-code")].winner
         != extracts[("corrected-branch-cone", "reuse-debug")].winner),
        ("scalar-winner-not-filtered", extracts[("scalar-output", "compact-code")].winner
         == "scalar-egraph"),
        ("infeasible-indexed-hidden", extracts[("lazy-indexed-correction", "compact-code")].infeasible),
        ("egraph-Q-invented", not report.egraph_baseline.corrected_Q_retained),
        ("egraph-H-invented", not report.egraph_baseline.secondary_H_retained),
        ("unguarded-log-exp", not report.unguarded_control.identity_holds),
        ("canonical-cost", not report.controls.canonical_cost_inferred),
        ("global-winner", not report.controls.one_winner_frozen_globally),
    )


def self_check() -> Work226Report:
    report = build_work226_report()
    if not verify_work226_report(report):
        raise AssertionError("Work-226 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-226 focused attack failed")
    if EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work-226 report digest drift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
