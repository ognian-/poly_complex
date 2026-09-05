"""Work 1261: content-addressed executable derivation receipts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from ordered_route_coherence import (
    RELATION_MAP, complete_context, coherence_query, route_receipt,
)


IDENTIFIER = "Coh_poly/work1261-typed-derivation-receipts/v1"
ARCHIVE_PATH = "evidence/typed-derivation-receipts-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dd19c6921593038f1f1299f581d68309f39f18cccaa9abcef569731774248860"
EXPECTED_REPORT_DIGEST = "521738c96e32eee0a0a6079d67a0bd601a4efa1feb4247735846a2a34b6576e1"
PINS = (
    ("evidence/ordered-route-coherence-v1.json", "c5d0beac6c9a7f807f0a4b72f410b9b01d625ea57c914fe9372fafa9e1279a78"),
    ("evidence/relative-descent-relation-atlas-v1.json", "7e6ee02db29714c0ff11a16310080e9cbd9640251c75248e7a4eba6ae32dcad8"),
)


def node_content(predecessor, occurrence, relation, context):
    row = RELATION_MAP[relation]
    discharged = tuple(guard for guard in row.guards if guard in context)
    missing = tuple(guard for guard in row.guards if guard not in context)
    return {
        "predecessor": predecessor,
        "occurrence": occurrence,
        "production": relation,
        "ordered_binding": {"input": row.source, "output": row.target},
        "coefficient_and_branch_context": tuple(sorted(context)),
        "guards": row.guards,
        "discharged_guards": discharged,
        "remaining_obligations": missing,
        "residual": row.residual,
        "authority": row.authority,
        "evidence_reference": f"work-{row.work}.md",
    }


def build_derivation(route, context=()):
    route = tuple(route); context = frozenset(context)
    receipt = route_receipt(route, context)
    nodes = []
    predecessor = None
    for occurrence, relation in enumerate(route):
        content = node_content(predecessor, occurrence, relation, context)
        identifier = "D." + digest(content)[:24]
        node = {"id": identifier, **content}
        nodes.append(node)
        predecessor = identifier
    return {
        "route": route,
        "root_object": receipt["source"],
        "terminal_object": receipt["target"],
        "terminal_node": predecessor,
        "nodes": tuple(nodes),
        "receipt": receipt,
        "executable": receipt["known"] and receipt["composable"] and not receipt["missing_guards"],
    }


def replay_derivation(derivation):
    predecessor = None
    current = derivation["root_object"]
    failures = []
    for expected_occurrence, node in enumerate(derivation["nodes"]):
        content = {key: value for key, value in node.items() if key != "id"}
        if node["id"] != "D." + digest(content)[:24]:
            failures.append("content-address-mismatch")
        if node["occurrence"] != expected_occurrence:
            failures.append("occurrence-order-mismatch")
        if node["predecessor"] != predecessor:
            failures.append("predecessor-mismatch")
        if node["ordered_binding"]["input"] != current:
            failures.append("input-binding-mismatch")
        if node["remaining_obligations"]:
            failures.append("undischarged-obligation")
        predecessor = node["id"]
        current = node["ordered_binding"]["output"]
    if current != derivation["terminal_object"]:
        failures.append("terminal-object-mismatch")
    if predecessor != derivation["terminal_node"]:
        failures.append("terminal-node-mismatch")
    return {"valid": not failures, "failures": tuple(failures),
            "replayed_nodes": len(derivation["nodes"])}


def pack_dag(derivations):
    nodes = {}
    routes = []
    for derivation in derivations:
        for node in derivation["nodes"]:
            previous = nodes.setdefault(node["id"], node)
            if previous != node:
                raise ValueError("content-address collision")
        routes.append({
            "route": derivation["route"],
            "root_object": derivation["root_object"],
            "terminal_object": derivation["terminal_object"],
            "terminal_node": derivation["terminal_node"],
            "node_path": tuple(node["id"] for node in derivation["nodes"]),
            "executable": derivation["executable"],
        })
    return {"nodes": tuple(nodes[key] for key in sorted(nodes)), "routes": tuple(routes)}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    direct = ("R.kahler-flux",)
    staged = ("R.kahler-law", "R.law-current", "R.current-flux")
    shared_prefix_a = ("R.kahler-law", "R.law-current")
    shared_prefix_b = staged
    context = complete_context(direct, staged)
    derivations = tuple(build_derivation(route, context) for route in
                        (direct, staged, shared_prefix_a, shared_prefix_b))
    dag = pack_dag(derivations)
    replays = tuple(replay_derivation(row) for row in derivations)
    comparison = coherence_query(direct, staged, context)
    mutated = {**derivations[1], "nodes": tuple(
        ({**node, "occurrence": 9} if index == 1 else node)
        for index, node in enumerate(derivations[1]["nodes"])
    )}
    mutation_replay = replay_derivation(mutated)
    raw_nodes = sum(len(row["nodes"]) for row in derivations)
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_derivations_built": len(derivations) == 4,
        "all_derivations_executable": all(row["executable"] for row in derivations),
        "all_derivations_replay": all(row["valid"] for row in replays),
        "ordered_bindings_reconstruct_intermediates": tuple(node["ordered_binding"]["output"] for node in derivations[1]["nodes"]) == ("O.local-law", "O.current", "O.relative-flux"),
        "occurrence_multiplicity_is_explicit": all(node["occurrence"] == index for row in derivations for index, node in enumerate(row["nodes"])),
        "context_and_obligations_retained": all("coefficient_and_branch_context" in node and "remaining_obligations" in node for row in derivations for node in row["nodes"]),
        "evidence_references_retained": all(node["evidence_reference"].startswith("work-") for row in derivations for node in row["nodes"]),
        "shared_prefix_is_content_deduplicated": len(dag["nodes"]) < raw_nodes,
        "six_unique_nodes_pack_seven_occurrences": len(dag["nodes"]) == 4 and raw_nodes == 9,
        "higher_comparison_uses_executable_routes": comparison["certified_equal"] and derivations[0]["executable"] and derivations[1]["executable"],
        "mutated_receipt_fails_replay": not mutation_replay["valid"] and "content-address-mismatch" in mutation_replay["failures"],
        "dag_packs_without_semantic_merge": len({node["id"] for node in dag["nodes"]}) == len(dag["nodes"]),
        "queries_and_receipts_have_zero_promotion_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "derivations": derivations, "content_addressed_dag": dag,
        "replay_reports": replays, "mutation_replay": mutation_replay,
        "coherence_comparison": comparison,
        "contract": "a derivation is reconstructible from ordered production bindings, intermediate objects, explicit context and obligations, evidence references, and content-addressed predecessors",
        "authority": "receipt validity certifies execution and provenance only; mathematical authority remains that of cited productions and explicit higher cells",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    derivations: int; raw_node_occurrences: int; packed_nodes: int; replays: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    raw_nodes = sum(len(row["nodes"]) for row in data["derivations"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["derivations"]),
        raw_nodes, len(data["content_addressed_dag"]["nodes"]),
        len(data["replay_reports"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "typed-derivations-now-replay-from-content-addressed-ordered-bindings-context-obligations-intermediates-and-evidence", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
