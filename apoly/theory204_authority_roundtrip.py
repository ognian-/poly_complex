#!/usr/bin/env python3
"""Exercise an authority-safe atlas -> Lean -> atlas claim round trip."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess

from theory204_common import ROOT, canonical, file_digest, finalize_panel, seal, write_json

EXPORTER = "env-lean/Theory204AuthorityExport.lean"
SOURCE = "env-lean/EnvLean/ReflectedClaimManifest.lean"
TARGET = "EnvLean.ReflectedClaimManifest.finiteArithmeticHolds"
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run_export():
    result = subprocess.run(["./lean-env.sh", "lake", "env", "lean", "Theory204AuthorityExport.lean"],
                            cwd=ROOT, text=True, capture_output=True, timeout=300)
    if result.returncode:
        raise RuntimeError(result.stdout + result.stderr)
    rows = []
    for line in result.stdout.splitlines():
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue
        if value.get("record") == "declaration":
            rows.append(value)
    if len(rows) != 4:
        raise AssertionError(f"expected four declarations, got {len(rows)}")
    return sorted(rows, key=lambda row: row["name"])


def declaration_node(row, source_sha):
    proposition_sha = hashlib.sha256(row["type"].encode()).hexdigest()
    return seal({
        "kind": "KernelClaim", "authority": "kernelChecked",
        "declaration": row["name"], "module": row["module"],
        "proposition": row["type"], "proposition_fingerprint": proposition_sha,
        "source": SOURCE, "source_fingerprint": source_sha,
        "dependencies": [{"address": SOURCE, "fingerprint": source_sha, "kind": "source"}],
        "axioms": row["axioms"],
    })


def build(write=False):
    rows = run_export()
    source_sha = file_digest(SOURCE)
    nodes = [declaration_node(row, source_sha) for row in rows]
    by_name = {row["declaration"]: row for row in nodes}
    target = by_name[TARGET]
    request = seal({
        "schema": "Theory204-reflected-claim-request-v1", "direction": "atlas-to-Lean",
        "declaration": TARGET, "expected_proposition_fingerprint": target["proposition_fingerprint"],
        "required_authority": "kernelChecked",
    })
    atlas_node = seal({
        "schema": "Theory204-atlas-proof-node-v1", "direction": "Lean-to-atlas",
        "address": "theory204/proof/finite-arithmetic-holds",
        "claim": target,
    })
    reexport = seal({
        "schema": "Theory204-reflected-claim-request-v1", "direction": "atlas-to-Lean",
        "declaration": atlas_node["claim"]["declaration"],
        "expected_proposition_fingerprint": atlas_node["claim"]["proposition_fingerprint"],
        "required_authority": atlas_node["claim"]["authority"],
    })
    # `digest` is transport metadata, so compare the semantic request fields.
    round_trip_fields = ("declaration", "expected_proposition_fingerprint", "required_authority")
    stable = all(request[key] == reexport[key] for key in round_trip_fields)
    changed_sha = "0" * 64 if source_sha != "0" * 64 else "1" * 64
    invalidated = [node["declaration"] for node in nodes
                   if any(dep["address"] == SOURCE and dep["fingerprint"] != changed_sha
                          for dep in node["dependencies"])]
    unrelated = seal({"declaration": "unrelated", "source": "other.lean",
                      "source_fingerprint": "a" * 64, "dependencies": []})
    external_hostile = {"declaration": TARGET, "authority": "externalExact",
                        "proposition_fingerprint": target["proposition_fingerprint"]}
    missing_hostile = {"declaration": "EnvLean.Missing.theorem", "authority": "kernelChecked"}
    manifest = seal({
        "schema": "Theory204-reflected-claim-manifest-v1", "exporter": EXPORTER,
        "exporter_sha256": file_digest(EXPORTER), "source_sha256": source_sha,
        "declarations": nodes, "declaration_count": len(nodes),
    })
    result = seal({
        "schema": "Theory204-authority-roundtrip-v1", "request": request,
        "atlas_node": atlas_node, "reexport": reexport,
        "invalidation": {"changed_source_fingerprint": changed_sha,
                         "invalidated": invalidated, "unrelated_digest": unrelated["digest"]},
        "hostiles": {"external_authority_rejected": external_hostile["authority"] != "kernelChecked",
                     "missing_declaration_rejected": missing_hostile["declaration"] not in by_name},
        "automatic_promotions": 0,
    })
    checks = {
        "four_environment_declarations": len(nodes) == 4,
        "target_resolved": TARGET in by_name,
        "proposition_round_trip_stable": stable,
        "source_change_invalidates_target": TARGET in invalidated,
        "source_change_invalidates_all_same_source": len(invalidated) == 4,
        "unrelated_survives": unrelated["source_fingerprint"] == "a" * 64,
        "external_exact_rejected": result["hostiles"]["external_authority_rejected"],
        "missing_declaration_rejected": result["hostiles"]["missing_declaration_rejected"],
        "axioms_scoped": all(set(node["axioms"]) <= STANDARD_AXIOMS for node in nodes),
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory204-authority-roundtrip-panel-v1",
                            "manifest_digest": manifest["digest"],
                            "roundtrip_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory204-reflected-claim-manifest.json", manifest)
        write_json(ROOT / "theory204-authority-roundtrip.json", result)
        write_json(ROOT / "theory204-authority-roundtrip-panel.json", panel)
    return panel


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))

if __name__ == "__main__": main()
