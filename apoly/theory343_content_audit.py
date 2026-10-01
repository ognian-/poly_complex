"""Delivery completeness checks, without replaying mathematical work.

The final validator freezes the mathematical/runtime inputs. This audit also
addresses the later lossless archive and append-only receipt clarifications.
It does not add a new theorem, held-out experiment, or promotion authority.
"""
import argparse
import gzip
import json
import subprocess
from collections import Counter
from hashlib import sha256

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory343_archive import ARCHIVE, MANIFEST, SOURCE, decoded


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {"path": path, "sha256": file_sha(ROOT / path)}


def check_pin(row):
    assert file_sha(ROOT / row["path"]) == row["sha256"], row["path"]


def inventory():
    paths = set()
    for base, pattern in ((ROOT, "theory343*"), (ROOT / "apoly", "theory343*.py"),
                          (ROOT / "tests", "test_theory343*.py"),
                          (ROOT / "search-examples", "t343-*.json"),
                          (ROOT / "evidence", "Theory343-work-*-v1.json")):
        paths.update(str(p.relative_to(ROOT)) for p in base.glob(pattern) if p.is_file())
    for directory in ("atlas-deltas/theory343", "halo-deltas/theory343",
                      "validation-captures/theory343"):
        paths.update(str(p.relative_to(ROOT)) for p in (ROOT / directory).rglob("*") if p.is_file())
    paths.update(f"work-{n}.md" for n in range(41043, 41063))
    paths.update((".gitignore", "search-current.json", "search-manual.md",
                  "global-relation-complex-roadmap.md", "env-lean/EnvLean/Theory343Core.lean"))
    paths.difference_update((SOURCE, "theory343-content-audit.json",
                            "theory343-committed-input-audit.json", "theory343-closure.json",
                            "theory343-closure.md"))
    return [pin(p) for p in sorted(paths)]


def build():
    validation = read("theory343-validation.json")
    assert validation["status"] == "passed" and validation["automatic_promotions"] == 0
    assert (validation["Python_tests"], len(validation["formal_kernels"]),
            validation["actual_CLI_recipes"]) == (51, 4, 26)
    for row in validation["source_pins"]:
        check_pin(row)
    capture = validation["full_capture"]
    check_pin(capture)
    raw = gzip.decompress((ROOT / capture["path"]).read_bytes())
    assert sha256(raw).hexdigest() == capture["uncompressed_sha256"]
    assert len(raw) == capture["uncompressed_bytes"]
    full = json.loads(raw)
    assert full["source_pins"] == validation["source_pins"]
    assert all(r["exit_code"] == 0 for r in full["tests"] + full["CLI"] + [full["formal_run"]])
    probes = json.loads(decoded())
    assert len(probes["events"]) == 13
    assert Counter(h["probe"]["status"] for h in probes["hostiles"]) == {"no-certificate": 4, "budget-stop": 4}
    publication = read("theory343-publication.json")
    specification = read("theory343-publication-spec.json")
    check_pin(publication["specification"])
    assert publication["work_addresses"] == len(specification["works"]) == 20
    assert specification["first_work"] == 41043
    assert publication["grammar_added"] == 13 and publication["coordinates_added"] == 10
    assert publication["grammar_total"] == 45522 and publication["coordinate_total"] == 1275
    assert read("search-current.json") == read("theory343-current-config.json")
    assert (ROOT / "search-manual.md").read_bytes() == (ROOT / "theory343-search-manual-snapshot.md").read_bytes()
    from theory343_interfaces import SPECS, engine
    runtime = engine([])
    assert (len(SPECS), len(runtime._rules), len(runtime._interfaces)) == (4, 342, 354)
    assert len(read("theory343-mechanism-contracts.json")["contracts"]) == 13
    adjudication = read("theory343-exploration-adjudication.json")
    central = read("theory343-source-adjudication.json")
    assert len(adjudication["cards"]) == 14 and len(central["contacts"]) == 12
    assert adjudication["all_selected_cards_root_read"] and central["all_returned_declarations_triaged"]
    blind = read("theory343-blind-halo.json")
    halo = read("theory343-conditioned-halo.json")
    check_pin(halo["blind"])
    assert len(blind["clients"]) == len(halo["clients"]) == 4
    assert sum(len(c["obligations"]) for c in halo["clients"]) == 15
    assert all(c["hard_gate_status"] == "unchanged-open" for c in halo["clients"])
    initial = read("theory343-exploration-initial-issuance.json")
    issued = read("theory343-exploration-execution-issuance.json")
    operational = read("theory343-exploration-operational-receipt.json")
    assert initial["future_343_visibility"] is False and initial["native_checker_calls"] == 0
    assert len(initial["requests"]) == 8 and len(issued["requests"]) == 4
    assert issued["native_checker_calls"] == 0 and len(issued["sketch_jobs"]) == 7
    assert operational["services_executed"]["feedback_v2_rounds"] == 2
    sources = read("theory343-source-audit.json")
    assert len(sources["files"]) == 9 and len(sources["passages"]) == 15
    for row in sources["files"]:
        check_pin(row)
    supplement = read("theory343-source-audit-supplement.json")
    check_pin(supplement["additional_direct_pin"])
    assert supplement["total_direct_file_pins"] == 10
    for row in read("theory343-delivery-audit.json")["clarifications"]:
        check_pin(row)
    policy = read("theory343-policy-clarification.json")
    assert (policy["raw_episodes"], policy["origin_group_count"],
            policy["guard_rejected_executions"], policy["zero_checker_budget_stops"]) == (21, 4, 4, 4)
    assert policy["training_enabled"] is policy["RL_enabled"] is False
    rows = inventory()
    for row in rows:
        if row["path"].endswith(".json"):
            value = read(row["path"])
            if isinstance(value, dict) and "automatic_promotions" in value:
                assert type(value["automatic_promotions"]) is int and value["automatic_promotions"] == 0, row["path"]
    result = dict(schema="Theory343ContentAudit-v1", status="passed", artifacts=rows,
                  validation_source_pins=len(validation["source_pins"]),
                  delivered_later_than_validation_inventory=[r for r in rows if r["path"] not in {p["path"] for p in validation["source_pins"]}],
                  counts=dict(works=20, grammar_added=13, coordinates_added=10, literal_services=4,
                              runtime_rules=342, runtime_interfaces=354, Python_tests=51,
                              Lean_kernels=4, actual_CLI=26, exploratory_cards=14, central_declarations=12),
                  mathematical_replays=0, held_out_claims=False, automatic_promotions=0,
                  authority="Delivery/pin audit only; later storage and receipt supplements checked separately, not retroactively counted in validation's initial inventory.")
    install("theory343-content-audit.json", json_data(result))
    print("PASS complete delivery inventory", len(rows), "artifacts", flush=True)


def committed():
    audit = read("theory343-content-audit.json")
    for row in audit["artifacts"] + [pin("theory343-content-audit.json")]:
        raw = subprocess.check_output(["git", "show", "HEAD:" + row["path"]], cwd=ROOT)
        assert sha256(raw).hexdigest() == row["sha256"], row["path"]
    from theory343_archive import committed as committed_validated
    committed_validated()
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    install("theory343-committed-input-audit.json", json_data(dict(
        schema="Theory343CommittedInputAudit-v1", status="passed", commit=head,
        content_audit=pin("theory343-content-audit.json"), exact_git_blobs=len(audit["artifacts"]) + 1,
        all_validated_inputs_committed=True, large_probe_source_losslessly_committed=True,
        automatic_promotions=0, authority="Committed-content/storage check, not a new mathematical claim.")))
    print("PASS complete committed delivery", head, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("build", "committed"))
    globals()[parser.parse_args().action]()
