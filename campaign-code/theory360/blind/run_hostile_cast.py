#!/usr/bin/env python3
"""One synthetic source-card relabelling hostile, not a positive replay."""
from hashlib import sha256
import json
from pathlib import Path
from datetime import datetime, timezone

from theory359_interfaces import engine

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def write(name, value):
    path = OUT / name
    path.write_text(json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n")
    return {"path": str(path.relative_to(ROOT)), "bytes": path.stat().st_size,
            "sha256": sha256(path.read_bytes()).hexdigest()}


def main():
    supplied = [{"id": "synthetic-relabeled-source-card", "type": "ActualAlignedStarFlowInput359",
                 "value": {"schema": "SyntheticSourceCard", "authority": "source-scoped",
                           "text": "Source proximity alone supplies no literal native operands."}}]
    request = {"interface": "actual-aligned-star-flow", "inputs": ["synthetic-relabeled-source-card"]}
    # Independent expected goal from the frozen exact public signature.
    goal = {"output_type": "ActualAlignedStarFlowConstruction359", "alternatives": [
        {"rule": "actual-aligned-star-flow", "inputs": [{"object": "synthetic-relabeled-source-card"}]}],
        "accepted_statuses": ["constructed", "obstructed"], "label": "actual-aligned-star-flow"}
    expected = {"adequate": False, "receiver_status": "rejected", "checker_calls": 1,
                "reason": "Synthetic source-card fields fail actual literal native operands."}
    write("inputs/relabeled-source-card.json", supplied)
    write("inputs/relabeled-source-card-request.json", request)
    write("inputs/relabeled-source-card-goal.json", goal)
    native = engine(supplied)
    discovery = __import__("theory269_search").discover(native, "ActualAlignedStarFlowConstruction359", 1)
    translation = native.translate(request)
    plan = native.plan(goal, max_steps=1, max_nodes=1, max_candidates=1)
    plan_ref = write("raw/relabeled-source-card-plan.json", plan)
    result = native.execute(plan, goal=goal, reviewer="Theory360 fresh blind sentinel",
                            evidence="Synthetic encoding hostile only; frozen exact signature; no asserted source theorem",
                            checker_budget=1)
    packet = {"schema": "Theory360BlindRelabeledSourceCardHostile-v1", "executed_utc": datetime.now(timezone.utc).isoformat(),
              "supplied": supplied, "request": request, "independent_goal": goal, "expected": expected,
              "discovery": discovery, "translation": translation, "plan": plan_ref, "result": result,
              "bounds": {"max_steps": 1, "max_nodes": 1, "max_candidates": 1, "checker_budget": 1},
              "synthetic_encoding_control_only": True, "automatic_promotions": 0, "atlas_mutated": False,
              "scope": "One actual359 raw port rejects one relabelled source card; no claim about all literal schemas."}
    write("raw/relabeled-source-card-hostile.json", packet)
    print(json.dumps({"translation_status": translation["status"], "result_keys": sorted(result),
                      "result": result}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
