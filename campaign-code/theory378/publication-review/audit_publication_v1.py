"""Independent read-only audit of the final Theory378 publication."""
from pathlib import Path
from hashlib import sha256
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "apoly"))
from federated_atlas import manifest_chain, canonical
from theory253_global_index import grammar_chain, coordinate_chain


def read(path):
    return json.loads((ROOT / path).read_bytes())


def digest(value):
    return sha256(canonical(value).encode("ascii")).hexdigest()


def pin(path):
    raw = (ROOT / path).read_bytes()
    return {"path": path, "bytes": len(raw), "sha256": sha256(raw).hexdigest()}


checks = {}
errors = []
seen_pins = set()


def check(name, value):
    checks[name] = bool(value)


def walk(value, location):
    if isinstance(value, dict):
        if {"path", "bytes", "sha256"} <= value.keys():
            expected = {key: value[key] for key in ("path", "bytes", "sha256")}
            key = tuple(expected.values())
            if key not in seen_pins:
                try:
                    if pin(value["path"]) != expected:
                        errors.append({"location": location, "error": "pin mismatch", "pin": expected})
                except OSError as exc:
                    errors.append({"location": location, "error": str(exc), "pin": expected})
                seen_pins.add(key)
        for key, item in value.items():
            walk(item, location + "/" + key)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            walk(item, location + "/" + str(index))


cfg = read("theory378-search-current-v1.json")
publication = read("theory378-scoped-math-publication-v1.json")
records = read("atlas-deltas/theory378/reviewed-records-v1.json")["records"]
admission = read("campaign-code/theory378/root/scoped-math-admission-v1.json")
registry = read("atlas-deltas/theory378/checked-source-services-v1.json")
check("current_config_exact_alias", (ROOT / "search-current.json").read_bytes() == (ROOT / "theory378-search-current-v1.json").read_bytes())
check("current_manual_exact_alias", (ROOT / "search-manual.md").read_bytes() == (ROOT / "theory378-search-manual-v1.md").read_bytes())
check("selected_records_preserved", records == read("campaign-code/theory378/root/selected-records-input-v1.json")["records"])
check("thirty_unique_records", len(records) == len({row["id"] for row in records}) == 30)
check("all_written_guarded", all(row["record_kind"] == "scoped-result" and not row["semantic_executable"] and row["native_ports"] == 0 and not row["full_parent_closed"] and row["automatic_promotions"] == 0 for row in records))
check("all_admission_digests", {row["id"]: row["record_sha256"] for row in admission["decisions"]} == {row["id"]: sha256(json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest() for row in records})
services = {row["id"] for row in registry["services"]}
check("all_eight_services_linked", len(services) == 8 and services == {service for row in records for service in row["callable_services"]})
check("eight_services_no_native_ports", all(not row["native_source_port"] and row["automatic_promotions"] == 0 for row in registry["services"]))
check("native_runtime_unchanged", cfg["runtime_revision"]["native_rules"] == 427 and cfg["runtime_revision"]["native_interfaces"] == 439 and publication["new_native_rules"] == publication["new_native_interfaces"] == 0)
check("separately_callable_count", cfg["checked_source_services"]["services"] == publication["new_checked_services"] == 8)
check("existing_degree_two_service_unchanged", cfg["integral_degree_two_service"] == read("theory377-search-current-v1.json")["integral_degree_two_service"])
check("policy_bound_route_explicit", cfg["policy_bound_native_search"]["isolated_explicit_view"] and cfg["policy_bound_native_search"]["live_root_native_policy_rejection_preserved"])

for path in ["theory378-scoped-math-publication-v1.json", "theory378-search-current-v1.json", "atlas-deltas/theory378/reviewed-records-v1.json", "campaign-code/theory378/root/reviewed-mathematics-freeze-v1.json", "atlas-deltas/theory378/checked-source-services-v1.json", "campaign-code/theory378/root/checked-service-admission-v1.json", "theory378-work-evidence-manifest-v1.json", "theory378-source-context-manifest-v1.json", "halo-deltas/theory378/manifest.json", "campaign-code/theory378/trajectory/manifest-v1.json", "campaign-code/theory378/trajectory/model-card-v1.json"]:
    walk(read(path), path)

chain, base = manifest_chain(ROOT, cfg["current_written_atlas"]["path"])
target = json.loads(base.read_bytes())
collections = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
for entry in chain:
    manifest = entry["data"]
    for collection in collections:
        meta = manifest["collections"][collection]
        assert len(target[collection]) == meta["parent_length"], (entry["path"], collection)
        raw = (ROOT / manifest["deltas"][collection]["path"]).read_bytes()
        assert sha256(raw).hexdigest() == manifest["deltas"][collection]["file_sha256"]
        for line in raw.splitlines():
            row = json.loads(line)
            assert row["collection"] == collection and row["ordinal"] == len(target[collection])
            target[collection].append(row["payload"])
        assert len(target[collection]) == meta["target_length"]
    target = dict(manifest["top_level_overlay"], **{key: target[key] for key in collections})
check("atlas_final_semantic_digest", digest(target) == chain[-1]["data"]["target_semantic_digest"])
check("atlas_final_collection_digests", all(digest(target[key]) == chain[-1]["data"]["collections"][key]["target_collection_digest"] for key in collections))
check("atlas_counts_match_publication", {key: len(target[key]) for key in collections} == publication["global_counts"])
check("atlas_ids_unique", all(len({row["id"] for row in target[key]}) == len(target[key]) for key in collections))
current_nodes = [row for row in target["nodes"] if row.get("lineage") == "theory378"]
check("atlas_all_selected_and_no_native_construction", {row["id"] for row in current_nodes} == {row["id"] for row in records} and all(row["executor"] is None and not row["semantic_executable"] for row in current_nodes))
grammar, _ = grammar_chain(ROOT, cfg["current_written_grammar"]["path"])
current_grammar = [row for row in grammar if row["id"].startswith("t378-written-")]
check("thirty_written_grammar_contracts_only", len(current_grammar) == 30 and all(not row["semantic_executable"] and row["native_binding"] is None and row["automatic_promotions"] == 0 for row in current_grammar))
coordinates, _ = coordinate_chain(ROOT, cfg["current_written_coordinates"]["path"])
check("eight_new_coordinates", len([row for row in coordinates if row["id"].startswith("t378-coordinate-")]) == 8)
lib = read(cfg["reviewed_frontier"]["manifest"]["path"])
counts = [(len(read(row["records"]["path"])["records"]), read(row["records"]["path"])["mathematical_results"]) for row in lib["libraries"]]
check("cumulative_reviewed_counts", sum(pair[0] for pair in counts) == publication["cumulative_reviewed_records"] and sum(pair[1] for pair in counts) == publication["cumulative_scoped"] and sum(pair[0] - pair[1] for pair in counts) == publication["cumulative_pending"])
runtime = read("campaign-code/theory378/review-runtime/public-installation/receipt-v1.json")
check("frozen_runtime_test_receipt_pass", runtime["status"] == "PASS" and runtime["all_implementation_pins_match_mathematical_review"] and runtime["automatic_promotions"] == 0)
model = read("campaign-code/theory378/trajectory/model-card-v1.json")
check("trajectory_no_training_or_ranking_promotion", not model["training"] and not model["learned_inference"] and not model["ranking_gain_claimed"] and model["admissible_training_ESS"] == 0)
report = {"schema": "Theory378IndependentPublicationAudit-v1", "status": "PASS" if all(checks.values()) and not errors else "FAIL", "checks": checks, "errors": errors, "unique_pins_verified": len(seen_pins), "publication": pin("theory378-scoped-math-publication-v1.json"), "configuration": pin("theory378-search-current-v1.json"), "scope": "Published mathematics, chain/count integrity, evidence pins and authority boundaries. Reuses frozen runtime public testing; continuity/goal closure are separate root obligations."}
(OUT / "published-audit-v1.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(json.dumps({"status": report["status"], "checks": len(checks), "unique_pins_verified": len(seen_pins), "failed_checks": [key for key, value in checks.items() if not value], "errors": errors}, indent=2))
