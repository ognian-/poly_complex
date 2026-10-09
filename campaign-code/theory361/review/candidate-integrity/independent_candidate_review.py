"""Bounded static review of a guarded question view; no constructors/admissions."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": path, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def write_new(name, obj):
    with (OUT / name).open("x") as stream:
        json.dump(obj, stream, indent=2, sort_keys=True)
        stream.write("\n")


checks = []


def check(name, condition, detail=None):
    checks.append({"name": name, "passed": bool(condition), "detail": detail})


candidate_path = "theory361-projector-successor-candidate.json"
candidate = read(candidate_path)
publication_path = "theory361-projector-candidate-publication.json"
publication = read(publication_path)
candidate_config_path = "theory361-search-projector-candidate.json"
candidate_config = read(candidate_config_path)
default_config_path = "theory361-search-current-v2.json"
default_config = read(default_config_path)
manifest_path = "atlas-deltas/theory361-projector-candidate/atlas/manifest.json"
manifest = read(manifest_path)
packet_path = "campaign-code/theory361/cm-projector-probe/advisory-packet-v1.json"
packet = read(packet_path)
probe_manifest_path = "campaign-code/theory361/cm-projector-probe/manifest-v1.json"
probe_manifest = read(probe_manifest_path)
proposal_path = "campaign-code/theory361/cm-projector-probe/question-proposal-v1.json"
proposal = read(proposal_path)
scope_path = "campaign-code/theory361/execution-scope.json"
scope = read(scope_path)
questions = {row["commitment_id"]: row for row in scope["questions"]}
prospective_path = "campaign-code/theory361/cm-projector-probe/prospective-current-query-receipt-v1.json"
prospective = read(prospective_path)
proof_path = "campaign-code/theory361/cm-projector-probe/projector-proof-v1.md"
proof = (ROOT / proof_path).read_text()
guard_ids = {row["commitment_id"] for row in packet["guard_only_parent_receipts"]}
parent_ids = set(candidate["parents"])
all_ids = parent_ids | guard_ids
extra_guard_ids = guard_ids - parent_ids

check("full63 opening questions", len(questions) == 63)
check("seven frozen candidate parents", len(parent_ids) == 7)
check("all nine packet parents registered", len(all_ids) == 9 and all_ids <= questions.keys())
check("two additional guard-only parents", extra_guard_ids == {
    "hodge-cubic329-target-membership", "compiler-global-retained-choice"})
check("candidate status and no execution", candidate["status"] == "candidate"
      and candidate["semantic_executable"] is False and candidate["automatic_promotions"] == 0)
check("packet no authoritative admission", packet["no_authoritative_admission"] is True
      and packet["all_broad_parents_closed"] is False and packet["automatic_promotions"] == 0)
check("publication no math or native admission", publication["mathematical_admissions"] == 0
      and publication["new_native_ports"] == 0 and publication["automatic_promotions"] == 0)
expected_counts = {"nodes": 1, "edges": 7, "higher_cells": 0,
                   "proof_routes": 0, "residual_signatures": 1}
check("publication exact candidate counts", publication["new_counts"] == expected_counts)
check("candidate parent is current admitted view", manifest["parent_manifest"]
      == default_config["data"]["atlas"])
check("same backend grammar coordinates registry", candidate_config["backend"] == default_config["backend"]
      and candidate_config["entrypoint"] == default_config["entrypoint"]
      and all(candidate_config["data"][key] == default_config["data"][key]
              for key in ("grammar", "coordinates", "registry")))

pin_results = []
for frozen in probe_manifest["files"] + proposal["pins"] + [probe_manifest["root_accepted_question_pin"]]:
    actual = pin(frozen["path"])
    ok = actual["sha256"] == frozen["sha256"] and actual["bytes"] == frozen["bytes"]
    pin_results.append({"frozen": frozen, "observed": actual, "same": ok})
check("all probe file input and candidate raw pins unchanged", all(row["same"] for row in pin_results), len(pin_results))
for key in ("candidate", "config", "selectable_atlas", "parent"):
    frozen = publication[key]
    actual = pin(frozen["path"])
    check("publication pin " + key, actual["sha256"] == frozen["sha256"])

rows_by_collection = {}
for collection, record in manifest["deltas"].items():
    actual = pin(record["path"])
    rows = [json.loads(line) for line in (ROOT / record["path"]).read_text().splitlines()]
    rows_by_collection[collection] = [row["payload"] for row in rows]
    check("delta bytes " + collection, actual["sha256"] == record["file_sha256"])
    check("delta size " + collection, len(rows) == record["record_count"] == expected_counts[collection]
          == manifest["collections"][collection]["delta_length"])
node = rows_by_collection["nodes"][0]
check("node is guarded candidate", node["id"] == candidate["candidate_id"]
      and node["status"] == "candidate" and node["semantic_executable"] is False
      and node["guards"] == candidate["guards"] and node["automatic_promotions"] == 0)
edges = rows_by_collection["edges"]
check("all and only seven guarded candidate edges", {edge["target"] for edge in edges}
      == {"t361-question-" + identifier for identifier in parent_ids}
      and all(edge["source"] == candidate["candidate_id"]
              and edge["guards"] == candidate["guards"] and edge["automatic_promotions"] == 0
              and edge["kind"] == "guarded research question; no transferred theorem" for edge in edges))
base_nodes = {json.loads(line)["payload"]["id"] for line in
              (ROOT / "atlas-deltas/theory361/atlas/nodes.jsonl").read_text().splitlines()}
check("all candidate edge targets actually materialized", all(edge["target"] in base_nodes for edge in edges))
check("residual open and literal completion", rows_by_collection["residual_signatures"][0]["status"] == "open"
      and rows_by_collection["residual_signatures"][0]["kernel"] == candidate["completion_test"])
check("all CP1 through CP9 preserved in packet", [row["id"].split("-")[0]
      for row in packet["literal_tests"]] == ["CP" + str(i) for i in range(1, 10)])
check("CP5 through CP9 remain pending", all(row["pending"] is True for row in packet["literal_tests"][4:]))
check("prospective queries explicitly unexecuted", prospective["executed"] is False
      and prospective["native_checker_calls"] == 0 and prospective["automatic_promotions"] == 0)
check("complete scoped Hodge proof read", proof.startswith("#") and "(9)" in proof
      and "actual E" in proof and "standing" in proof and len(proof.encode()) == pin(proof_path)["bytes"])

parent_receipts = []
for identifier in sorted(all_ids):
    old = questions[identifier]
    parent_receipts.append({
        "commitment_id": identifier,
        "attachment_role": "candidate-view-parent" if identifier in parent_ids else "additional-guard-only-receipt",
        "original_full_question": old["question"],
        "original_completion_test": old["completion_test"],
        "original_registered_next_action": old["original_registered_next_action"],
        "inherited_current_next_action": old["next_action"],
        "parent_status": "pending; no root parent closure or candidate theorem promotion",
        "candidate_pin": pin(candidate_path),
        "complete_packet_pin": pin(packet_path),
        "literal_tests_to_preserve": packet["literal_tests"],
        "required_residuals_to_preserve": packet["required_residuals"],
        "candidate_next_actions_to_preserve": candidate["next_actions"],
        "candidate_completion_test_to_preserve": candidate["completion_test"],
        "guards_to_preserve": candidate["guards"],
        "watch_inputs_to_preserve": candidate["watch_inputs"],
        "prospective_queries_to_preserve": prospective["questions"],
        "authority": "independent bounded continuity advice; root alone integrates successor/ledger",
    })

write_new("successor-obligations-v1.json", {
    "schema": "Theory361ProjectorSuccessorPreservationAdvice-v1",
    "automatic_promotions": 0,
    "authority": "advisory static continuity reconstruction; no mathematical admission",
    "parent_receipts": parent_receipts,
    "frozen_view_parent_edges": 7,
    "extra_guard_only_receipts": 2,
    "new_full_commitments": 0,
    "literal_test_count": 9,
    "candidate_completion_test": candidate["completion_test"],
    "next_actions": candidate["next_actions"],
    "complete_candidate": candidate,
    "complete_advisory_packet": packet,
    "no_final_successor_validation_claim": "Successor scope and final ledger integration are owned by root and had not been written at review time.",
})

receipt = {
    "schema": "Theory361CandidateViewIndependentIntegrity-v1",
    "observed_at_utc": datetime.now(timezone.utc).isoformat(),
    "automatic_promotions": 0,
    "authority": "bounded static pin/schema/continuity review plus written mathematical skepticism; no root admission or kernel proof",
    "checks": checks,
    "passed": all(row["passed"] for row in checks),
    "probe_raw_pin_checks": pin_results,
    "inputs": [pin(path) for path in [candidate_path, publication_path, manifest_path,
                candidate_config_path, default_config_path, packet_path, probe_manifest_path,
                proposal_path, scope_path, prospective_path, proof_path,
                "campaign-code/theory361/cm-projector-probe/scoped-hodge-question-proposal-v1.json",
                "campaign-code/theory361/cm-projector-probe/source-crosschecks-v1.json",
                "campaign-code/theory361/review/candidate-integrity/independent_candidate_review.py"]],
    "no_execution_replay": {"native_checker_calls": 0, "CLI_commands": 0,
                            "old_math_reconstruction_runs": 0},
    "mathematical_review": {
        "graph": "AB graph intersection is transverse in X x M x X using independent outer coordinates, then degree-nine pushforward; reverse BA is not nineDelta_M.",
        "Chow": "epsilon_i have codimension three; off-diagonal middle powers push to zero and diagonal degree is three. q idempotence uses the exact AB identity. No cohomological-to-Chow promotion inferred.",
        "field": "Target deck automorphism preserves the hyperplane class and cancels in unmarked p/q; chosen graph and CM marking stay over K. Q centers retain the Artin factor.",
        "blowup": "The displayed codimension-two exceptional inverse carries the minus sign from the complex normal O(-1); products by test varieties permit motive use under the stated standard blowup import.",
        "HS": "Rank-ten type (2,1)+(1,2) image cannot contain the rank-two (3,0)+(0,3) constituent. Rational polarized semisimplicity gives an unmarked five-V Hodge isomorphism; no exact Chow or marked integral realization follows.",
        "scoped_Hodge": "For this CM E, actual diagonal/rho divisors span all n-squared (1,1) directions; balanced wedges factor for arbitrary finite n. Rational cycle classes spanning the complex (p,p) space give a rational basis. Algebraic blowup maps and degree9^r transfer prove only literal X^r x E^s rational algebraicity under the stated imports.",
        "limits": "No actual 10x74/74x10 marked matrices, prime-three saturation, affine MHS splitting, native84 seam fillings, exact Chow five-factor lift or standing octic/cubic329/KS bridge supplied.",
        "conclusion": "No evident receiver-local break found in the written bounded argument under its explicit imported foundations; this remains advisory and root-unpromoted.",
    },
    "documentary_cautions": [
        {"location": "question-proposal-v1.json premises_to_check",
         "issue": "Frozen proposal labels ambient M x X x X; actual AB proof consistently uses X x M x X.",
         "remedy": "Retain a coordinate-order clarification in root integration; preserve original frozen bytes."},
        {"location": "theory361-search-projector-candidate.json documentation_revision.manual_snapshot",
         "issue": "Snapshot field names immutable Theory361 manual V1; actual global/default manual V2 documents candidate recipe.",
         "remedy": "Use an additive operator-documentation mapping/receipt; do not reinterpret V1 as having the V2 recipe."},
        {"location": "source-crosschecks-v1.json",
         "issue": "External references are precise bibliographic crosschecks with URLs/access time, not local version-pinned foundation proofs.",
         "remedy": "Keep imported foundations explicit and distinct from receiver-local written reconstruction and formal verification."},
    ],
    "primary_references_independently_opened": [
        {"url": "https://stacks.math.columbia.edu/tag/0B0H", "scope": "graph-defined general pullback and projection formula"},
        {"url": "https://stacks.math.columbia.edu/tag/0FFZ", "scope": "composition and distinct graph naming conventions"},
        {"url": "https://stacks.math.columbia.edu/tag/0AZC", "scope": "generic-field-degree proper pushforward"},
        {"url": "https://stacks.math.columbia.edu/tag/0FG9", "scope": "rational Chow idempotent objects"},
        {"url": "https://ems.press/content/serial-article-files/26216", "scope": "Vial section5 Theorem5.3 exact blowup inverse by identity principle"},
        {"url": "https://www.jmilne.org/math/xnotes/svhIP.pdf", "scope": "printedp519 Step1 powers of an elliptic curve; no general CM Hodge theorem used"},
    ],
    "root_owned_remaining_checks": "Execute the current candidate-view/prospective queries; preserve all nine receipts and literal actions in the full successor; root alone adjudicates mathematics and any theorem admission.",
}
write_new("candidate-integrity-receipt-v1.json", receipt)
assert receipt["passed"], [row for row in checks if not row["passed"]]
print(json.dumps({"passed": True, "checks": len(checks), "raw_pins": len(pin_results),
                  "candidate_parents": len(parent_ids), "all_packet_parents": len(all_ids),
                  "native_checker_calls": 0}))
