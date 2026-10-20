"""Bounded actual-config review commands; writes only this review directory."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUT = HERE / "configured-runs-v1"
CONFIG = "theory441-search-current-v1.json"
MANUAL = "theory441-search-manual-v1.md"


def pin(path):
    p = ROOT / path
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b),
                sha256=hashlib.sha256(b).hexdigest())


def command(label, argv, expected=0):
    cfg = pin(CONFIG)
    manual = pin(MANUAL)
    p = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=360,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    stdout = OUT / (label + ".stdout.json")
    stderr = OUT / (label + ".stderr.txt")
    stdout.write_text(p.stdout)
    stderr.write_text(p.stderr)
    record = dict(label=label, argv=argv, expected_exit=expected, exit_code=p.returncode,
                  stdout=pin(stdout), stderr=pin(stderr), configuration=cfg, manual=manual,
                  configuration_unchanged=pin(CONFIG)==cfg, manual_unchanged=pin(MANUAL)==manual)
    (OUT / (label + ".command.json")).write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps(dict(label=label, code=p.returncode)), flush=True)
    assert p.returncode == expected, record
    assert record["configuration_unchanged"] and record["manual_unchanged"]
    return record


def retrieval():
    # The five new gets and five current qualification gets share one exact
    # configured owner. This is the same owner.get called by the documented CLI.
    # Match direct-script import resolution; importing the apoly package would
    # unnecessarily initialize its unrelated symbolic core.
    sys.path.insert(0, str(ROOT / "apoly"))
    from reviewed_frontier_qualified_435 import QualifiedReviewedFrontier
    cfg = json.loads((ROOT / CONFIG).read_bytes())
    new = json.loads((ROOT / "atlas-deltas/theory441/reviewed-records-v1.json").read_bytes())["records"]
    quals = json.loads((ROOT / "campaign-code/theory441/root/receiver-qualifications-v2.json").read_bytes())["qualifications"]
    owner = QualifiedReviewedFrontier(cfg, root=ROOT)
    try:
        gets = {r["id"]: owner.get(r["id"]) for r in new}
        qualified = {r["record_id"]: owner.get(r["record_id"]) for r in quals}
        owner.verify()
        result = dict(schema="Theory441ConfiguredBatchGet-v1",
                      configuration=pin(CONFIG), owner=pin("apoly/reviewed_frontier_qualified_435.py"),
                      new_records=gets, qualified_records=qualified, automatic_promotions=0,
                      scope="Reusable actual configured public owner.get; no alternate retrieval implementation.")
        p = OUT / "batch-get.stdout.json"
        p.write_text(json.dumps(result, indent=2)+"\n")
        print(json.dumps(dict(label="batch-get", new=len(gets), qualified=len(qualified))), flush=True)
    finally:
        owner.close()
    command("reviewed-query", ["python3", "apoly/reviewed_frontier_qualified_435.py",
                              "--config", CONFIG, "query", "Theory441", "--limit", "12"])


def services():
    prefix = ["python3", "apoly/checked_source_service_context_429.py", "--config", CONFIG, "execute"]
    for short, sid, stem, hostile in [
        ("k3", "t441-k3-polarization-theta-checked-v1",
         "campaign-code/theory441/k3-source/requests-v2/", "bool-kernel.json"),
        ("octic", "t441-octic-partition-cycle-checked-v1",
         "campaign-code/theory441/octic/requests/", "boolean-target.json"),
    ]:
        changed = "changed.json" if short == "k3" else "changed-partition-h.json"
        for label, filename, code in [("positive", "positive.json", 0),
                                      ("changed", changed, 0),
                                      ("hostile", hostile, 2)]:
            command(short + "-" + label, [*prefix, sid, "--input", stem+filename], code)
    command("transport-duplicate", [*prefix, "t441-k3-polarization-theta-checked-v1",
            "--input", "campaign-code/theory441/k3-source/requests-v2/duplicate.json"], 2)


def combined():
    prefix = ["python3", "campaign-code/theory440/runtime/split_route_v1.py", "run",
              "--config", CONFIG, "--directory",
              "/home/ogi-agent/github/poly_complex-theory439-independent-v2", "--"]
    for label, args in [
        ("combined-info", ["info"]),
        ("combined-query", ["query", "Theory441", "--limit", "4"]),
        ("combined-reviewed-query", ["query", "Theory441", "--reviewed-only", "--limit", "12"]),
    ]:
        command(label, [*prefix, *args])


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    {"retrieval": retrieval, "services": services, "combined": combined}[sys.argv[1]]()
