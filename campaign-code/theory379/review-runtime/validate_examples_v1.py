"""Check newly admitted advertised examples and the newly explicit word-limit stop."""
import concurrent.futures
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CONFIG = "campaign-code/theory379/root/checked-service-test-config-v1.json"
OUT = HERE / "public-installation"


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


config_pin = pin(CONFIG)
config = json.loads((ROOT / CONFIG).read_text())
registry_pin = config["checked_source_services"]["manifest"]
registry = json.loads((ROOT / registry_pin["path"]).read_text())
new_ids = {item["id"] for item in json.loads((HERE / "case-freeze-v1.json").read_text())["families"]}
jobs = []
for row in registry["services"]:
    if row["id"] not in new_ids:
        continue
    for kind in ("positive", "changed"):
        jobs.append(dict(service=row["id"], label=row["id"]+"--advertised-"+kind, input=row[kind+"_example"], expected="checked-partial" if row["id"]=="initialized-reversible-tag" else "checked"))
jobs.append(dict(service="initialized-reversible-tag", label="initialized-reversible-tag--word-limit", input=pin("campaign-code/theory379/review-integral/tag-v2-wordcap-input.json"), expected="checked-partial"))


def execute(job):
    assert pin(job["input"]["path"]) == job["input"]
    command = [sys.executable, "apoly/checked_source_service.py", "--config", CONFIG, "execute", job["service"], "--input", job["input"]["path"]]
    started = time.monotonic()
    response = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, timeout=145)
    elapsed = time.monotonic()-started
    assert response.returncode == 0, (job["label"], response.stderr)
    output = json.loads(response.stdout)
    assert output["status"] == job["expected"], (job["label"], output["status"])
    assert not output["atlas_mutated"] and not output["native_source_port"] and output["automatic_promotions"] == 0
    if job["service"] == "rational-Gamma-marginal":
        assert output["output"]["component_count"] == 512
        assert not output["output"]["external_error_metadata_validated"]
    if job["label"].endswith("--word-limit"):
        assert output["output"]["stop_reason"]=="word-limit"
        assert output["output"]["prefix_only"] and not output["output"]["termination_claim"]
    out = OUT / (job["label"]+"-stdout.json")
    err = OUT / (job["label"]+"-stderr.txt")
    assert not out.exists() and not err.exists()
    out.write_text(response.stdout)
    err.write_text(response.stderr)
    return dict(job, status=output["status"], child_status=output["output"]["status"], seconds=elapsed, stdout=pin(out), stderr=pin(err))


with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    results = list(pool.map(execute, jobs))
assert pin(CONFIG)==config_pin and pin(registry_pin["path"])==registry_pin
receipt = dict(schema="Theory379AdvertisedExampleRuntimeReview-v1", status="PASS", config=config_pin, registry=registry_pin, invocations=len(results), old_service_invocations=0, corrected_cusp_512_component_examples=2, explicit_word_limit_preserved=True, results=results, automatic_promotions=0, native_source_ports_added=0)
path = OUT / "advertised-examples-v1.json"
assert not path.exists()
path.write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
print(json.dumps(dict(status="PASS", invocations=len(results))))
