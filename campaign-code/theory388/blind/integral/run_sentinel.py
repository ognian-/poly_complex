"""Fresh blind bounded retrieval; no native execution or authority mutation."""
from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "apoly"))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
from theory253_global_index import grammar_chain

BASELINE = "fb440e5f4f9f35795e34fca50454017b72c73062"
CONFIG = "theory387-search-current-v2.json"
QUERIES = [
    ("lie-chain", "EquivariantChainMap equivariant chain comparison action incidence"),
    ("lie-boundary", "MeasurableBoundaryMap measurable boundary action"),
    ("lie-global", "GlobalBuildingMorphism rank two apartment panel opposition"),
    ("lie-rigidity", "RigidityRealization lattice covolume arithmeticity"),
    ("cond-finite-free", "FiniteFreeCondensedComparison finite free condensed comparison"),
    ("cond-solid", "SolidBaseChange solid Witt layer comparison"),
    ("cond-limit", "TensorLimitExchange tensor limit completion"),
    ("cond-perfectoid", "PerfectoidRealization perfectoid tower descent"),
]


def pin(relative):
    data = (ROOT / relative).read_bytes()
    return dict(path=relative, bytes=len(data), sha256=sha256(data).hexdigest())


def save(name, value):
    path = OUT / name
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    return pin(str(path.relative_to(ROOT)))


def main():
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                   text=True).strip() == BASELINE
    config = json.loads((ROOT / CONFIG).read_text())
    owner = QualifiedReviewedFrontier(config, root=ROOT)
    traces = []
    try:
        traces.append(save("reviewed-info-v1.json", owner.info()))
        for name, question in QUERIES:
            started = time.monotonic()
            result = owner.query(question, limit=4)
            traces.append(save("reviewed-" + name + "-v1.json", dict(
                method="QualifiedReviewedFrontier.query", question=question,
                display_limit=4, elapsed_seconds=time.monotonic()-started,
                result=result)))
    finally:
        owner.close()
    obligations = []
    for client in ("discrete-lie", "condensed-perfectoid"):
        spec = json.loads((ROOT / ("benchmark-clients/" + client + "-v31.json")).read_text())
        obligations.extend(dict(client_id=client, **o) for o in spec["hard_obligations"])
    grammar_results = []
    for label, path in [("installed-data", config["data"]["grammar"]),
                        ("current-written", config["current_written_grammar"]["path"])]:
        rows, handles = grammar_chain(ROOT, path)
        searches = []
        for obligation in obligations:
            matches = [dict(declaration=r, source=asdict(handles[r["id"]]))
                       for r in rows if r.get("output_sort") == obligation["expected_type"]]
            searches.append(dict(obligation_id=obligation["id"], output_sort=obligation["expected_type"],
                                 matched_before_cap=len(matches), limit=16, matches=matches[:16]))
        grammar_results.append(dict(layer=label, manifest=pin(path), rows=len(rows),
                                    matching="exact output_sort equality; all rows scanned once",
                                    searches=searches))
    traces.append(save("exact-grammar-output-searches-v1.json", dict(
        schema="BlindPinnedGrammarOutputSearches-v1", grammars=grammar_results,
        authority="digest-checked declarations only; declarations are not native execution",
        automatic_promotions=0, native_checker_calls=0, construction_search_depth=0)))
    paths = ["AGENTS.md", "benchmark-halo-protocol.md", "search-current.json", CONFIG,
             "theory387-search-manual-v2.md", "benchmark-clients/manifest-v31.json",
             "benchmark-clients/discrete-lie-v31.json", "benchmark-clients/condensed-perfectoid-v31.json",
             "halo-deltas/theory387/manifest.json", "apoly/reviewed_frontier_qualified.py",
             "apoly/theory253_global_index.py", "apoly/current_atlas_search_qualified.py",
             config["current_written_atlas"]["path"], config["current_written_grammar"]["path"],
             config["reviewed_frontier"]["manifest"]["path"],
             config["data"]["atlas"], config["data"]["grammar"],
             str(Path(__file__).relative_to(ROOT))]
    trace = dict(schema="Theory388BlindIntegralSearchTrace-v1", baseline_commit=BASELINE,
                 blind=True, new_corpus_intake=False, automatic_promotions=0,
                 bounds=dict(reviewed_queries=8, display_limit_per_query=4,
                             exact_grammar_queries=16, exact_grammar_limit_per_query=16,
                             native_checker_calls=0, native_route_search_depth=0),
                 pins=[pin(p) for p in paths], evidence=traces)
    print(json.dumps(save("search-trace-v1.json", trace), indent=2))


if __name__ == "__main__":
    main()
