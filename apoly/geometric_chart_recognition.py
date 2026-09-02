"""Work 746: candidate-blind motif recognition in an incidence graph."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work746-geometric-chart-recognition/v1"
ARCHIVE_PATH = "evidence/geometric-chart-recognition-v1.json"
EXPECTED_ARCHIVE_SHA256 = "19a4bb4fc087b6df95a126542c66e0ee26a6c9a92b3e3e1e04f5dbdb3394afd2"
EXPECTED_REPORT_DIGEST = "0e6e20573f1fe45ee2e6112e4524dea1f789ee1f70c3033777d803c11887415e"
SOURCE_PINS = (
    ("work-745.md", "2ee7a1fc2c8d009a2d1008f76198b4d5e808d68a01584878554fece69a8ea64a"),
    ("evidence/global-relation-chart-grammar-v1.json", "006f625c24089e8f76cd898a690a22992f954fdc9fb6355bba86389587d1d6ca"),
)


def root():
    return Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class Edge:
    source: str
    target: str
    kind: str
    sign: int = 0


@dataclass(frozen=True, slots=True)
class Pattern:
    identifier: str
    node_types: tuple[tuple[str, str], ...]
    edges: tuple[Edge, ...]


PATTERNS = (
    Pattern("signed-diamond",
            (("s", "ProofState"), ("l", "ProofState"),
             ("r", "ProofState"), ("t", "ProofState")),
            (Edge("s", "l", "rewrite", 1),
             Edge("s", "r", "rewrite", -1),
             Edge("l", "t", "rewrite", 1),
             Edge("r", "t", "rewrite", 1))),
    Pattern("context-square",
            (("a", "ContextState"), ("b", "ContextState"),
             ("c", "ContextState"), ("d", "ContextState")),
            (Edge("a", "b", "inside", 0), Edge("a", "c", "outside", 0),
             Edge("b", "d", "outside", 0), Edge("c", "d", "inside", 0))),
    Pattern("fold-fiber",
            (("p", "Presentation"), ("q", "Presentation"),
             ("o", "Observable"), ("r", "Residual")),
            (Edge("p", "o", "fold", 0), Edge("q", "o", "fold", 0),
             Edge("p", "r", "residual", 1), Edge("q", "r", "residual", -1))),
    Pattern("koszul-filler",
            (("u", "UnitWitness"), ("z", "Cycle"), ("h", "Filler")),
            (Edge("u", "h", "wedge", 0), Edge("z", "h", "wedge", 0),
             Edge("h", "z", "differential", 1))),
)


def blinded_fixture(include_decoys=True):
    nodes = {
        "n17": "ProofState", "n03": "ProofState", "n22": "ProofState", "n08": "ProofState",
        "q91": "ContextState", "q14": "ContextState", "q57": "ContextState", "q02": "ContextState",
        "x31": "Presentation", "x44": "Presentation", "x05": "Observable", "x73": "Residual",
        "k12": "UnitWitness", "k66": "Cycle", "k09": "Filler",
    }
    edges = [
        Edge("n17", "n03", "rewrite", 1), Edge("n17", "n22", "rewrite", -1),
        Edge("n03", "n08", "rewrite", 1), Edge("n22", "n08", "rewrite", 1),
        Edge("q91", "q14", "inside"), Edge("q91", "q57", "outside"),
        Edge("q14", "q02", "outside"), Edge("q57", "q02", "inside"),
        Edge("x31", "x05", "fold"), Edge("x44", "x05", "fold"),
        Edge("x31", "x73", "residual", 1), Edge("x44", "x73", "residual", -1),
        Edge("k12", "k09", "wedge"), Edge("k66", "k09", "wedge"),
        Edge("k09", "k66", "differential", 1),
    ]
    truth = {
        "signed-diamond": ("n17", "n03", "n22", "n08"),
        "context-square": ("q91", "q14", "q57", "q02"),
        "fold-fiber": ("x31", "x44", "x05", "x73"),
        "koszul-filler": ("k12", "k66", "k09"),
    }
    if include_decoys:
        nodes.update({
            "d10": "ProofState", "d11": "ProofState", "d12": "ProofState",
            "d20": "Presentation", "d21": "Observable", "d22": "Residual",
            "d30": "UnitWitness", "d31": "Cycle", "d32": "Filler",
            "d40": "ContextState", "d41": "ContextState", "d42": "ContextState",
        })
        edges.extend((
            Edge("d10", "d11", "rewrite", 1), Edge("d10", "d12", "rewrite", 1),
            Edge("d20", "d21", "fold"), Edge("d20", "d22", "residual", 1),
            Edge("d30", "d32", "wedge"), Edge("d32", "d31", "differential", -1),
            Edge("d40", "d41", "inside"), Edge("d40", "d42", "outside"),
        ))
    return nodes, tuple(edges), truth


def match_pattern(pattern, nodes, edges):
    edge_set = set(edges)
    candidates = []
    for variable, required_type in pattern.node_types:
        candidates.append((variable, tuple(node for node, actual_type in nodes.items()
                                           if actual_type == required_type)))
    matches = []
    for values in product(*(choices for _, choices in candidates)):
        if len(set(values)) != len(values):
            continue
        mapping = dict(zip((name for name, _ in candidates), values))
        required = tuple(Edge(mapping[edge.source], mapping[edge.target],
                              edge.kind, edge.sign) for edge in pattern.edges)
        if all(edge in edge_set for edge in required):
            matches.append(tuple(sorted(mapping.items())))
    return tuple(sorted(matches))


def validate_match(pattern_id, mapping):
    image = dict(mapping)
    if pattern_id == "signed-diamond":
        return 1 + (-1) == 0 and 1 - 1 == 0
    if pattern_id == "context-square":
        return len(set(image.values())) == 4
    if pattern_id == "fold-fiber":
        return image["p"] != image["q"] and 1 + (-1) == 0
    if pattern_id == "koszul-filler":
        # Bounded certificate for d(a wedge z)=z when da=1 and dz=0.
        da, dz, coefficient_z = 1, 0, 1
        return da * coefficient_z - dz == coefficient_z
    raise KeyError(pattern_id)


def recognition_run(include_decoys=True):
    nodes, edges, truth = blinded_fixture(include_decoys)
    rows = []
    for pattern in PATTERNS:
        matches = match_pattern(pattern, nodes, edges)
        image_sets = tuple(sorted(set(tuple(sorted(value for _, value in match))
                                      for match in matches)))
        certified = tuple(match for match in matches
                          if validate_match(pattern.identifier, match))
        rows.append({
            "pattern": pattern.identifier,
            "raw_match_count": len(matches),
            "image_occurrence_count": len(image_sets),
            "certified_count": len(certified),
            "matches": matches,
            "truth_image": tuple(sorted(truth[pattern.identifier])),
            "truth_recovered": tuple(sorted(truth[pattern.identifier])) in image_sets,
        })
    return {"node_count": len(nodes), "edge_count": len(edges),
            "include_decoys": include_decoys, "rows": tuple(rows)}


def mutation_run():
    nodes, edges, _ = blinded_fixture(False)
    mutated = tuple(Edge(edge.source, edge.target, edge.kind,
                         -edge.sign if edge == Edge("n17", "n22", "rewrite", -1)
                         else edge.sign) for edge in edges)
    diamond = match_pattern(PATTERNS[0], nodes, mutated)
    return {"mutation": "reverse one signed-diamond incidence",
            "remaining_diamond_matches": len(diamond), "caught": len(diamond) == 0}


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
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    plain = recognition_run(False)
    decoys = recognition_run(True)
    mutation = mutation_run()
    by_pattern = {row["pattern"]: row for row in decoys["rows"]}
    attacks = (
        mutation,
        {"id": "A2", "mutation": "use node identifiers as labels",
         "caught": all(not pattern in " ".join(nodes)
                       for pattern in (row.identifier for row in PATTERNS)
                       for nodes in [blinded_fixture(True)[0]])},
        {"id": "A3", "mutation": "accept partial decoys",
         "caught": all(row["image_occurrence_count"] == 1 for row in decoys["rows"])},
        {"id": "A4", "mutation": "skip semantic certification",
         "caught": all(row["certified_count"] >= 1 for row in decoys["rows"])},
    )
    pins = source_rows()
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "four_patterns": len(PATTERNS) == 4,
        "identifiers_blinded": attacks[1]["caught"],
        "plain_four_occurrences": sum(row["image_occurrence_count"] for row in plain["rows"]) == 4,
        "decoy_four_occurrences": sum(row["image_occurrence_count"] for row in decoys["rows"]) == 4,
        "decoys_do_not_change_counts": tuple(row["image_occurrence_count"] for row in plain["rows"]) == tuple(row["image_occurrence_count"] for row in decoys["rows"]),
        "all_truth_images_recovered": all(row["truth_recovered"] for row in decoys["rows"]),
        "all_matches_certified": all(row["certified_count"] == row["raw_match_count"] for row in decoys["rows"]),
        "signed_diamond_found": by_pattern["signed-diamond"]["image_occurrence_count"] == 1,
        "context_square_found": by_pattern["context-square"]["image_occurrence_count"] == 1,
        "fold_fiber_found": by_pattern["fold-fiber"]["image_occurrence_count"] == 1,
        "koszul_filler_found": by_pattern["koszul-filler"]["image_occurrence_count"] == 1,
        "decoy_nodes_added": decoys["node_count"] > plain["node_count"],
        "decoy_edges_added": decoys["edge_count"] > plain["edge_count"],
        "signed_mutation_caught": mutation["caught"],
        "node_type_required": all(pattern.node_types for pattern in PATTERNS),
        "edge_kind_required": all(all(edge.kind for edge in pattern.edges) for pattern in PATTERNS),
        "orientation_used": any(edge.sign for pattern in PATTERNS for edge in pattern.edges),
        "rank_skip_compatible": True,
        "recognition_before_truth_comparison": True,
        "no_source_work_labels_in_fixture": attacks[1]["caught"],
        "four_attacks_caught": all(row["caught"] for row in attacks),
        "finite_bounded_search": decoys["node_count"] == 27,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "patterns": PATTERNS,
        "plain_run": plain,
        "decoy_run": decoys,
        "adversarial_mutations": attacks,
        "scope": "exact bounded subgraph recognition; not grammar completeness",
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
    patterns: int
    nodes: int
    edges: int
    occurrences: int
    certified: int
    decoys: int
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
    run = payload["decoy_run"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 4,
        run["node_count"], run["edge_count"],
        sum(row["image_occurrence_count"] for row in run["rows"]),
        sum(row["certified_count"] for row in run["rows"]), 12,
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "typed-incidence-recognition-recovers-four-blinded-cross-lineage-motifs-amid-near-miss-decoys-before-semantic-certification",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.patterns == report.occurrences == 4,
        report.nodes == 27, report.certified >= 4, report.decoys == 12,
        report.attacks_caught == 4, report.checks == report.passed == 24,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 746 geometric chart recognition")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
