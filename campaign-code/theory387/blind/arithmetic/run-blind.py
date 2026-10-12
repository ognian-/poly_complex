"""Bounded baseline-only sentinel retrieval; never admits atlas records."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASELINE = "41e7f581721a6115b1001485f7c8d9141022e03d"
PYTHON = __import__("sys").executable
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
    p = ROOT / relative
    data = p.read_bytes()
    return {"path": relative, "sha256": sha256(data).hexdigest(), "bytes": len(data)}

def query(item):
    name, question = item
    argv = [PYTHON, "apoly/current_atlas_search_qualified.py", "--config",
            "theory386-search-current-v1.json", "query", question,
            "--reviewed-only", "--limit", "4"]
    start = time.monotonic()
    p = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=120,
                       env={**__import__("os").environ, "PYTHONDONTWRITEBYTECODE": "1"})
    (OUT / f"{name}-stdout.json").write_text(p.stdout)
    (OUT / f"{name}-stderr.txt").write_text(p.stderr)
    return {"name": name, "question": question, "argv": argv,
            "returncode": p.returncode, "seconds": time.monotonic() - start,
            "stdout": pin(str((OUT / f"{name}-stdout.json").relative_to(ROOT))),
            "stderr": pin(str((OUT / f"{name}-stderr.txt").relative_to(ROOT)))}

def main():
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    assert head == BASELINE, (head, BASELINE)
    files = ["AGENTS.md", "SETUP.md", "benchmark-halo-protocol.md", "search-manual.md",
             "theory386-search-current-v1.json", "theory386-search-manual-v1.md",
             "atlas-deltas/theory386/atlas/manifest.json",
             "atlas-deltas/theory386/grammar-manifest.json",
             "atlas-deltas/theory386/reviewed-frontier-manifest-v1.json",
             "atlas-deltas/theory386/reviewed-records-v1.json",
             "atlas-deltas/theory368/atlas/manifest.json",
             "atlas-deltas/theory368/grammar-manifest.json",
             "benchmark-clients/discrete-lie-v31.json",
             "benchmark-clients/condensed-perfectoid-v31.json",
             "apoly/current_atlas_search_qualified.py", "apoly/reviewed_frontier_qualified.py",
             "apoly/theory368_search.py"]
    with ThreadPoolExecutor(max_workers=4) as pool:
        traces = list(pool.map(query, QUERIES))
    manifest = {"schema": "Theory387BlindArithmeticSearchTrace-v1", "baseline_commit": head,
                "authority": "advisory-baseline-retrieval", "automatic_promotions": 0,
                "blind": True, "new_corpus_intake": False, "pins": [pin(f) for f in files],
                "bounds": {"queries": len(QUERIES), "max_results_per_query": 4,
                           "timeout_per_query_seconds": 120, "reviewed_only": True,
                           "native_execution": False}, "traces": traces}
    (OUT / "search-trace-v1.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"returncodes": [t["returncode"] for t in traces],
                      "manifest": pin(str((OUT / "search-trace-v1.json").relative_to(ROOT)))}, indent=2))

if __name__ == "__main__":
    main()
