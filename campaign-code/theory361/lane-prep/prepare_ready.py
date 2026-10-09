#!/usr/bin/env python3
"""Root-invoked readiness pin builder; this cannot activate any service."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

from run_active_lanes import OWN, ROOT, pin, read, require


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root-ready", action="store_true", required=True,
                        help="Root's explicit decision that actual activation and metadata are ready")
    parser.add_argument("--config", default="theory361-search-current.json")
    parser.add_argument("--profiles", default="campaign-code/theory361/native-profiles.json")
    parser.add_argument("--scope", default="campaign-code/theory361/execution-scope.json")
    parser.add_argument("--bindings-module", default="theory361_adjudication")
    parser.add_argument("--family-groups", default="campaign-code/theory361/lane-prep/family-groups-proposed.json")
    parser.add_argument("--current-publication", required=True)
    parser.add_argument("--dependency-manifest", action="append", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    target = (ROOT / args.output).resolve()
    require(target.is_relative_to(OWN), "readiness builder writes only in this advisory lane")
    require(not target.exists(), "new append-only readiness name required")
    config = read(args.config)
    paths = {args.config, args.profiles, args.scope, args.family_groups, args.current_publication,
             "search-current.json", "theory361-baseline.json",
             "campaign-code/theory361/blind/freeze-manifest.json",
             "campaign-code/theory361/blind/sentinels.json",
             "campaign-code/theory361/blind/raw/native-inventory.json",
             "campaign-code/theory361/lane-prep/run_active_lanes.py",
             "campaign-code/theory361/lane-prep/prepare_ready.py",
             "adjudication/theory360/manifest.json", config["entrypoint"],
             "apoly/" + config["backend"] + ".py", "apoly/" + args.bindings_module + ".py",
             config["retained_question_context"]["manifest"], config["current_root_adjudication"],
             config["manual_receiver_bindings"]["manifest"], *config["data"].values(), *args.dependency_manifest}
    for row in read(args.profiles)["profiles"]:
        paths.update(row["native_binding"][key] for key in ("input_path", "request_path", "goal_path"))
    for key in ("manual_snapshot",):
        if key in config.get("documentation_revision", {}):
            paths.add(config["documentation_revision"][key])
    paths.add("campaign-code/theory361/run-python.sh")
    receipt = dict(schema="Theory361ActiveLaneReady-v1", root_ready=True, automatic_promotions=0,
        created_utc=datetime.now(timezone.utc).isoformat(), config=args.config, profiles=args.profiles,
        scope=args.scope, bindings_module=args.bindings_module, current_publication=args.current_publication,
        blind_sentinels="campaign-code/theory361/blind/sentinels.json",
        blind_inventory="campaign-code/theory361/blind/raw/native-inventory.json",
        expected_profiles=11, expected_new_ports=8, family_groups=read(args.family_groups),
        family_grouping_authority="Root-selected conservative companion grouping; no independent labels inferred",
        previous_binding_manifest="adjudication/theory360/manifest.json", pins=[pin(path) for path in sorted(paths)],
        execution_boundary="Active backend verifies its own complete dependency closure; this compact lane pins manifests instead of copying registries or old code.")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(pin(target), sort_keys=True))


if __name__ == "__main__":
    main()
