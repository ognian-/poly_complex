#!/usr/bin/env python3
"""Prospective blind standing-client sentinel; outputs stay in this directory."""
import concurrent.futures
import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASE = "63a2d7ab8d138dfe52b487d876d1a559edf28431"
VIEW = ROOT.parent / "poly_complex-t406-public-policy-view"
CONFIG = "theory406-search-current-v1.json"


def write(name, value):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    assert not path.exists(), "Append-only blind artifact already exists: " + name
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    raw = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
            "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def run(name, argv):
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    begin = time.monotonic()
    p = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=180,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    row = dict(id=name, cwd=str(ROOT), argv=argv, started_utc=started,
               seconds=time.monotonic()-begin, returncode=p.returncode,
               stdout=p.stdout, stderr=p.stderr)
    write("commands/"+name+".json", row)
    print(name, p.returncode, round(row["seconds"], 2), flush=True)
    return row


config = json.loads((ROOT / "search-current.json").read_text())
assert (ROOT / CONFIG).read_bytes() == (ROOT / "search-current.json").read_bytes()
manifest = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())
specs = [json.loads((ROOT / ref["path"]).read_text()) for ref in manifest["clients"]]
module_spec = importlib.util.spec_from_file_location("policy_view", ROOT / "apoly/policy_bound_search_393.py")
policy_view = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(policy_view)
meta = policy_view.verify(VIEW)
assert meta["configuration"] == CONFIG

paths = ["AGENTS.md", "benchmark-halo-protocol.md", "search-current.json", "search-manual.md", CONFIG,
         "benchmark-clients/manifest.json", "apoly/current_atlas_search_389.py",
         "apoly/policy_bound_search_393.py", "apoly/theory368_search.py",
         "apoly/theory368_live_search_current.py", "campaign-code/theory361/run-python.sh",
         "theory368-search-revision-dependencies.json", config["data_dependency"]["path"],
         config["source_context_manifest"], "theory406-source-context-manifest-v1.json"]
paths += list(config["data"].values())
paths += [config[key]["path"] for key in ["current_written_atlas", "current_written_grammar", "root_input_versions"]]
paths += [config["reviewed_frontier"]["manifest"]["path"], config["reviewed_frontier"]["current_receiver_qualifications"]["path"]]
paths += [ref["path"] for ref in config["reviewed_frontier"]["operator_dependencies"]]
paths += [ref["path"] for ref in manifest["clients"]]
paths = sorted(set(paths))
pins = [pin(path) for path in paths]
view_checks = []
for row in pins:
    if row["path"] in ["AGENTS.md", "search-current.json", "search-manual.md"]:
        continue
    candidate = VIEW / row["path"]
    assert candidate.is_file(), "Missing retained-view dependency: " + row["path"]
    assert hashlib.sha256(candidate.read_bytes()).hexdigest() == row["sha256"], "Stale retained view: " + row["path"]
    view_checks.append(row["path"])
for section in ["current_written_atlas", "current_written_grammar", "data_dependency", "root_input_versions"]:
    assert config[section] == pin(config[section]["path"])
for section in ["manifest", "current_receiver_qualifications"]:
    assert config["reviewed_frontier"][section] == pin(config["reviewed_frontier"][section]["path"])
for row in config["reviewed_frontier"]["operator_dependencies"]:
    assert row == pin(row["path"])
for path in ["search-current.json", "search-manual.md", "benchmark-clients/manifest.json"] + [ref["path"] for ref in manifest["clients"]]:
    target = OUT / "snapshots" / path
    target.parent.mkdir(parents=True, exist_ok=True)
    assert not target.exists()
    target.write_bytes((ROOT / path).read_bytes())
write("retained-view-verification-v1.json", dict(metadata=meta, metadata_pin=pin(VIEW / ".policy-search-view.json"),
      exact_current_dependencies_checked=view_checks, all_match=True, view_writes=False,
      historical_policy_is_verification_data_only=True, automatic_promotions=0))
write("baseline-pins-v1.json", dict(baseline_commit=BASE, initial_worktree_clean=True,
      initial_head_checked_read_only=True, configuration=CONFIG, pins=pins, automatic_promotions=0,
      policy_view=str(VIEW), blind_exclusions=["Theory407 scope and expected conclusions", "planning/after-theory406",
      "Theory407 source suggestions", "../poly-assist content", "new Theory407 research"]))
write("empty-given-v1.json", [])

probes = [("backend-info", ["info"])]
for spec in specs:
    cid = spec["client_id"]
    for obligation in spec["hard_obligations"]:
        probes.append((cid + "--grammar--" + obligation["id"], ["grammar", "--output-sort", obligation["expected_type"], "--limit", "4"]))
    probes.append((cid + "--grammar-target", ["grammar", "--output-sort", spec["target_interface"], "--limit", "4"]))
    query = " ".join([spec["stress_test"]] + [item["expected_type"] for item in spec["hard_obligations"]])
    probes.append((cid + "--reviewed-spec-query", ["query", query, "--reviewed-only", "--limit", "4"]))
write("prospective-questions-v1.json", dict(baseline_commit=BASE, question_source="standing v31 client specification only",
      probes=[dict(id=name, search_argv=args) for name, args in probes],
      bounds=dict(exact_output_sort=True, target_probe_kind="declaration only; no interface enumeration", grammar_limit=4, target_declaration_limit=4, reviewed_query_limit=4,
      explicit_inputs=[], native_execution=False, native_checker_calls=0, per_command_seconds=180),
      non_claims=["exhaustive route search", "native interface absence", "mathematical impossibility", "global client discharge"], automatic_promotions=0))
base = ["python3", "-B", "apoly/policy_bound_search_393.py", "run", "--directory", str(VIEW), "--"]
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    futures = [pool.submit(run, name, base + args) for name, args in probes]
    results = [future.result() for future in futures]
write("command-index-v1.json", dict(commands=[dict(id=row["id"], path="commands/"+row["id"]+".json", returncode=row["returncode"]) for row in results],
      all_commands_completed=True, automatic_promotions=0))
assert all(row["returncode"] == 0 for row in results)
assert [pin(path) for path in paths] == pins, "A pinned baseline input changed during the run"
print("Blind probes complete; awaiting result adjudication and seal.", flush=True)
