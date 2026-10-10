#!/usr/bin/env python3
"""Append-only cheap batch using one verified current owner/public methods."""
from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import time

import current_atlas_search as current
from run_v1_loader import ROOT, OUT, reference, run, write


def main():
    plan = json.loads((OUT / "query-plan-v1.json").read_text())
    if (OUT / "query-plan-v2.json").exists():
        raise RuntimeError("Append-only batch plan exists; refuse overwrite")
    completed = {p.parent.name for p in (OUT / "probes").glob("*/receipt-v1.json")}
    remaining = [p for p in plan["probes"] if p["probe_id"] not in completed]
    write(OUT / "query-plan-v2.json", {"schema": "Theory374BlindQueryPlanRevision-v2",
          "previous_plan": reference(OUT / "query-plan-v1.json"),
          "reason": "Retain completed CLI outputs; avoid repeated full native owner startups by supported public interfaces API on one verified current owner.",
          "completed_cli_probe_ids": sorted(completed), "remaining_probe_ids": [p["probe_id"] for p in remaining],
          "selector_guards_unchanged": True, "configuration": plan["configuration"],
          "catalogue": False, "given": [], "native_execution": False, "native_checker_calls": 0,
          "automatic_promotions": 0})
    for probe in remaining:
        if probe["kind"] == "exact-target-written-retrieval":
            run(probe)
    config, ref = current.frozen.load_config(ROOT / "theory373-search-current-v2.json")
    backend = current.frozen.load_backend(config)
    start = time.monotonic()
    owner = backend.AtlasObjectBoundSearch(given=[], use_catalogue=False, config=config["data"])
    initialization_seconds = time.monotonic() - start
    owner.verify()
    write(OUT / "batch-owner-v2.json", {"schema": "Theory374BlindSharedVerifiedOwner-v2",
          "created_utc": datetime.now(timezone.utc).isoformat(), "configuration": ref,
          "backend": config["backend"], "data": config["data"], "owner_initialization_seconds": initialization_seconds,
          "native_checker_calls": 0, "native_execution": False, "catalogue": False,
          "registry_snapshot": owner.native.registry.snapshot(), "registry_digest": owner.native.registry.digest,
          "public_api": "AtlasObjectBoundSearch.interfaces(output_sort, limit)",
          "same_selector_as_current_atlas_search_dispatch": True, "per_call_owner_verification": "before and after; interfaces also verifies internally",
          "automatic_promotions": 0})
    print(json.dumps({"shared_owner_ready": True, "initialization_seconds": round(initialization_seconds, 3)}), flush=True)
    try:
        for probe in remaining:
            if probe["kind"] != "exact-native-output-sort-selector":
                continue
            args = current.frozen.parser().parse_args(probe["argv"][2:])
            start = time.monotonic()
            owner.verify()
            result = owner.interfaces(args.output_sort, args.limit)
            result = current.frozen.attach_declaration_cautions(result, args, config)
            owner.verify()
            decoded = {"schema": "AtlasSearchOperatorResult-v2", "command": "interfaces", "configuration": ref,
                       "backend": config["backend"], "data": config["data"], "result": result,
                       "automatic_promotions": 0, "atlas_mutated": False}
            directory = OUT / "probes" / probe["probe_id"]
            write(directory / "stdout.json", decoded)
            (directory / "stderr.txt").write_text("")
            receipt = {"schema": "Theory374BlindActualProbe-v2", **probe, "execution": "same-process-supported-public-interface-selector",
                       "literal_cli_selector_arguments": probe["argv"], "returncode": 0, "elapsed_seconds": time.monotonic()-start,
                       "owner": reference(OUT / "batch-owner-v2.json"), "stdout": reference(directory / "stdout.json"),
                       "stderr": reference(directory / "stderr.txt"), "native_checker_calls": 0, "atlas_mutated": False,
                       "automatic_promotions": 0}
            write(directory / "receipt-v2.json", receipt)
            print(json.dumps({"probe_id": probe["probe_id"], "matched_interfaces": len(result["matched_interfaces"]),
                              "elapsed_seconds": round(receipt["elapsed_seconds"], 3)}), flush=True)
        probe = next(p for p in plan["probes"] if p["kind"] == "nominal-input-guard-hostile")
        supplied = json.loads((OUT / "inputs/orthogonal-source-card-given-v1.json").read_text())
        request = json.loads((OUT / "inputs/orthogonal-source-card-request-v1.json").read_text())
        owner.verify()
        try:
            type(owner.native.registry)(supplied, extra_raw_types=owner.native.registry.raw_types)
            admission = {"status": "unexpectedly-admitted", "type": "SourceCard"}
        except ValueError as error:
            admission = {"status": "rejected", "reason": str(error), "type": "SourceCard"}
        proposal = owner.propose(request, max_steps=1)
        owner.verify()
        directory = OUT / "probes" / probe["probe_id"]
        write(directory / "stdout.json", {"schema": "Theory374OrthogonalNominalHostile-v2",
              "given": supplied, "request": request, "nominal_admission": admission,
              "empty_registry_public_owner_proposal": proposal, "owner": reference(OUT / "batch-owner-v2.json"),
              "automatic_promotions": 0, "native_execution": False, "native_checker_calls": 0, "atlas_mutated": False})
        (directory / "stderr.txt").write_text("")
        write(directory / "receipt-v2.json", {"schema": "Theory374BlindActualProbe-v2", **probe,
              "execution": "public-current-registry-constructor-admission-and-public-owner-propose",
              "returncode": 0, "stdout": reference(directory / "stdout.json"), "stderr": reference(directory / "stderr.txt"),
              "authority": "nominal raw-sort admission and unresolved-name controls; no payload execution or deeper mathematical result",
              "automatic_promotions": 0})
        print(json.dumps({"orthogonal_hostile": admission["status"], "proposal_status": proposal["translation"]["status"]}), flush=True)
    finally:
        owner.close()
    receipts = []
    for directory in sorted((OUT / "probes").iterdir()):
        paths = list(directory.glob("receipt-v*.json"))
        if paths:
            receipts.append(json.loads(sorted(paths)[-1].read_text()))
    write(OUT / "actual-probes-v2.json", {"schema": "Theory374BlindActualProbes-v2", "probes": receipts,
          "all_probes_completed": len(receipts) == len(plan["probes"]), "completed_count": len(receipts),
          "planned_count": len(plan["probes"]), "completed_native_owner_initializations": 3,
          "cancelled_native_owner_initialization_attempts": 2, "native_checker_calls": 0, "native_execution": False,
          "automatic_promotions": 0})


if __name__ == "__main__":
    main()
