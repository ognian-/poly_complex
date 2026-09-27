"""Opt-in positive-field reading, ordered roles, and explicit source-review gates.

No production defaults or source-to-native bindings are changed. Metadata
admission is deliberately distinct from a reviewed role and an exact probe.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

from atlas_search_driver_v2 import words
from atlas_search_driver_v3 import AtlasSearchQueryV3
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory274_search import mount
from theory275_search import positive
from theory275_search_matched import MatchedRoleContentDriver

DESIGN = "theory284-search-design.md"
CONFIG = "theory283-current-config.json"
BUDGET = {"hops": 1, "beam_width": 4, "top_per_channel": 2,
          "max_inputs": 2, "max_adapter_cost": 0, "max_adapter_hops": 1,
          "max_relaxed_axes": 0, "chart_candidates": 2}
QUESTIONS = [
    {"id": "double-shuffle", "receiver": "source-specific double-shuffle algebra and defect law",
     "required_tokens": ["shuffle", "stuffle", "double", "defect", "cocycle", "product"],
     "roles": [{"name": "algebra-receiver", "positive_tokens": ["shuffle", "stuffle", "algebra"]},
               {"name": "law-producer", "positive_tokens": ["defect", "cocycle", "product"]}],
     "origin": "historical-reopening; literal defining terms restored before query"},
    {"id": "shift-cancellation", "receiver": "Gamma(s)Gamma(s+1/2)Gamma(-s)/Gamma(s-1)",
     "required_tokens": ["gamma", "pole", "cancellation", "separation", "recurrence"],
     "roles": [{"name": "gamma-packet", "positive_tokens": ["gamma", "pole", "mellin"]},
               {"name": "reduction-producer", "positive_tokens": ["cancellation", "recurrence", "separation"]}],
     "origin": "new literal receiver; manually proposed after historical source-code inspection, before outcomes"},
]


def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    if isinstance(value, (set, frozenset)):
        return sorted(value)
    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]
    return value


def pin(path):
    return {"path": path, "sha256": file_sha(ROOT / path)}


def next_receipt(stem):
    index = 1
    while (ROOT / f"{stem}-{index:03d}.json").exists():
        index += 1
    return f"{stem}-{index:03d}.json"


def provenance(record, required):
    wanted = words(required)
    fields = {"label": record.label_tokens, "feature": record.feature_tokens,
              "route": record.route_tokens, "guard": record.guard_tokens}
    return {"id": record.id, "positive_matched": sorted(wanted & positive(record)),
            "guard_only_matched": sorted((wanted & record.guard_tokens) - positive(record)),
            "field_matches": {k: sorted(wanted & v) for k, v in fields.items()},
            "source_pointer": record.pointer, "status": record.status,
            "metadata_only": True, "mathematical_authority": None}


def source_role(record, role, question, review=None):
    """Fail closed for source-role promotion; absence of review is not falsity.

    Reviews are external manual attestations, never generated from tokens.
    Their binding covers the exact payload, role, question and receiver.
    This validates the attestation's scope, not its mathematical correctness.
    """
    out = {"record_id": record.id, "role": role["name"], "question": question["id"],
           "positive_role_tokens": sorted(positive(record) & words(role["positive_tokens"])),
           "source_role_supported": False, "native_binding": False, "automatic_promotions": 0}
    if not out["positive_role_tokens"]:
        return {**out, "disposition": "rejected-no-positive-role-content"}
    if review is None:
        return {**out, "disposition": "unreviewed-source-role"}
    pointer = record.pointer or {}
    expected = {"record_id": record.id, "role": role["name"], "question": question["id"],
                "receiver": question["receiver"], "payload_digest": pointer.get("payload_digest"),
                "source_digest": pointer.get("source_digest")}
    if not pointer or any(review.get(k) != v for k, v in expected.items()):
        return {**out, "disposition": "rejected-review-binding-mismatch"}
    if not review.get("reviewer") or not review.get("source_anchor") or not review.get("guards"):
        return {**out, "disposition": "rejected-incomplete-source-review"}
    classification = review.get("classification")
    allowed = {"reviewed-receiver", "reviewed-partial-producer", "reviewed-obstruction",
               "rejected-producer", "rejected-applicability"}
    if classification not in allowed:
        return {**out, "disposition": "rejected-unknown-review-class"}
    if "producer" in classification and classification != "rejected-producer" and "open" in record.status.lower():
        return {**out, "disposition": "rejected-open-record-as-producer"}
    return {**out, "disposition": classification,
            "source_role_supported": not classification.startswith("rejected-"),
            "review": review, "authority": "manual-source-scoped; root adjudication external"}


class Driver(MatchedRoleContentDriver):
    """Existing correct positive matcher, with explicit role-authority reporting."""
    repaired = True

    def _candidate(self, rows, query, seeded=False):
        out = super()._candidate(rows, query, seeded)
        out["metadata_admissible"] = out["admissible"]
        out["native_construction"] = False
        out["source_role_admitted"] = False
        out["token_provenance"] = [provenance(row, query.required_tokens) for row in rows]
        out["authored_overlay_ids"] = [row.id for row in rows if row.id in self.overlay]
        return out


def request(question):
    return {"name": "t284-" + question["id"],
            "channels": [r["positive_tokens"] for r in question["roles"]],
            "required_tokens": question["required_tokens"], "optional_tokens": [],
            "axes": {}, "adaptive_axes": [], "relaxable_axes": [],
            "mask_labels": False, "seek_horns": True, "seek_residuals": True,
            "horn_first": True, "external_checker": "manual-source-role-review-required", **BUDGET}


def counts(result):
    rows = [r for section in ("strict", "adapter_relaxed", "multi_input")
            for r in result.get(section, []) if r["admissible"]]
    atlas = [r for r in rows if not r.get("authored_overlay_ids")]
    return {"metadata_admitted_result_rows": len(rows),
            "atlas_operand_occurrences": sum(len(r["ids"]) for r in atlas),
            "distinct_admitted_atlas_ids": len({i for r in atlas for i in r["ids"]}),
            "ordered_id_tuples": len({tuple(r["ids"]) for r in atlas}),
            "unordered_id_sets": len({tuple(sorted(r["ids"])) for r in atlas}),
            "authored_overlay_rows": len(rows) - len(atlas),
            "source_reviewed_producers_before_manual_review": 0,
            "mathematically_complementary_pairs_certified": 0,
            "native_constructions_from_metadata": 0}


def frozen_paths():
    conf = json.loads((ROOT / CONFIG).read_text())
    paths = {DESIGN, CONFIG, "theory284-prefrontier-halo.md", "apoly/theory284_search.py",
             "apoly/test_theory284_search.py", "apoly/theory275_search.py",
             "apoly/theory275_search_matched.py", "apoly/theory274_search.py",
             "apoly/atlas_search_driver_v2.py", "apoly/atlas_search_driver_v3.py",
             "apoly/federated_atlas.py", "apoly/persistent_federated_atlas.py",
             "apoly/theory283_poles.py", "apoly/theory213_mellin.py"} | set(conf["data"].values())
    return conf, sorted(paths)


def freeze():
    conf, paths = frozen_paths()
    path = next_receipt("theory284-search-freeze")
    install(path, json_data({"schema": "Theory284SourceRoleFreeze-v1", "design": pin(DESIGN),
        "config": conf, "questions": QUESTIONS, "budget": BUDGET,
        "baseline": "98e56028ecf097520d1746e9d0a3da106a7d81a4",
        "pins": [pin(p) for p in paths], "before_this_code_version_execution": True,
        "prior_exposure": "reused wave38 reviewer; not blind", "automatic_promotions": 0}))
    print(path, flush=True)


def verify(freeze_path):
    frozen = json.loads((ROOT / freeze_path).read_text())
    for item in frozen["pins"]:
        if file_sha(ROOT / item["path"]) != item["sha256"]:
            raise ValueError("frozen dependency changed: " + item["path"])
    return frozen


def hydrate(driver, record_id):
    handle = driver.atlas.handle(record_id)
    return {"record": clean(asdict(driver.record(record_id))),
            "payload": driver.atlas.load(handle), "pointer": asdict(handle)}


def run(freeze_path):
    receipt = next_receipt("theory284-search-attempt")
    state = {"schema": "Theory284SourceRoleAttempt-v1", "freeze": pin(freeze_path),
             "events": [], "automatic_promotions": 0, "native_checker_calls": 0,
             "source_bindings": 0, "authored_overlays": [], "adapters": []}
    driver = None
    try:
        d = verify(freeze_path)
        driver = Driver(ROOT, d["config"]["data"]["atlas"])
        state["cache"] = driver.atlas.cache_report()
        mount(driver, [], [])
        control = driver.record("T131-OPEN-01")
        control_query = AtlasSearchQueryV3.from_dict({"name": "t284-guard-control",
            "channels": [], "required_tokens": ["chow", "coordinate", "local", "map"],
            "axes": {}, "adaptive_axes": []})
        state["guard_control"] = {**hydrate(driver, control.id),
            "candidate": driver._candidate([control], control_query),
            "classification": "necessary known regression; no new discovery"}
        for q in d["questions"]:
            driver.roles = q["roles"]
            driver.overlay_role = 0
            mount(driver, [], [])
            req = request(q)
            result = driver.run(AtlasSearchQueryV3.from_dict(req))
            chosen = next((r for r in result["multi_input"] if r["admissible"]), None)
            if chosen is None:
                chosen = next((r for k in ("strict", "adapter_relaxed")
                               for r in result[k] if r["admissible"]), None)
            objects = [hydrate(driver, rid) for rid in chosen["ids"]] if chosen else []
            roles = [source_role(driver.record(r["id"]), q["roles"][r["position"]], q)
                     for r in chosen.get("ordered_roles", [])] if chosen else []
            state["events"].append({"question": q, "request": req, "result": result,
                "reserved": chosen, "hydrated_reservation": objects,
                "source_roles_before_manual_review": roles, "counts": counts(result)})
            print(q["id"], chosen["ids"] if chosen else "unfilled", flush=True)
        state["status"] = "completed"
    except Exception as error:
        state["status"] = "failed-retained"
        state["error"] = repr(error)
        raise
    finally:
        if driver:
            driver.close()
        install(receipt, json_data(clean(state)))
        print(receipt, state["status"], flush=True)


def gamma_shift_ratio(numerator_shift, denominator_shift):
    """Formal meromorphic Gamma recurrence certificate, not pole analysis.

    Gamma(s+a)/Gamma(s+b) reduces to finitely many linear factors exactly
    when this bounded constructor is supplied integral a-b. Recurrence is
    separately justified in the source/proof packet; this routine checks
    the finite expansion and preserves numerator versus denominator.
    """
    if any(isinstance(x, (bool, float)) for x in (numerator_shift, denominator_shift)):
        raise ValueError("exact rational shifts required, not Boolean or float")
    a, b = Fraction(numerator_shift), Fraction(denominator_shift)
    difference = a - b
    if difference.denominator != 1 or abs(difference) > 8:
        raise ValueError("bounded integral Gamma shift required")
    count = difference.numerator
    encode = lambda x: [x.numerator, x.denominator]
    return {"numerator_factors_s_plus": [encode(b + i) for i in range(max(count, 0))],
            "denominator_factors_s_plus": [encode(a + i) for i in range(max(-count, 0))],
            "source": "Gamma(z+1)=z Gamma(z), meromorphic recurrence",
            "analytic_integral_certified": False}


# These are manual post-reservation source dispositions. They do not change
# rankings, select substitutes, or turn token contact into source authority.
SOURCE_REVIEWS = {
    "t161-work-8698": (
        "theory161-colorwise-shuffle-product.md:3",
        "Colourwise labelled-occurrence shuffle is not the completed transport algebra W or its harmonic coproduct."),
    "T168-ROUTE-WORK-9817": (
        "theory168-hodge-product-defect.md:3-5",
        "A finite excluded-map product/pairing defect receipt does not supply the associator double-shuffle law."),
    "t222-benchmark-fox-h-spectral": (
        "theory222-benchmarks.json:73-78",
        "A typed analytic benchmark proposal is not a supplied Gamma packet or reduction operation."),
    "t158s-pole": (
        "theory158-pole-cancellation-cells.md:3",
        "Active-normal exterior-kernel cancellation concerns toric regular sections, not Gamma-function recurrence."),
}


def audit():
    attempt = json.loads((ROOT / "theory284-search-attempt-001.json").read_text())
    if attempt["status"] != "completed":
        raise ValueError("the fixed reservations have not completed")
    from atlas_search_driver_v2 import SearchRecordV2
    outcomes = []
    for event in attempt["events"]:
        q = event["question"]
        by_id = {r["payload"]["id"]: r for r in event["hydrated_reservation"]}
        for assignment in event["reserved"]["ordered_roles"]:
            rid = assignment["id"]
            item = by_id[rid]
            kwargs = dict(item["record"])
            for key in ("label_tokens", "feature_tokens", "route_tokens", "guard_tokens"):
                kwargs[key] = set(kwargs[key])
            record = SearchRecordV2(**kwargs)
            anchor, reason = SOURCE_REVIEWS[rid]
            review = {"record_id": rid, "role": assignment["role"], "question": q["id"],
                "receiver": q["receiver"], "payload_digest": item["pointer"]["payload_digest"],
                "source_digest": item["pointer"]["source_digest"],
                "reviewer": "Theory284 reused source-reader; root independent integration pending",
                "source_anchor": anchor, "classification": "rejected-applicability",
                "guards": [reason], "source_file": pin(anchor.split(":")[0])}
            outcomes.append(source_role(record, q["roles"][assignment["position"]], q, review))
    install("theory284-search-source-roles.json", json_data({
        "schema": "Theory284ManualSourceRoles-v1", "attempt": pin("theory284-search-attempt-001.json"),
        "outcomes": outcomes, "reserved_role_occurrences": len(outcomes),
        "source_supported_roles": sum(r["source_role_supported"] for r in outcomes),
        "receiver_complete_pairs": 0, "reranked_or_replaced": False,
        "automatic_promotions": 0, "source_bindings": 0}))
    print("theory284-search-source-roles.json", flush=True)


def probes():
    """Three supplied diagnostics, one local recurrence abstention; no new service."""
    from theory213_mellin import fox_packet, separation_strip
    from theory283_live_search_current import AtlasObjectBoundSearch, CURRENT
    if not (ROOT / "theory284-search-proof.md").is_file():
        raise ValueError("receiver-local proof must precede supplied probes")
    if not (ROOT / "theory284-search-source-roles.json").is_file():
        raise ValueError("source-role audit must precede supplied probes")
    conf = json.loads((ROOT / CONFIG).read_text())
    assert conf["data"] == CURRENT
    state = {"schema": "Theory284SuppliedShiftProbes-v1", "events": [],
        "proof": pin("theory284-search-proof.md"), "design": pin(DESIGN),
        "source_roles": pin("theory284-search-source-roles.json"),
        "code": pin("apoly/theory284_search.py"), "config": conf,
        "first_origin": "manual source-conditioned receiver, not supplied by either frozen retrieved pair",
        "source_bindings": 0, "native_checker_calls": 0, "automatic_promotions": 0}
    receipt = next_receipt("theory284-search-probes")
    try:
        raw_packet = fox_packet(a=[(1, 1), (-1, 1)], b=[(0, 1), (Fraction(1, 2), 1)],
            m=2, n=1, contour="-1/4", sector="not certified", name="T284 shifted-denominator receiver")
        exact_packet = fox_packet(a=[(1, 1), (0, 1)], b=[(0, 1), (Fraction(1, 2), 1)],
            m=2, n=1, contour="-1/4", sector="not certified", name="T284 exact-factor control")
        recurrence = gamma_shift_ratio(0, -1)
        try:
            gamma_shift_ratio(0, Fraction(-1, 3))
        except ValueError as error:
            state["nonintegral_hostile"] = {"status": "rejected-before-native-call", "reason": str(error)}
        else:
            raise AssertionError("nonintegral recurrence admitted")
        state["historical_packets"] = {
            "raw": {"packet": raw_packet, "separation": separation_strip(raw_packet)},
            "identical_factor": {"packet": exact_packet, "separation": separation_strip(exact_packet)},
            "recurrence": recurrence,
            "polynomial_factor": "s-1; cancels the right pole at s=1, not s=0; see proof",
            "not_claimed": "the numerator-only certificate is not the full pole divisor of the quotient"}
        goal = {"accepted_statuses": ["constructed", "obstructed"],
            "alternatives": [{"rule": "unit-pole-separation-exact", "inputs": [{"object": "unit-poles-input"}]}],
            "label": "unit-pole-separation-exact", "output_type": "UnitPoleSeparationCertificate"}
        cases = [("raw-numerator", [[0, 1], [-1, 2]]),
                 ("recurrence-reduced", [[-1, 2]]), ("identical-factor-reduced", [[-1, 2]])]
        for name, left in cases:
            supplied = {"left": left, "right": [[0, 1]], "contour": [-1, 4], "branch": 0, "coefficient": "Q"}
            given = [{"id": "unit-poles-input", "type": "UnitPoleSeparationInput", "value": supplied}]
            live = AtlasObjectBoundSearch(given=given, use_catalogue=False, config=CURRENT)
            try:
                envelope = live.propose({"interface": "unit-pole-separation-exact", "inputs": ["unit-poles-input"]})
                result = live.run(envelope, goal=goal, reviewer="Theory284 supplied-mechanism lane",
                    evidence="literal starts after separately justified meromorphic recurrence; no source binding",
                    checker_budget=1)
                state["native_checker_calls"] += result["checker_calls"]
                state["events"].append({"name": name, "given": given, "envelope": envelope, "result": result})
                assert result["status"] == "constructed" and result["checker_calls"] == 1
                expected = name != "raw-numerator"
                assert result["result"]["supplied_vertical_contour_valid"] == expected
                print(name, result["status"], "valid", expected, flush=True)
            finally:
                live.close()
        state["status"] = "completed"
    except Exception as error:
        state["status"] = "failed-retained"
        state["error"] = repr(error)
        raise
    finally:
        install(receipt, json_data(clean(state)))
        print(receipt, state["status"], flush=True)


def tests():
    proc = subprocess.run([sys.executable, "-m", "unittest", "-v", "test_theory284_search"],
                          cwd=ROOT / "apoly", capture_output=True, text=True)
    receipt = next_receipt("theory284-search-tests")
    install(receipt, json_data({"command": [sys.executable, "-m", "unittest", "-v", "test_theory284_search"],
        "returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr,
        "code": pin("apoly/theory284_search.py"), "tests": pin("apoly/test_theory284_search.py")}))
    print(proc.stdout + proc.stderr, end="")
    print(receipt)
    if proc.returncode:
        raise SystemExit(proc.returncode)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("freeze", "run", "tests", "audit", "probes"))
    parser.add_argument("--freeze", default="theory284-search-freeze-001.json")
    args = parser.parse_args()
    if args.command == "freeze":
        freeze()
    elif args.command == "tests":
        tests()
    elif args.command == "audit":
        audit()
    elif args.command == "probes":
        probes()
    else:
        run(args.freeze)
