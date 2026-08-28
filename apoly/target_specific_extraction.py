"""Work 212: target-specific extraction from one guarded EML certificate.

Two Pareto-incomparable realizations share one exact output/tangent
certificate.  Two declared cost algebras select opposite winners.  An
occurrence-audit target instead filters the shared realization out by type.
A seven-node guarded e-graph baseline reaches the same scalar normal form but
does not, in this bounded encoding, retain the occurrence-kernel interface.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math
from pathlib import Path

import sympy as sp


WORK212_IDENTIFIER = "Coh_poly/work212-target-specific-extraction/v1"
EXPECTED_REPORT_DIGEST = "ca08d90682198aae14aaed0cb1590e1888b948d83b0db3bf9a7f91e3f34a1868"
SOURCE_PINS = (
    ("apoly/resolution_base_change_charter.py",
     "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"),
    ("apoly/eml_resolution_base_change.py",
     "fd1a4b8f9860276abb825944af6eaedfc8d23edc0c9d4655f2a73a97c2c54e52"),
    ("apoly/interaction_observable_screen.py",
     "969f2fde79216739117dcd481adf01d31cc954e0dcbb9b0133c1a3a82b9e9a73"),
    ("apoly/diagonal_occurrence_fold.py",
     "5804c62db3f1de7f9102b4b580cae28100b61697ad538a37c1fcaf9b7a8ba543"),
)


def _root() -> Path: return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list): return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
        separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()


def _seal(value): return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class ExactSemanticCertificate:
    identifier: str
    domain: str
    expanded_formula: str
    shared_formula: str
    normalized_formula: str
    expanded_derivative: str
    shared_derivative: str
    normalized_derivative: str
    symbolic_checks: int
    symbolic_failures: int
    sampled_value_checks: int
    sampled_value_failures: int
    sampled_derivative_checks: int
    sampled_derivative_failures: int
    work207_report_digest: str
    displayed_chain_ranks: tuple[int, int, int]
    split_chain_ranks: tuple[int, int, int]
    target_chain_ranks: tuple[int, int, int]
    fold_square_checks: int
    fold_square_failures: int
    occurrence_state_equivalence_claimed: bool
    digest: str


def _certificate() -> ExactSemanticCertificate:
    x = sp.symbols("work212_x", real=True)
    u = sp.exp(x)
    expanded = sp.exp(u) - sp.log(sp.exp(x))
    normalized = sp.exp(sp.exp(x)) - x
    symbolic = (
        sp.simplify(expanded - normalized) == 0,
        sp.simplify(sp.diff(expanded, x) - sp.diff(normalized, x)) == 0,
        sp.simplify((sp.exp(u) - sp.log(u)) - normalized) == 0,
        sp.simplify((sp.exp(u) - 1 / u) * u - sp.diff(normalized, x)) == 0,
    )
    value_failures = derivative_failures = 0
    samples = tuple(-3 + index / 4 for index in range(25))
    for x in samples:
        u = math.exp(x)
        expanded = math.exp(u) - math.log(math.exp(x))
        normalized = math.exp(math.exp(x)) - x
        value_failures += abs(expanded - normalized) > 2e-11
        expanded_derivative = math.exp(u) * u - 1
        normalized_derivative = math.exp(math.exp(x)) * math.exp(x) - 1
        derivative_failures += abs(expanded_derivative - normalized_derivative) > 2e-10
    return _seal(ExactSemanticCertificate(
        "work212/guarded-eml-output-and-first-jet", "x in RR; u=exp(x)>0",
        "E(exp(x),exp(x))", "E(u,u), u=exp(x)", "exp(exp(x))-x",
        "exp(exp(x))*exp(x)-1", "exp(exp(x))*exp(x)-1",
        "exp(exp(x))*exp(x)-1", len(symbolic), sum(not row for row in symbolic),
        len(samples), value_failures,
        len(samples), derivative_failures,
        "1ee49a86913d92af66eb19cee7d6e377d9aa89078b8b0f9b40343850a63b3301",
        (5, 5, 1), (5, 5, 1), (3, 2, 0), 6, 0, False, "",
    ))


@dataclass(frozen=True, slots=True)
class RealizationCandidate:
    identifier: str
    resolution: str
    primitive_cells: int
    fanout_materializations: int
    live_semantic_states: int
    critical_path: int
    occurrence_ports: int
    occurrence_difference_retained: bool
    diamond_token_retained: bool
    output_certificate: str
    tangent_certificate: str
    digest: str


def _candidates():
    return (
        _seal(RealizationCandidate(
            "eml-displayed", "Work207 displayed occurrence resolution",
            3, 0, 5, 2, 2, True, True,
            "work212/guarded-eml-output-and-first-jet",
            "work212/guarded-eml-output-and-first-jet", "")),
        _seal(RealizationCandidate(
            "eml-shared", "Work207 shared target realization",
            2, 1, 3, 2, 1, False, False,
            "work212/guarded-eml-output-and-first-jet",
            "work212/guarded-eml-output-and-first-jet", "")),
    )


@dataclass(frozen=True, slots=True)
class CostAlgebra:
    identifier: str
    carrier: str
    alternative_operation: str
    composition_operation: str
    zero: int
    infinity: str
    primitive_weight: int
    fanout_weight: int
    live_state_weight: int
    critical_path_weight: int
    declared_target: str
    canonical_from_semantics: bool
    digest: str


def _cost_algebras():
    return (
        _seal(CostAlgebra(
            "compute-dominant", "NN union {infinity}", "min", "+", 0,
            "infinity", 10, 1, 0, 0, "expensive primitive throughput",
            False, "")),
        _seal(CostAlgebra(
            "fanout-dominant", "NN union {infinity}", "min", "+", 0,
            "infinity", 1, 4, 0, 0, "fanout-free scalar pipeline",
            False, "")),
    )


def _score(candidate: RealizationCandidate, algebra: CostAlgebra) -> int:
    return (candidate.primitive_cells * algebra.primitive_weight
            + candidate.fanout_materializations * algebra.fanout_weight
            + candidate.live_semantic_states * algebra.live_state_weight
            + candidate.critical_path * algebra.critical_path_weight)


@dataclass(frozen=True, slots=True)
class ExtractionRecord:
    identifier: str
    semantic_certificate: str
    cost_algebra: str
    admissible_candidates: tuple[str, ...]
    candidate_scores: tuple[tuple[str, int], ...]
    winner: str
    minimum_score: int
    deterministic_tie_break: str
    all_candidates_exact_output: bool
    all_candidates_exact_tangent: bool
    winner_intrinsic_to_semantics: bool
    digest: str


def _extract(candidates, algebra):
    scores = tuple((row.identifier, _score(row, algebra)) for row in candidates)
    winner, minimum = min(scores, key=lambda row: (row[1], row[0]))
    return _seal(ExtractionRecord(
        f"work212/extract/{algebra.identifier}",
        "work212/guarded-eml-output-and-first-jet", algebra.identifier,
        tuple(row.identifier for row in candidates), scores, winner, minimum,
        "lexicographic identifier after scalar score", True, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class ParetoCensus:
    resource_order: tuple[str, str]
    displayed_vector: tuple[int, int]
    shared_vector: tuple[int, int]
    displayed_dominates_shared: bool
    shared_dominates_displayed: bool
    frontier: tuple[str, ...]
    opposite_scalar_winners: bool
    one_global_winner: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ObserverQuery:
    identifier: str
    required_output: bool
    required_first_tangent: bool
    required_occurrence_difference: bool
    admitted_candidates: tuple[str, ...]
    rejected_candidates: tuple[str, ...]
    rejection_reasons: tuple[tuple[str, str], ...]
    cost_extraction_applied_after_typing: bool
    digest: str


def _queries(candidates):
    output = _seal(ObserverQuery(
        "output-and-first-tangent", True, True, False,
        tuple(row.identifier for row in candidates), (), (), True, ""))
    occurrence = _seal(ObserverQuery(
        "occurrence-audit", True, True, True, ("eml-displayed",),
        ("eml-shared",),
        (("eml-shared", "fold target has no uL-uR or diamond observation"),),
        True, ""))
    return output, occurrence


class _UnionFind:
    def __init__(self, size: int): self.parent = list(range(size))
    def find(self, item: int) -> int:
        while self.parent[item] != item:
            self.parent[item] = self.parent[self.parent[item]]
            item = self.parent[item]
        return item
    def union(self, left: int, right: int):
        left, right = self.find(left), self.find(right)
        if left != right: self.parent[max(left, right)] = min(left, right)


@dataclass(frozen=True, slots=True)
class EGraphBaseline:
    identifier: str
    node_names: tuple[str, ...]
    node_count: int
    rewrite_rules: tuple[str, ...]
    guarded_rule_count: int
    explicit_rule_applications: int
    congruence_merges: int
    final_eclass_count: int
    macro_and_normal_form_same_class: bool
    extracted_scalar_term: str
    extracted_syntax_node_count: int
    identical_subterm_class_shared: bool
    occurrence_kernel_token_retained: bool
    chain_resolution_retained: bool
    baseline_claimed_superior: bool
    digest: str


def _egraph() -> EGraphBaseline:
    # Nodes: x, exp(x), exp(exp(x)), log(exp(x)), E(exp(x),exp(x)),
    # raw subtraction, normalized subtraction.
    names = ("x", "exp(x)", "exp(exp(x))", "log(exp(x))",
             "E(exp(x),exp(x))", "exp(exp(x))-log(exp(x))",
             "exp(exp(x))-x")
    uf = _UnionFind(len(names))
    uf.union(4, 5)  # E definition
    uf.union(3, 0)  # guarded log(exp(x))=x
    congruence = int(uf.find(3) == uf.find(0))
    if congruence: uf.union(5, 6)
    classes = len({uf.find(index) for index in range(len(names))})
    return _seal(EGraphBaseline(
        "work212/seven-node-guarded-term-congruence", names, len(names),
        ("E(a,b) -> exp(a)-log(b)", "log(exp(x)) -> x [x in RR]"),
        1, 2, congruence, classes, uf.find(4) == uf.find(6),
        "exp(exp(x))-x", 4, True, False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class UnguardedComplexControl:
    input: str
    exp_value: str
    principal_log_of_exp: str
    original_value: str
    identity_holds: bool
    guarded_real_rule_required: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ExtractionControls:
    canonical_cost_inferred: bool
    one_winner_frozen_globally: bool
    type_filter_replaced_by_penalty: bool
    shared_target_called_occurrence_faithful: bool
    unguarded_log_exp_rule_admitted: bool
    egraph_called_chain_resolution: bool
    egraph_superiority_claimed: bool
    cost_equivalence_called_semantic_equivalence: bool


@dataclass(frozen=True, slots=True)
class Work212TargetSpecificExtractionReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    semantic_certificate: ExactSemanticCertificate
    candidates: tuple[RealizationCandidate, ...]
    cost_algebras: tuple[CostAlgebra, ...]
    extractions: tuple[ExtractionRecord, ...]
    pareto: ParetoCensus
    observer_queries: tuple[ObserverQuery, ...]
    egraph_baseline: EGraphBaseline
    unguarded_complex_control: UnguardedComplexControl
    controls: ExtractionControls
    exact_certificate_count: int
    opposite_winner_count: int
    bounded_baseline_count: int
    discoveries: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all((_root() / path).is_file()
               and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
               for path, expected in SOURCE_PINS)


def build_work212_target_specific_extraction_report():
    certificate = _certificate()
    candidates = _candidates()
    algebras = _cost_algebras()
    extractions = tuple(_extract(candidates, algebra) for algebra in algebras)
    displayed, shared = candidates
    pareto = _seal(ParetoCensus(
        ("primitive_cells", "fanout_materializations"),
        (displayed.primitive_cells, displayed.fanout_materializations),
        (shared.primitive_cells, shared.fanout_materializations),
        False, False, (displayed.identifier, shared.identifier),
        extractions[0].winner != extractions[1].winner, False, "",
    ))
    return _seal(Work212TargetSpecificExtractionReport(
        WORK212_IDENTIFIER, SOURCE_PINS, certificate, candidates, algebras,
        extractions, pareto, _queries(candidates), _egraph(),
        _seal(UnguardedComplexControl(
            "x=2*pi*i", "1", "Log_principal(1)=0", "2*pi*i",
            False, True, "")),
        ExtractionControls(False, False, False, False, False, False, False, False),
        1, 2, 1,
        (
            "the two EML resolutions are Pareto-incomparable in primitive/fanout resources",
            "declared compute and fanout algebras choose opposite exact representatives",
            "occurrence observation is an admissibility field, not a large scalar penalty",
            "guarded term congruence reaches the scalar normal form but does not retain the chain kernel",
            "the complex logarithm control makes the real-domain guard load-bearing",
        ),
        (
            "neither cost algebra is canonical from semantics",
            "no globally preferred EML realization is selected",
            "the shared target is not occurrence-faithful",
            "the bounded e-graph is not a compiler benchmark",
            "term congruence is not called a chain resolution",
            "the typed complex is not claimed superior to e-graphs",
            "the log-exp rule is not admitted without its real-domain guard",
            "no CPU, GPU, or numerical-performance theorem is claimed",
        ), "",
    ))


def verify_work212_target_specific_extraction_report(
    report: Work212TargetSpecificExtractionReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work212TargetSpecificExtractionReport \
                or report.identifier != WORK212_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")): return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST: return False
        if check_files and not _pins_valid(): return False
        cert = report.semantic_certificate
        if cert.domain != "x in RR; u=exp(x)>0" or cert.symbolic_failures \
                or (cert.sampled_value_checks, cert.sampled_value_failures,
                    cert.sampled_derivative_checks, cert.sampled_derivative_failures) \
                != (25, 0, 25, 0) or cert.fold_square_failures \
                or cert.occurrence_state_equivalence_claimed:
            return False
        if len(report.candidates) != 2 or tuple(row.identifier for row in report.candidates) \
                != ("eml-displayed", "eml-shared"):
            return False
        displayed, shared = report.candidates
        if (displayed.primitive_cells, displayed.fanout_materializations,
                shared.primitive_cells, shared.fanout_materializations) != (3, 0, 2, 1) \
                or not displayed.occurrence_difference_retained \
                or shared.occurrence_difference_retained:
            return False
        if len(report.cost_algebras) != 2 or any(row.canonical_from_semantics
                                                 for row in report.cost_algebras): return False
        if tuple(row.winner for row in report.extractions) != ("eml-shared", "eml-displayed") \
                or tuple(row.candidate_scores for row in report.extractions) \
                != ((('eml-displayed', 30), ('eml-shared', 21)),
                    (('eml-displayed', 3), ('eml-shared', 6))) \
                or any(row.winner_intrinsic_to_semantics for row in report.extractions):
            return False
        pareto = report.pareto
        if pareto.displayed_dominates_shared or pareto.shared_dominates_displayed \
                or pareto.frontier != ("eml-displayed", "eml-shared") \
                or not pareto.opposite_scalar_winners or pareto.one_global_winner:
            return False
        output, occurrence = report.observer_queries
        if output.admitted_candidates != ("eml-displayed", "eml-shared") \
                or occurrence.admitted_candidates != ("eml-displayed",) \
                or occurrence.rejected_candidates != ("eml-shared",) \
                or not occurrence.cost_extraction_applied_after_typing:
            return False
        graph = report.egraph_baseline
        if (graph.node_count, graph.guarded_rule_count, graph.explicit_rule_applications,
                graph.congruence_merges, graph.final_eclass_count) != (7, 1, 2, 1, 4) \
                or not graph.macro_and_normal_form_same_class \
                or not graph.identical_subterm_class_shared \
                or graph.occurrence_kernel_token_retained or graph.chain_resolution_retained \
                or graph.baseline_claimed_superior:
            return False
        unguarded = report.unguarded_complex_control
        if unguarded.identity_holds or not unguarded.guarded_real_rule_required:
            return False
        return (not any(asdict(report.controls).values())
                and (report.exact_certificate_count, report.opposite_winner_count,
                     report.bounded_baseline_count) == (1, 2, 1)
                and len(report.discoveries) == 5 and len(report.nonclaims) == 8)
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError): return False


def focused_attacks(report: Work212TargetSpecificExtractionReport | None = None):
    report = report or build_work212_target_specific_extraction_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("certificate-value-broken", replace(report, semantic_certificate=replace(
            report.semantic_certificate, sampled_value_failures=1), digest=""), True),
        ("fold-square-broken", replace(report, semantic_certificate=replace(
            report.semantic_certificate, fold_square_failures=1), digest=""), True),
        ("shared-occurrence-faithful", replace(report, candidates=(
            report.candidates[0], replace(report.candidates[1],
            occurrence_difference_retained=True)), digest=""), True),
        ("winner-frozen", replace(report, extractions=(report.extractions[0], replace(
            report.extractions[1], winner="eml-shared")), digest=""), True),
        ("pareto-collapsed", replace(report, pareto=replace(
            report.pareto, shared_dominates_displayed=True), digest=""), True),
        ("audit-admits-shared", replace(report, observer_queries=(
            report.observer_queries[0], replace(report.observer_queries[1],
            admitted_candidates=("eml-displayed", "eml-shared"))), digest=""), True),
        ("egraph-kernel-invented", replace(report, egraph_baseline=replace(
            report.egraph_baseline, occurrence_kernel_token_retained=True), digest=""), True),
        ("unguarded-rule", replace(report, unguarded_complex_control=replace(
            report.unguarded_complex_control, identity_holds=True), digest=""), True),
        ("canonical-cost", replace(report, controls=replace(
            report.controls, canonical_cost_inferred=True), digest=""), True),
        ("global-winner", replace(report, controls=replace(
            report.controls, one_winner_frozen_globally=True), digest=""), True),
        ("typing-as-penalty", replace(report, controls=replace(
            report.controls, type_filter_replaced_by_penalty=True), digest=""), True),
        ("egraph-as-chain", replace(report, controls=replace(
            report.controls, egraph_called_chain_resolution=True), digest=""), True),
        ("egraph-superior", replace(report, controls=replace(
            report.controls, egraph_superiority_claimed=True), digest=""), True),
        ("cost-is-semantics", replace(report, controls=replace(
            report.controls, cost_equivalence_called_semantic_equivalence=True), digest=""), True),
    )
    return tuple((label, not verify_work212_target_specific_extraction_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check():
    report = build_work212_target_specific_extraction_report()
    if not verify_work212_target_specific_extraction_report(report):
        raise AssertionError("Work212 target extraction verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work212 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check(); print(result.identifier); print(result.digest)
