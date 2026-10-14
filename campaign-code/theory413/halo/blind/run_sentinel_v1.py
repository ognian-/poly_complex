"""Fresh blind public CLI capture; no source conditioning or atlas mutation."""
import concurrent.futures
import datetime
import hashlib
import json
import pathlib
import shlex
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[4]
OUT = pathlib.Path(__file__).resolve().parent
BASELINE = "68e71f243d6690684fee9d886e5c0594790f048a"

def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")

def pin(path):
    p = ROOT / path
    b = p.read_bytes()
    return {"path": str(path), "sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b)}

def capture(name, argv):
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    clock = time.monotonic()
    result = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=180)
    (OUT / (name + "-stdout-v1.json")).write_bytes(result.stdout)
    (OUT / (name + "-stderr-v1.txt")).write_bytes(result.stderr)
    receipt = {"schema": "Theory413BlindPublicCommand-v1", "operation": name,
        "argv": argv, "shell_display": shlex.join(argv), "cwd": str(ROOT),
        "started_utc": start, "elapsed_seconds": time.monotonic()-clock,
        "exit_code": result.returncode, "automatic_promotions": 0,
        "stdout": pin((OUT / (name + "-stdout-v1.json")).relative_to(ROOT)),
        "stderr": pin((OUT / (name + "-stderr-v1.txt")).relative_to(ROOT))}
    write(name + "-command-v1.json", receipt)
    return {"operation": name, "exit_code": result.returncode, "stdout_bytes": len(result.stdout)}

if __name__ == "__main__":
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip() == BASELINE
    cfg = json.loads((ROOT / "search-current.json").read_text())
    paths = ["AGENTS.md", "benchmark-halo-protocol.md", "search-manual.md", "search-current.json",
        "theory412-search-current-v1.json", "benchmark-clients/manifest.json",
        "apoly/current_atlas_search_389.py", "apoly/theory368_search.py",
        "apoly/reviewed_frontier_qualified.py", "apoly/reviewed_frontier_search.py",
        "apoly/theory368_live_search_current.py", "campaign-code/theory361/run-python.sh"]
    paths += list(cfg["data"].values())
    paths += [cfg[x]["path"] for x in ["current_written_atlas", "current_written_grammar"]]
    paths += [cfg["reviewed_frontier"][x]["path"] for x in ["manifest", "current_receiver_qualifications"]]
    registry = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())
    paths += [c["path"] for c in registry["clients"]]
    paths = sorted(set(paths))
    pins = [pin(p) for p in paths]
    for p in ["search-current.json", "search-manual.md", "benchmark-clients/manifest.json"] + [c["path"] for c in registry["clients"]]:
        (OUT / "snapshots" / pathlib.Path(p).name).write_bytes((ROOT / p).read_bytes())
    write("input-pins-v1.json", {"schema": "Theory413BlindInputPins-v1", "baseline_commit": BASELINE, "pins": pins})
    questions = {
        "classical-hodge": "Chow cycle class filtered period rational equivalence full target",
        "categorical-kahler": "off-diagonal response geometric morphism same object nonlinear moment",
        "discrete-lie": "building action equivariant chain measurable boundary globalization rigidity",
        "condensed-perfectoid": "finite free solid base change tensor limit perfectoid realization",
        "orthogonal-entropy": "total variation infinite entropy gamma digital"}
    write("question-freeze-v1.json", {"schema": "Theory413BlindQuestionFreeze-v1", "baseline_commit": BASELINE,
        "frozen_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "questions": questions,
        "limit": 4, "mode": "public reviewed-only lexical retrieval", "automatic_promotions": 0,
        "corpus_consulted": False, "new_campaign_expected_conclusions_read": False,
        "falsifier": "Any returned result must retain its named receiver, coefficients, guards and native-execution distinction; a full hard-gate discharge requires the exact standing target and manual adjudication.",
        "orthogonal_question": "Does original GEM total-variation control supply infinite entropy or digital-law convergence on the same receiver?"})
    cli = ["./campaign-code/theory361/run-python.sh", "apoly/current_atlas_search_389.py"]
    jobs = [("public-info", cli + ["info"])]
    jobs += [(k, cli + ["query", q, "--reviewed-only", "--limit", "4"]) for k, q in questions.items()]
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        for result in pool.map(lambda pair: capture(*pair), jobs):
            print(json.dumps(result), flush=True)
    assert pins == [pin(p) for p in paths], "A baseline search input changed during the blind pass"
    write("post-call-input-check-v1.json", {"baseline_commit": BASELINE, "all_inputs_unchanged": True,
        "pin_count": len(pins), "automatic_promotions": 0})
