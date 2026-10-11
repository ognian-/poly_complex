"""Fresh, bounded Theory381 blind sentinels on explicitly pinned Theory380."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "a049d86accf36138889b15e9bdcd4ffb3eda8065"
CONFIG = "theory380-search-current-v1.json"


def stamp():
    return datetime.now(timezone.utc).isoformat()


def write(name, value):
    path = OUT / name
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    return ref(path)


def ref(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads((ROOT / path).read_text())


def main():
    started = stamp()
    actual_head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    assert actual_head == BASELINE, actual_head
    config = read(CONFIG)
    registry = read("benchmark-clients/manifest.json")
    frontier = read(config["reviewed_frontier"]["manifest"]["path"])
    service_registry = read(config["checked_source_services"]["manifest"]["path"])
    references = {}

    def pin(path, expected=None):
        item = ref(path)
        if expected is not None:
            assert item == expected, path
        if path in references:
            assert references[path] == item, path
        references[path] = item

    for path in ["AGENTS.md", "benchmark-halo-protocol.md", "mechanism-discovery-protocol.md",
                 CONFIG, "theory380-search-manual-v1.md", "benchmark-clients/manifest.json",
                 "benchmark-clients/manifest-v31.json", "apoly/reviewed_frontier_search.py",
                 "apoly/current_atlas_search.py", "apoly/checked_source_service.py",
                 "theory368-search-current-v1.json", "theory368-search-revision-dependencies.json",
                 "theory368-search-data-dependencies-v1.json", "apoly/theory368_live_search_current.py",
                 "theory367-operational-contract-v2.json", "theory368-source-context-manifest-v1.json",
                 "campaign-code/theory380/blind/run-sentinel-v1.py"]:
        pin(path)
    for key in ["current_written_atlas", "current_written_grammar"]:
        pin(config[key]["path"], config[key])
    for path in config["data"].values():
        pin(path)
    for item in [config["reviewed_frontier"]["manifest"],
                 *config["reviewed_frontier"]["operator_dependencies"],
                 config["checked_source_services"]["manifest"],
                 config["checked_source_services"]["admission"],
                 config["checked_source_services"]["dispatcher"]]:
        pin(item["path"], item)
    records = []
    for library in frontier["libraries"]:
        for key in ["admission", "records"]:
            pin(library[key]["path"], library[key])
        rows = read(library["records"]["path"])["records"]
        records.extend(rows)
        for row in rows:
            for item in row["evidence"]:
                pin(item["path"], item)
    for service in service_registry["services"]:
        for item in [service["implementation"], *service["evidence"], *service["dependencies"]]:
            pin(item["path"], item)
    clients = []
    for client in registry["clients"]:
        pin(client["path"])
        value = read(client["path"])
        assert value["digest"] == client["digest"]
        clients.append({k: value[k] for k in ["client_id", "digest", "hard_obligations",
                        "normalized_residuals", "type_guards", "forbidden_relaxations",
                        "hostile_controls", "reopening_policy"]})
    inputs = write("input-pin-manifest-v1.json", dict(
        schema="Theory381BlindInputPins-v1", frozen_utc=stamp(), baseline_commit=BASELINE,
        pins=[references[k] for k in sorted(references)],
        pin_policy="References with byte sizes and SHA256; no mirror copies. Evidence hashed for integrity, not source reading.",
        indexed_records=len(records), registry_services=len(service_registry["services"]),
        native_rules=config["runtime_revision"]["native_rules"],
        native_interfaces=config["runtime_revision"]["native_interfaces"], automatic_promotions=0))
    question_rows = [
        ("classical-hodge", "CycleClassMap Chow rational coefficients filtered period comparison"),
        ("classical-hodge", "AlgebraicCycleFamily global cycle span effectivity same variety"),
        ("categorical-kahler", "OffDiagonalResponse GeometricMorphism same carrier response jets"),
        ("categorical-kahler", "SameObjectComparison NonlinearMomentCorrespondence naturality coherence"),
        ("discrete-lie", "EquivariantChainMap MeasurableBoundaryMap incidence action stabilizers"),
        ("discrete-lie", "GlobalBuildingMorphism RigidityRealization apartment opposition lattice field"),
        ("condensed-perfectoid", "FiniteFreeCondensedComparison SolidBaseChange topology coefficients"),
        ("condensed-perfectoid", "TensorLimitExchange PerfectoidRealization completed tensor descent tower"),
    ]
    questions = write("questions-before-proposals-v1.json", dict(
        schema="Theory381BlindQuestions-v1", frozen_utc=stamp(), baseline_commit=BASELINE,
        input_manifest=inputs, origin="Fresh role; standing v31 obligation types and guards only.",
        clients=clients, questions=[dict(id=f"blind-q{i+1}", client=c, question=q, limit=4)
                                   for i, (c, q) in enumerate(question_rows)],
        visibility=dict(campaign_scope_read=False, expected_conclusions_read=False,
                        successor_plan_read=False, corpus_read=False,
                        historical_runner_read="Mechanics only; no historical result packet read."),
        budget=dict(reviewed_queries=8, displayed_records_per_query=4, query_timeout_seconds=60,
                    service_discovery_calls=1, native_search_calls=0, checker_execution_calls=0,
                    deep_attack="Only after a typed trigger; absent such trigger this remains a sentinel."),
        frozen_question="Which already indexed, guarded ingredients address the four exact client obligations, and which native producers still remain missing?",
        nonclaims=["Retrieval is not path reachability or construction.",
                   "Registry callability is not successful execution.",
                   "No new native reachability test is claimed for unchanged inputs.",
                   "No global impossibility or theorem promotion follows from this bounded display."],
        allowed_variants=[], automatic_promotions=0))

    def run_query(index_client_question):
        index, (client, question) = index_client_question
        argv = [sys.executable, "apoly/reviewed_frontier_search.py", "--config", CONFIG,
                "query", question, "--limit", "4"]
        when, start = stamp(), time.monotonic()
        result = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=60)
        value = json.loads(result.stdout) if result.returncode == 0 else None
        packet = dict(schema="Theory381BlindQueryExecution-v1", id=f"blind-q{index+1}", client=client,
                      started_utc=when, finished_utc=stamp(), elapsed_seconds=time.monotonic()-start,
                      question_manifest=questions, argv=argv, cwd=str(ROOT), returncode=result.returncode,
                      stderr=result.stderr, stdout=result.stdout, result=value, automatic_promotions=0)
        write(f"query-{index+1}-v1.json", packet)
        assert result.returncode == 0, result.stderr
        assert value["automatic_promotions"] == 0 and value["native_checker_calls"] == 0
        return dict(client=client, query=question, eligible=value["eligible_records"],
                    returned=[r["id"] for r in value["matches"]])

    with ThreadPoolExecutor(max_workers=4) as pool:
        summaries = list(pool.map(run_query, enumerate(question_rows)))
    argv = [sys.executable, "apoly/checked_source_service.py", "--config", CONFIG, "list"]
    service_started = stamp()
    result = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=60)
    write("service-discovery-v1.json", dict(schema="Theory381BlindServiceDiscovery-v1",
        started_utc=service_started, finished_utc=stamp(), argv=argv, returncode=result.returncode,
        stderr=result.stderr, stdout=result.stdout, result=json.loads(result.stdout),
        registry_discovery_only=True, execution_calls=0, automatic_promotions=0))
    assert result.returncode == 0, result.stderr
    for path, item in references.items():
        assert ref(path) == item, "Input changed during blind pass: " + path
    write("query-summary-v1.json", dict(schema="Theory381BlindQuerySummary-v1",
        started_utc=started, finished_utc=stamp(), queries=summaries,
        input_pins_rechecked=len(references), automatic_promotions=0))
    print(json.dumps(summaries, indent=2))


if __name__ == "__main__":
    main()
