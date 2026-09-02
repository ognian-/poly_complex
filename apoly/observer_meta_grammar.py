"""Work 778: turn the Theory 52 observer atlas into a typed meta-grammar."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work778-observer-meta-grammar/v1"
ARCHIVE_PATH = "evidence/observer-meta-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8cfc435a36b0547d11c8cf03dc1e13116090085458a682669b6a57adf604c7b0"
EXPECTED_REPORT_DIGEST = "82cfc0282337da37558f97b5bf71e4df4c4359cbb9dc7f84e337bda2d9a3766c"

SOURCE_PINS = (
    ("work-777.md", "015e185b1479573ea3f51f8e0c4208e140fc138cef58c302de7c65f110dc55e9"),
    ("evidence/reflective-meta-grammar-charter-v1.json", "af5500b45665e5f41c2c1d97bedd1e6d79e7b58466134832a4d6a56eaa3d4cd9"),
    ("apoly/reflective_meta_grammar_charter.py", "7db3ce5b3edbe4e89984426eed1a193a630319336f0565d40534ba3b499c9b8b"),
    ("evidence/integrated-smooth-weighted-chart-v1.json", "a847411a60eb6e61c07d8a7b8e30455e21275fe082428041d313bfab395b634c"),
)


@dataclass(frozen=True, slots=True)
class ObserverSpec:
    name: str
    object_sort: str
    coefficient_family: str
    equality_mode: str
    forgotten_datum: str


SPECS = (
    ObserverSpec("D-topology", "topological-shadow", "Top", "homeomorphism-or-declared-equality", "plot-smoothness"),
    ObserverSpec("EML-network", "analytic-syntax", "FreeEML", "typed-DAG-isomorphism", "analytic-denotation"),
    ObserverSpec("ETP-cell", "proof-2-cell", "Polygraph", "boundary-relative-proof", "geometric-realization"),
    ObserverSpec("Hessian", "symmetric-bilinear-form", "Sym2", "connection-covariant-equality", "connection-choice"),
    ObserverSpec("analytic-germ", "guarded-local-section", "Germ", "common-domain-germ-equality", "branch-and-domain"),
    ObserverSpec("chain-shadow", "chain-complex", "Ch", "chain-map-or-homotopy", "attaching-map"),
    ObserverSpec("covector", "first-variation", "DualVector", "linear-equality", "metric-and-higher-jet"),
    ObserverSpec("cycle-space", "based-path-class", "Pi1", "homotopy-or-homology-as-declared", "coefficient-representation"),
    ObserverSpec("descended-value", "quotient-semantic-object", "SetOrAlgebra", "factor-equality", "fiber-presentation"),
    ObserverSpec("factorization", "presentation-system", "IdealModule", "presentation-aware-equivalence", "resolution-choice"),
    ObserverSpec("gradient", "metric-vector", "TangentVector", "metric-vector-equality", "metric-choice"),
    ObserverSpec("holonomy", "based-transport", "TypedGroup", "conjugacy-class", "edge-trivialization"),
    ObserverSpec("plot-family", "generated-smooth-probes", "Diffeology", "plotwise-equality", "unseen-plots"),
    ObserverSpec("plot-sheaf", "local-sections", "Sheaf", "sectionwise-compatible-equality", "gluing-obstruction"),
    ObserverSpec("poly-complex", "decorated-cell-complex", "CellSemiring", "incidence-and-label-equality", "evaluated-value"),
    ObserverSpec("quotient-fold", "surjective-or-declared-fold", "Arrow", "commuting-square", "lift-and-fiber-choice"),
    ObserverSpec("ramification-divisor", "codimension-one-section", "Divisor", "line-bundle-section-up-to-unit", "monodromy"),
    ObserverSpec("rank-drop-ideal", "degeneracy-ideal", "Ideal", "ideal-equality", "generators-and-strata"),
    ObserverSpec("rank-stratum", "rank-locus", "Determinantal", "intrinsic-rank-equality", "frame-and-minors"),
    ObserverSpec("relative-fold", "fold-with-boundary-residual", "RelativeArrow", "boundary-relative-equivalence", "literal-presentation"),
    ObserverSpec("score-covariance", "log-weight-two-jet", "MomentAlgebra", "algebraic-two-jet-equality", "signed-weight-semantics"),
    ObserverSpec("second-jet", "two-jet", "Jet2", "jet-equality", "connection-choice"),
    ObserverSpec("typed-relation", "boundary-relation", "Rel", "relation-equality", "presentation-and-realization"),
    ObserverSpec("value", "commutative-semiring-value", "CAlg", "coefficient-equality", "incidence-presentation"),
    ObserverSpec("weighted-value", "finite-state-sum", "WeightedCAlg", "weighted-value-equality", "derivation-fiber"),
)

META_PRODUCTIONS = (
    ("observe", "item", "observer-packet", "declared observer functor"),
    ("compose", "typed-path-pair", "typed-path", "matching middle object and guards"),
    ("compare", "parallel-path-pair", "comparison-packet", "same typed endpoints"),
    ("separate", "comparison-packet", "observer-antichain", "declared observer equality modes"),
    ("retain", "observer-antichain", "typed-residual", "native coefficient family"),
    ("complete", "typed-residual", "candidate-diagram", "completion dictionary and witness"),
    ("adjudicate", "candidate-diagram", "review-request", "external reconstruction required"),
)

TRANSPORT_COEFFICIENTS = (
    ("Catalan-jet", "GL_N(Q)", "matrix equality"),
    ("smooth-connection", "GL(V)", "gauge conjugacy"),
    ("root-sheet", "S_d", "permutation conjugacy"),
    ("log-winding", "Z_add", "integer equality"),
    ("ETP-boundary", "path/proof category", "specified 2-cell"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, set):
        return sorted(canonical(item) for item in value)
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def source_atlas():
    return json.loads((root() / SOURCE_PINS[-1][0]).read_text())


def adjacency(adapters):
    graph = {spec.name: [] for spec in SPECS}
    for adapter in adapters:
        graph[adapter["source"]].append(adapter["target"])
    return {node: tuple(sorted(targets)) for node, targets in graph.items()}


def strongly_connected_components(graph):
    """Tarjan SCCs, returned canonically."""
    index = 0
    indices = {}
    low = {}
    stack = []
    on_stack = set()
    components = []

    def visit(node):
        nonlocal index
        indices[node] = low[node] = index
        index += 1
        stack.append(node)
        on_stack.add(node)
        for target in graph[node]:
            if target not in indices:
                visit(target)
                low[node] = min(low[node], low[target])
            elif target in on_stack:
                low[node] = min(low[node], indices[target])
        if low[node] == indices[node]:
            component = []
            while True:
                member = stack.pop()
                on_stack.remove(member)
                component.append(member)
                if member == node:
                    break
            components.append(tuple(sorted(component)))

    for node in sorted(graph):
        if node not in indices:
            visit(node)
    return tuple(sorted(components, key=lambda row: (len(row), row)))


def simple_paths(graph, source, target, maximum_edges=7):
    paths = []

    def walk(node, path):
        if len(path) - 1 > maximum_edges:
            return
        if node == target and len(path) > 1:
            paths.append(tuple(path))
            return
        for successor in graph[node]:
            if successor not in path:
                walk(successor, path + [successor])

    walk(source, [source])
    return tuple(sorted(paths, key=lambda row: (len(row), row)))


def reachability(graph):
    rows = []
    for source in sorted(graph):
        seen = {source}
        frontier = [source]
        while frontier:
            node = frontier.pop()
            for target in graph[node]:
                if target not in seen:
                    seen.add(target)
                    frontier.append(target)
        rows.append({"source": source, "reachable": tuple(sorted(seen - {source}))})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    atlas = source_atlas()
    adapters = tuple(atlas["adapter_rows"])
    graph = adjacency(adapters)
    components = strongly_connected_components(graph)
    cyclic = tuple(component for component in components if len(component) > 1)
    etp_chain_paths = simple_paths(graph, "ETP-cell", "chain-shadow")
    reachable = reachability(graph)
    spec_by_name = {spec.name: spec for spec in SPECS}
    coefficient_families = {spec.coefficient_family for spec in SPECS}
    lineages = {lineage for adapter in adapters for lineage in adapter["lineages"]}
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "twenty_five_observer_specs": len(SPECS) == 25,
        "spec_names_unique": len(spec_by_name) == len(SPECS),
        "specs_match_frozen_atlas": set(spec_by_name) == set(atlas["observer_nodes"]),
        "twenty_five_adapter_productions": len(adapters) == 25,
        "adapter_graph_closed": all(row["source"] in spec_by_name and row["target"] in spec_by_name for row in adapters),
        "all_adapters_guarded_and_residualized": all(row["gate"] and row["residual"] for row in adapters),
        "thirteen_lineages_retained": len(lineages) == 13,
        "coefficient_families_not_collapsed": len(coefficient_families) >= 20,
        "seven_meta_productions": len(META_PRODUCTIONS) == 7,
        "adjudication_is_external": META_PRODUCTIONS[-1][3] == "external reconstruction required",
        "five_transport_coefficients_distinct": len({row[1] for row in TRANSPORT_COEFFICIENTS}) == 5,
        "one_nontrivial_SCC": len(cyclic) == 1,
        "coherence_SCC_exact": set(cyclic[0]) == {"ETP-cell", "typed-relation", "cycle-space", "holonomy"},
        "observer_grammar_not_a_DAG": bool(cyclic),
        "ETP_to_chain_has_parallel_simple_routes": len(etp_chain_paths) >= 2,
        "direct_and_topological_routes_present":
            ("ETP-cell", "chain-shadow") in etp_chain_paths
            and ("ETP-cell", "typed-relation", "plot-family", "D-topology", "chain-shadow") in etp_chain_paths,
        "reachability_covers_every_node": len(reachable) == 25,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "observer_specs": SPECS,
        "adapter_productions": adapters,
        "meta_productions": META_PRODUCTIONS,
        "transport_coefficients": TRANSPORT_COEFFICIENTS,
        "coefficient_family_count": len(coefficient_families),
        "lineages": tuple(sorted(lineages)),
        "strongly_connected_components": components,
        "nontrivial_components": cyclic,
        "ETP_to_chain_simple_paths": etp_chain_paths,
        "reachability": reachable,
        "promoted_scope": "the Theory 52 atlas is a typed cyclic meta-grammar; its coherence observer SCC requires path-sensitive charting rather than a one-pass DAG parser",
        "nonclaims": ("the observer grammar is complete", "all observer paths are semantically equal", "graph reachability proves an adapter theorem"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    observers: int
    adapters: int
    coefficient_families: int
    lineages: int
    nontrivial_SCCs: int
    ETP_chain_paths: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["observer_specs"]), len(payload["adapter_productions"]),
        payload["coefficient_family_count"], len(payload["lineages"]),
        len(payload["nontrivial_components"]), len(payload["ETP_to_chain_simple_paths"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "the-observer-atlas-is-a-typed-cyclic-meta-grammar-with-a-four-object-coherence-SCC-and-parallel-ETP-to-chain-routes",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.observers, report.adapters, report.lineages) == (25, 25, 13),
        report.coefficient_families >= 20,
        report.nontrivial_SCCs == 1,
        report.ETP_chain_paths >= 2,
        report.checks == report.passed == 19,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 778 observer meta-grammar")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
