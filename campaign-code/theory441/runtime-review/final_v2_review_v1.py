"""Narrow final metadata and actual v2 routing review."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
import subprocess

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUT = HERE / "final-v2-runs-v1"
CONFIG = "theory441-search-current-v2.json"
MANUAL = "theory441-search-manual-v2.md"


def pin(p):
    p = ROOT / p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b),
                sha256=hashlib.sha256(b).hexdigest())


def read(p):
    return json.loads((ROOT / p).read_bytes())


def run(item):
    label, argv = item
    p = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=180,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    stdout, stderr = OUT/(label+".stdout.json"), OUT/(label+".stderr.txt")
    stdout.write_text(p.stdout)
    stderr.write_text(p.stderr)
    r = dict(label=label, argv=argv, exit_code=p.returncode,
             stdout=pin(stdout), stderr=pin(stderr))
    (OUT/(label+".command.json")).write_text(json.dumps(r, indent=2)+"\n")
    assert p.returncode == 0, r
    print(json.dumps(dict(label=label, code=0)), flush=True)
    return r, json.loads(p.stdout)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cfgpin, manualpin = pin(CONFIG), pin(MANUAL)
    assert cfgpin["sha256"] == "8ad5188c3595844742d263df980e187936b62a450e37c0fc02c6aa7f2dcc563e"
    assert manualpin["sha256"] == "73c1de78c56fe154965a92ce04731242f932f449c2f31961f60837eb36f61307"
    v1, v2 = read("theory441-search-current-v1.json"), read(CONFIG)
    allowed = {"schema", "documentation_revision", "immutable_configuration", "immutable_manual",
               "manual", "previous_documentation_configuration", "current_runtime_validation",
               "current_configuration_verification_pending", "status", "runtime_overlay_command"}
    changed = {k for k in set(v1)|set(v2) if v1.get(k) != v2.get(k)}
    assert changed == allowed
    assert {k:v for k,v in v1.items() if k not in allowed} == {k:v for k,v in v2.items() if k not in allowed}
    stagepath = HERE.parent/"runtime/final-config-v2/stage-manifest.json"
    stage = read(stagepath)
    assert set(stage["changed_configuration_keys"]) == changed
    assert stage["configuration"] == cfgpin and stage["manual"] == manualpin
    assert all(pin(r["path"]) == r for r in stage["input_pins"])
    previous = pin(HERE/"configured-public-review-v1.json")
    assert v2["current_runtime_validation"] == previous
    assert v2["current_configuration_verification_pending"] is False
    aliases = read(HERE/"configured-static-v1.json")["alias_inputs"]
    assert all(pin(r["path"]) == r for r in aliases)
    commands = [
        ("exact-get", ["python3","apoly/reviewed_frontier_qualified_435.py","--config",CONFIG,
                       "get","t441-k3-actual-one-three-polarization"]),
        ("changed-octic", ["python3","apoly/checked_source_service_context_429.py","--config",CONFIG,
                           "execute","t441-octic-partition-cycle-checked-v1","--input",
                           "campaign-code/theory441/octic/requests/changed-partition-h.json"]),
        ("combined-reviewed-query", ["python3","campaign-code/theory440/runtime/split_route_v1.py",
                                     "run","--config",CONFIG,"--directory",
                                     "/home/ogi-agent/github/poly_complex-theory439-independent-v2",
                                     "--","query","Theory441","--reviewed-only","--limit","12"])]
    with ThreadPoolExecutor(max_workers=3) as executor:
        receipts = list(executor.map(run, commands))
    got = {r["label"]:out for r,out in receipts}
    assert got["exact-get"] == read(HERE/"configured-runs-v1/batch-get.stdout.json")["new_records"]["t441-k3-actual-one-three-polarization"]
    service = got["changed-octic"]
    oldservice = read(HERE/"configured-runs-v1/octic-changed.stdout.json")
    assert service["configuration"]["sha256"] == cfgpin["sha256"]
    assert {k:v for k,v in service.items() if k!="configuration"} == {k:v for k,v in oldservice.items() if k!="configuration"}
    combined = got["combined-reviewed-query"]
    assert combined["configuration"] == combined["reviewed_configuration"] == cfgpin
    assert combined["inherited_configuration"] == pin("theory439-search-current-v2.json")
    assert combined["inherited_execution"] is None
    assert combined["review_mode"] == "root-admitted" and combined["automatic_promotions"] == 0
    assert combined["new_filesystem_view_created"] is False
    oldcombined = read(HERE/"configured-runs-v1/combined-reviewed-query.stdout.json")
    assert combined["result"] == oldcombined["result"]
    assert pin(CONFIG) == cfgpin and pin(MANUAL) == manualpin
    assert all(pin(r["path"]) == r for r in aliases)
    review = dict(
        schema="Theory441FinalV2RuntimeReview-v1", status="PASS-FINAL-V2-NARROW-ROUTING",
        automatic_promotions=0, configuration=cfgpin, manual=manualpin,
        configured_v1_review=previous, final_stage=pin(stagepath),
        changed_configuration_keys=sorted(changed),
        native_source_written_service_inputs_exactly_unchanged=True,
        actual_v2_commands=[r for r,_ in receipts],
        exact_get_identical=True, changed_service_arithmetic_and_context_identical=True,
        combined_reviewed_result_identical=True,
        inherited_configuration=pin("theory439-search-current-v2.json"),
        aliases_unchanged=True, new_filesystem_view_created=False,
        heavy_nonreviewed_query_not_replayed="Already passed actual v1; exact runtime and all computational inputs remain unchanged.",
        findings=[], additional_substantive_effort_units_for_v1_and_v2=2,
        additional_paper_to_execution_units=0,
        effort_measurement="Retrospective relative estimate, not elapsed-time telemetry; excludes waiting and manifest administration.")
    target = HERE/"final-v2-runtime-review-v1.json"
    target.write_text(json.dumps(review,indent=2)+"\n")
    effort = dict(schema="Theory441SubagentSubstantiveEffortEstimate-v2",
                  automatic_promotions=0, previous_estimate=pin(HERE/"effort-estimate-v1.json"),
                  additional_completed_block="Actual configured441 v1 runtime adjudication and narrow finalv2 routing",
                  additional_substantive_units=2, additional_paper_to_execution_units=0,
                  substantive_total=41, conservative_paper_to_execution_total=14,
                  conservative_fraction=14/41, broader_source_research_and_implementation_total=21,
                  no_double_count="Earlier prebinding3 remains in v1 denominator; this additive2 covers only subsequent configured v1/v2 work.",
                  measurement="Retrospective relative estimate; no measured-time or precision claim. Waiting, prose polishing and manifest administration excluded.",
                  native_composition=0)
    (HERE/"effort-estimate-v2.json").write_text(json.dumps(effort,indent=2)+"\n")
    files = [Path(__file__), target, HERE/"effort-estimate-v2.json",
             HERE/"configured-manifest-v1.json", stagepath,
             *sorted(p for p in OUT.iterdir() if p.is_file())]
    manifest = dict(schema="Theory441FinalRuntimeReviewManifest-v1", automatic_promotions=0,
                    files=[pin(p) for p in files])
    (HERE/"final-runtime-manifest-v1.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print(json.dumps(dict(review=pin(target), status=review["status"],
                          manifest=pin(HERE/"final-runtime-manifest-v1.json"))))


if __name__ == "__main__":
    main()
