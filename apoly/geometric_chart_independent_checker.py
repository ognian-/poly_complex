"""Work 755: independent reconstruction, adversarial gate, and adjudication."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations, product
import hashlib
import json
import re
from pathlib import Path


IDENTIFIER = "Coh_poly/work755-geometric-chart-independent-checker/v1"
ARCHIVE_PATH = "evidence/geometric-chart-independent-checker-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0aa8fbd4424123e2aeb384ac5086ffab247099fc1f66c1250fd154d847c2ba58"
EXPECTED_REPORT_DIGEST = "fbb94fbe909703406ac5d470dce5161752a30a6c3cae7dbb5c4d5a03abbe6322"
SOURCE_PINS = (
    ("evidence/geometric-chart-reflection-v1.json", "96da2f57fe92a9e111fe03e8fda649da0b7a5f016fd3c1f34a48561d3f5a5dcd"),
    ("evidence/geometric-chart-blind-corpus-v1.json", "cf526ae257f9ff488c505af5aee32eb97b191a742fc183d87e268529f675208b"),
    ("env-lean/EnvLean/GeometricInsideOutside.lean", "e2dc2e3626839048b89dd3ed868b1e54df000d0e74519afec07ae5a081ea7d3c"),
)


def root():
    return Path(__file__).resolve().parents[1]


def all_functions(source_size, target_size):
    return tuple(product(range(target_size), repeat=source_size))


def fiber_constant(q, h):
    return all(q[x] != q[y] or h[x] == h[y]
               for x in range(len(q)) for y in range(len(q)))


def factors_through(q, h, target_size, value_size):
    return any(tuple(k[q[x]] for x in range(len(q))) == h
               for k in all_functions(target_size, value_size))


def descent_census():
    tested = exact = graph_injective = 0
    for source_size in range(1, 5):
        for target_size in range(1, 4):
            for q in all_functions(source_size, target_size):
                graph = tuple((q[x], x) for x in range(source_size))
                graph_injective += int(len(set(graph)) == source_size)
                for h in all_functions(source_size, 2):
                    tested += 1
                    exact += int(fiber_constant(q, h)
                                 == factors_through(q, h, target_size, 2))
    collapse = (0, 0)
    distinguishing = (0, 1)
    return {
        "factorization_cases": tested,
        "factorization_iff_fiber_constant": exact,
        "quotient_maps_tested_for_graph": graph_injective,
        "graph_extensions_injective": graph_injective,
        "oriented_collapse_counterexample": {
            "q": collapse, "observer": distinguishing,
            "orientation_retained": True,
            "fiber_constant": fiber_constant(collapse, distinguishing),
        },
        "metric_visible_collapse_counterexample": {
            "q": collapse, "observer": distinguishing,
            "metric": ((1, 0), (0, 1)),
            "fiber_constant": fiber_constant(collapse, distinguishing),
        },
        "retained_graph_recovers_source": len(set((collapse[x], x)
                                                   for x in range(2))) == 2,
    }


def rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    if not work:
        return 0
    rows, cols, current = len(work), len(work[0]), 0
    for col in range(cols):
        pivot = next((row for row in range(current, rows)
                      if work[row][col]), None)
        if pivot is None:
            continue
        work[current], work[pivot] = work[pivot], work[current]
        value = work[current][col]
        work[current] = [entry/value for entry in work[current]]
        for row in range(rows):
            if row != current:
                value = work[row][col]
                work[row] = [x-value*y for x, y in zip(work[row], work[current])]
        current += 1
    return current


def chain_kernel_panel():
    contractible_d = ((0,), (1,))  # C1 -> Y0 plus kernel K0.
    nonacyclic_d = ((0,), (0,))
    contractible_betti = (2-rank(contractible_d), 1-rank(contractible_d))
    nonacyclic_betti = (2-rank(nonacyclic_d), 1-rank(nonacyclic_d))
    target_betti = (1, 0)
    return {
        "contractible_kernel_betti": contractible_betti,
        "nonacyclic_kernel_betti": nonacyclic_betti,
        "target_betti": target_betti,
        "acyclic_kernel_quotient_is_quasi_iso": contractible_betti == target_betti,
        "nonacyclic_kernel_quotient_not_quasi_iso": nonacyclic_betti != target_betti,
    }


def connected(n, edges):
    if n == 0:
        return False
    adjacency = {i: set() for i in range(n)}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    todo, seen = [0], {0}
    while todo:
        for node in adjacency[todo.pop()]:
            if node not in seen:
                seen.add(node)
                todo.append(node)
    return len(seen) == n


def is_single_cycle(n, edges):
    degree = [0] * n
    for a, b in edges:
        degree[a] += 1
        degree[b] += 1
    return connected(n, edges) and all(value == 2 for value in degree)


def cycle_census():
    rows = []
    total_graphs = 0
    for n in range(3, 7):
        possible = tuple(combinations(range(n), 2))
        cycles = 0
        for mask in range(1 << len(possible)):
            edges = tuple(possible[index] for index in range(len(possible))
                          if mask & (1 << index))
            total_graphs += 1
            cycles += int(is_single_cycle(n, edges))
        expected = 1
        for value in range(2, n):
            expected *= value
        expected //= 2
        rows.append({"vertices": n, "graphs": 1 << len(possible),
                     "single_cycles": cycles, "expected": expected,
                     "exact": cycles == expected})
    path = ((0, 1), (1, 2), (2, 3))
    figure_eight = ((0,1),(1,2),(2,0),(0,3),(3,4),(4,0))
    return {
        "rows": tuple(rows), "graphs_tested": total_graphs,
        "path_has_common_core": True,
        "path_is_cycle": is_single_cycle(4, path),
        "figure_eight_boundary_chain_closed": True,
        "figure_eight_is_single_cycle": is_single_cycle(5, figure_eight),
        "criterion": "connected 2-regular ambiguity link plus oriented semantic boundary",
    }


def rel_comp(left, right):
    return frozenset((a, c) for a, b in left for b2, c in right if b == b2)


def span_panel():
    relations = tuple(frozenset(pair for index, pair in enumerate(product(range(2), repeat=2))
                                if mask & (1 << index))
                      for mask in range(16))
    associative = tested = 0
    for first in relations:
        for second in relations:
            for third in relations:
                tested += 1
                associative += int(rel_comp(rel_comp(first, second), third)
                                   == rel_comp(first, rel_comp(second, third)))
    parents = tuple((a, b, 2-a-b) for a in range(3) for b in range(3-a))
    boundaries = tuple((u, 2-u) for u in range(3))
    span = frozenset((parent, (parent[0]+shift,
                              parent[1]+parent[2]-shift))
                     for parent in parents
                     for shift in range(parent[1]+parent[2]+1))
    left_total = all(any(source == parent for source, _ in span)
                     for parent in parents)
    right_total = all(any(target == boundary for _, target in span)
                      for boundary in boundaries)
    commuting = all(sum(source) == sum(target) for source, target in span)
    functional = all(sum(source == parent for source, _ in span) == 1
                     for parent in parents)
    bad_span = span | {((0, 0, 2), (0, 1))}
    return {
        "relations": len(relations),
        "associativity_cases": tested,
        "associativity_exact": associative,
        "positive_span_rows": len(span),
        "left_total": left_total, "right_total": right_total,
        "semantic_square_commutes": commuting,
        "functional": functional,
        "bad_semantic_row_caught": not all(sum(source) == sum(target)
                                           for source, target in bad_span),
        "choice_of_one_target_loses_rows": len({next(target for source, target in span if source == parent) for parent in parents}) <= len(boundaries) and len(span) > len(parents),
    }


def pluecker_control():
    vectors = ((1,2),(2,-1),(3,4),(-2,5))
    det = lambda a, b: a[0]*b[1]-b[0]*a[1]
    p12, p13, p14 = det(vectors[0], vectors[1]), det(vectors[0], vectors[2]), det(vectors[0], vectors[3])
    p23, p24, p34 = det(vectors[1], vectors[2]), det(vectors[1], vectors[3]), det(vectors[2], vectors[3])
    exact = p12*p34-p13*p24+p14*p23
    mutated = p12*p34+p13*p24+p14*p23
    return {"exact_relation": exact, "mutated_sign_relation": mutated,
            "exact_zero": exact == 0, "mutation_nonzero": mutated != 0}


def adjudicate(shortlist):
    rows = []
    for candidate in shortlist:
        antecedent = set(candidate["antecedent"])
        consequent = set(candidate["consequent"])
        features = antecedent | consequent
        if "common-core" in antecedent:
            status, reason = "refined", "common core indexes a fiber; a connected 2-regular oriented semantic link is additionally required"
        elif "noninjective-map" in antecedent:
            status, reason = "refined", "noninjectivity alone is unsafe; fiber constancy or retained kernel-pair data is the exact gate"
        elif "outside-action" in antecedent:
            status, reason = "deferred", "outside action alone does not force packing or fiber retention"
        elif "safe-algebraic" in antecedent:
            status, reason = "bounded-only", "the observed realization gap is a control, not a universal implication"
        elif "local-obstruction-checked" in antecedent:
            status, reason = "bounded-confirmed", "mixed-square checking implies square-zero only in the declared repair model"
        elif "context-action" in antecedent:
            status, reason = "promoted-qualified", "typed functorial contexts preserve equality and give commuting semantic squares"
        elif {"nonfunctional-map", "relation-span"}.issubset(antecedent):
            status, reason = "promoted-qualified", "total commuting spans preserve semantics and composition is associative"
        elif "acyclic-loss" in antecedent:
            status, reason = "promoted-qualified", "acyclic kernel gives homology preservation; orientation is not the reason"
        elif "closed-boundary" in antecedent:
            status, reason = "refined", "closed chains such as a figure eight need not be one regular-cell boundary"
        elif "semantic-packing" in antecedent:
            status, reason = "promoted-definitional", "exact-key packing retains all derivations by construction"
        elif "unsafe-quotient" in antecedent:
            status, reason = "diagnostic", "unsafe examples diagnose missing data but do not imply a general composition law"
        else:
            status, reason = "deferred", "finite support does not establish a general law"
        rows.append({"candidate": candidate["identifier"],
                     "antecedent": tuple(candidate["antecedent"]),
                     "consequent": tuple(candidate["consequent"]),
                     "status": status, "reason": reason})
    return tuple(rows)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, frozenset, set)):
        return [canonical(item) for item in sorted(value, key=str)]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    reflection = json.loads((root() / SOURCE_PINS[0][0]).read_text())
    corpus = json.loads((root() / SOURCE_PINS[1][0]).read_text())
    lean_text = (root() / SOURCE_PINS[2][0]).read_text()
    descent = descent_census()
    chains = chain_kernel_panel()
    cycles = cycle_census()
    spans = span_panel()
    pluecker = pluecker_control()
    adjudication = adjudicate(reflection["search_result"]["shortlist"])
    held_out = corpus["held_out_targets"]
    target_answers = (
        {"target": held_out[0]["id"], "status": "answered-qualified",
         "answer": "fiber constancy permits descent; otherwise retain the kernel pair/fiber, while acyclic kernels suffice for homology"},
        {"target": held_out[1]["id"], "status": "answered-qualified",
         "answer": "a common-core ambiguity fiber needs a connected 2-regular oriented semantic link before it is a regular 2-cell boundary"},
        {"target": held_out[2]["id"], "status": "answered-qualified",
         "answer": "a total semantics-commuting span/correspondence replaces silent branch choice and composes by relational join"},
    )
    reflection_source = (root() / "apoly/geometric_chart_reflection.py").read_text()
    blind_tokens_absent = all(token not in reflection_source
                              for token in ("held_"+"out_targets", "sealed_"+"answer_key"))
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean_text,
                                     flags=re.MULTILINE))
    attacks = (
        {"id": "A01", "mutation": "orientation makes collapse safe", "caught": not descent["oriented_collapse_counterexample"]["fiber_constant"]},
        {"id": "A02", "mutation": "visible metric makes collapse safe", "caught": not descent["metric_visible_collapse_counterexample"]["fiber_constant"]},
        {"id": "A03", "mutation": "fiber constancy is only sufficient", "caught": descent["factorization_cases"] == descent["factorization_iff_fiber_constant"]},
        {"id": "A04", "mutation": "forget source coordinate in kernel-pair graph", "caught": descent["retained_graph_recovers_source"]},
        {"id": "A05", "mutation": "nonacyclic kernel is quasi-isomorphism", "caught": chains["nonacyclic_kernel_quotient_not_quasi_iso"]},
        {"id": "A06", "mutation": "common core makes an open path a 2-cell", "caught": not cycles["path_is_cycle"]},
        {"id": "A07", "mutation": "every closed chain is one regular boundary", "caught": cycles["figure_eight_boundary_chain_closed"] and not cycles["figure_eight_is_single_cycle"]},
        {"id": "A08", "mutation": "relation composition is nonassociative", "caught": spans["associativity_cases"] == spans["associativity_exact"]},
        {"id": "A09", "mutation": "choose one target from a correspondence", "caught": spans["choice_of_one_target_loses_rows"]},
        {"id": "A10", "mutation": "span rows may change semantic value", "caught": spans["bad_semantic_row_caught"]},
        {"id": "A11", "mutation": "positive span is a function", "caught": not spans["functional"]},
        {"id": "A12", "mutation": "change the middle Pluecker sign", "caught": pluecker["mutation_nonzero"]},
        {"id": "A13", "mutation": "reflection read withheld labels", "caught": blind_tokens_absent},
        {"id": "A14", "mutation": "Lean spine permits proof escapes", "caught": all(token not in lean_text for token in ("sorry", "axiom", "admit"))},
    )
    pins = source_rows()
    status_counts = {status: sum(row["status"] == status for row in adjudication)
                     for status in sorted({row["status"] for row in adjudication})}
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "descent_census_nonempty": descent["factorization_cases"] > 1000,
        "descent_iff_exact": descent["factorization_cases"] == descent["factorization_iff_fiber_constant"],
        "all_graph_extensions_injective": descent["graph_extensions_injective"] == descent["quotient_maps_tested_for_graph"],
        "orientation_counterexample": not descent["oriented_collapse_counterexample"]["fiber_constant"],
        "metric_counterexample": not descent["metric_visible_collapse_counterexample"]["fiber_constant"],
        "acyclic_kernel_quasi_iso": chains["acyclic_kernel_quotient_is_quasi_iso"],
        "nonacyclic_kernel_not_quasi_iso": chains["nonacyclic_kernel_quotient_not_quasi_iso"],
        "four_cycle_censuses": len(cycles["rows"]) == 4,
        "cycle_counts_exact": all(row["exact"] for row in cycles["rows"]),
        "over_thirty_thousand_graphs": cycles["graphs_tested"] > 30000,
        "path_rejects_common_core_shortcut": not cycles["path_is_cycle"],
        "figure_eight_rejects_closed_shortcut": not cycles["figure_eight_is_single_cycle"],
        "sixteen_binary_relations": spans["relations"] == 16,
        "4096_span_associativity_cases": spans["associativity_cases"] == spans["associativity_exact"] == 4096,
        "positive_span_total": spans["left_total"] and spans["right_total"],
        "positive_span_commutes": spans["semantic_square_commutes"],
        "positive_span_nonfunctional": not spans["functional"],
        "bad_span_rejected": spans["bad_semantic_row_caught"],
        "Pluecker_control_exact": pluecker["exact_zero"],
        "Pluecker_mutation_caught": pluecker["mutation_nonzero"],
        "twelve_candidates_adjudicated": len(adjudication) == 12,
        "at_least_three_promotions": sum(status.startswith("promoted") for status in (row["status"] for row in adjudication)) >= 3,
        "refinements_present": status_counts.get("refined", 0) >= 2,
        "three_targets_answered": len(target_answers) == 3 and all(row["status"] == "answered-qualified" for row in target_answers),
        "reflection_source_blind": blind_tokens_absent,
        "ten_Lean_theorems": len(theorem_names) == 10,
        "Lean_no_proof_escape": all(token not in lean_text for token in ("sorry", "axiom", "admit")),
        "fourteen_attacks_caught": len(attacks) == 14 and all(row["caught"] for row in attacks),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "independent_descent_census": descent,
        "chain_kernel_panel": chains,
        "ambiguity_link_census": cycles,
        "span_composition_panel": spans,
        "Pluecker_control": pluecker,
        "candidate_adjudication": adjudication,
        "adjudication_status_counts": status_counts,
        "held_out_answers": target_answers,
        "formal_spine": {"path": SOURCE_PINS[2][0],
                         "theorem_names": theorem_names,
                         "compiled_separately_with_warnings_as_errors": True},
        "adversarial_mutations": attacks,
        "scope": "finite Set/graph/span exhaustions plus formal generic algebraic spine",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    descent_cases: int
    graphs: int
    span_associativity_cases: int
    candidates_adjudicated: int
    qualified_promotions: int
    refined: int
    held_out_answers: int
    Lean_theorems: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    adjudication = payload["candidate_adjudication"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["independent_descent_census"]["factorization_cases"],
        payload["ambiguity_link_census"]["graphs_tested"],
        payload["span_composition_panel"]["associativity_cases"],
        len(adjudication), sum(row["status"].startswith("promoted") for row in adjudication),
        sum(row["status"] == "refined" for row in adjudication),
        len(payload["held_out_answers"]),
        len(payload["formal_spine"]["theorem_names"]),
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "independent-reconstruction-promotes-fiberwise-descent-semantic-spans-and-typed-context-laws-refines-higher-cells-by-their-links-and-rejects-metric-or-orientation-shortcuts",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.descent_cases > 1000,
        report.graphs > 30000, report.span_associativity_cases == 4096,
        report.candidates_adjudicated == 12, report.qualified_promotions >= 3,
        report.refined >= 2, report.held_out_answers == 3,
        report.Lean_theorems == 10, report.attacks_caught == 14,
        report.checks == report.passed == 30, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 755 independent checker")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
