#!/usr/bin/env python3
"""Fresh blind439 sentinel: public435 CLI, immutable438 config, no promotion."""
import datetime
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(__file__).resolve().parent
BASELINE = "0aaeb9359d37f48a1b774672aa55b399bc90ab1d"
CONFIG = "theory438-search-current-v2.json"
QUERIES = [
    ("classical-hodge", "rational Hodge Chow cycle class filtered period smooth projective"),
    ("categorical-kahler", "categorical Kahler off diagonal response same carrier nonlinear naturality"),
    ("discrete-lie", "equivariant chain map incidence apartment globalization measurable boundary rigidity"),
    ("condensed-perfectoid", "finite free solid base change tensor limit perfectoid descent"),
    ("orthogonal-fox-h", "Fox H Mellin Barnes contour branch pole collision convergence"),
]

def pin(path):
    path = pathlib.Path(path)
    raw = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}

def save(name, value):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")

def run(label, args):
    target = OUT / "calls" / label
    target.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    result = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, timeout=240)
    (target / "stdout.json").write_text(result.stdout)
    (target / "stderr.txt").write_text(result.stderr)
    receipt = {"argv": [sys.executable, *args], "cwd": str(ROOT), "timeout_seconds": 240,
               "exit_code": result.returncode, "elapsed_seconds": time.monotonic()-start,
               "stdout": pin(target/"stdout.json"), "stderr": pin(target/"stderr.txt"),
               "automatic_promotions": 0}
    save("calls/"+label+"/receipt.json", receipt)
    print(label, result.returncode, round(receipt["elapsed_seconds"], 2), flush=True)
    assert result.returncode == 0, result.stderr
    answer = json.loads(result.stdout)
    assert answer["automatic_promotions"] == 0 and answer["atlas_mutated"] is False
    reviewed = answer["result"]["reviewed_frontier"]
    assert reviewed["library_records"] == 4359
    assert reviewed["automatic_promotions"] == reviewed["native_checker_calls"] == reviewed["Source_instances"] == 0
    return receipt

assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip() == BASELINE
assert not (OUT/"question-freeze-v1.json").exists(), "Frozen evidence must not be overwritten"
config = json.loads((ROOT/CONFIG).read_text())
assert config == json.loads((ROOT/"search-current.json").read_text())
files = ["AGENTS.md", "benchmark-halo-protocol.md", "corpus-observatory.md", "search-manual.md", CONFIG,
         "benchmark-clients/manifest.json", "benchmark-clients/manifest-v31.json",
         "apoly/reviewed_frontier_qualified_435.py", "apoly/current_atlas_search_qualified_435.py", "apoly/theory368_search.py"]
files += ["benchmark-clients/"+name+"-v31.json" for name, _ in QUERIES[:4]]
files += [config[k]["path"] for k in ("current_written_atlas", "current_written_grammar", "current_written_coordinates")]
for name in files:
    target = OUT/"snapshots"/name.replace("/", "__")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT/name, target)

# Freeze the reviewed visible evidence by exact pins, without a duplicate corpus.
spec = config["reviewed_frontier"]
refs = [spec["manifest"], spec["current_receiver_qualifications"], *spec["operator_dependencies"], *spec["qualification_overlays"]]
manifest = json.loads((ROOT/spec["manifest"]["path"]).read_text())
for library in manifest["libraries"]:
    refs += [library["admission"], library["records"]]
    rows = json.loads((ROOT/library["records"]["path"]).read_text())["records"]
    for row in rows:
        refs += row["evidence"]
unique = {}
for ref in refs:
    assert ref["path"] not in unique or unique[ref["path"]] == ref
    unique[ref["path"]] = ref
save("visible-evidence-pins-v1.json", {"schema": "BlindVisibleEvidencePins-v1", "configuration": pin(ROOT/CONFIG),
     "pins": sorted(unique.values(), key=lambda x:x["path"]), "pin_count": len(unique),
     "verification": "Public435 CLI verifies every manifest, admission, code and record evidence dependency around every query.",
     "automatic_promotions": 0})
save("question-freeze-v1.json", {"schema": "Theory439BlindQuestionFreeze-v1", "campaign": 439,
     "baseline_commit": BASELINE, "created_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
     "role_instance": "/root/t439_blind", "pins": [pin(ROOT/p) for p in files],
     "queries": [{"role": role, "query": query, "limit": 5} for role, query in QUERIES],
     "bounds": {"queries": 5, "top_k": 5, "native_calls": 0, "new_corpus_reads": 0, "deep_attacks": 0},
     "orthogonal_choice": "Fox H analytic contour and branch lineage, chosen independently of campaign439 scope.",
     "blinding": "No campaign439 scope, frontier hypothesis, source suggestion or mirrored literature read. Older sentinel machinery was inspected for its execution format; its verdicts are not evidence for this run.",
     "automatic_promotions": 0})
receipts = []
for role, query in QUERIES:
    receipts.append(run(role, ["apoly/current_atlas_search_qualified_435.py", "--config", CONFIG,
                              "query", query, "--reviewed-only", "--limit", "5"]))
save("execution-v1.json", {"schema": "BlindSentinelExecution-v1", "status": "passed", "receipts": receipts,
     "configuration": pin(ROOT/CONFIG), "queries": 5, "native_calls": 0, "new_corpus_reads": 0,
     "automatic_promotions": 0})
