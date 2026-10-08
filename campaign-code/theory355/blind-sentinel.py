#!/usr/bin/env python3
"""Freeze the Theory355 blind, specification-only benchmark sentinel.

Reads an explicit allowlist at the pinned pre-campaign Git commit. No atlas
edges, successor text, campaign frontier, literature, proof, or census is read.
Run without arguments to create append-only outputs, or --check to reproduce
and compare their bytes. This checks specifications, not mathematical gates.
"""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[2]
BASELINE = "52bd98d4025c07a32714eeb6282bd5df09f7ed95"
CLIENT_IDS = (
    "classical-hodge",
    "categorical-kahler",
    "discrete-lie",
    "condensed-perfectoid",
)
EXPECTED_COUNTS = dict(zip(CLIENT_IDS, (3, 4, 4, 4)))
GUARD_KEYS = ("coefficient", "domain", "branch", "grading", "receiver", "variance")
MANIFEST_PATH = "benchmark-clients/manifest-v31.json"
ATLAS_PATH = "atlas-deltas/theory354/atlas/manifest.json"
GRAMMAR_PATH = "atlas-deltas/theory354/grammar-manifest.json"
INPUT_PATHS = (
    "AGENTS.md",
    "benchmark-halo-protocol.md",
    MANIFEST_PATH,
    *(f"benchmark-clients/{client}-v31.json" for client in CLIENT_IDS),
    ATLAS_PATH,
    GRAMMAR_PATH,
)
OUTPUT_PATHS = ("theory355-blind-halo.json", "theory355-blind-halo.md")


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def content_digest(value):
    return sha256(canonical({k: v for k, v in value.items() if k != "digest"}))


def baseline_bytes(path):
    raw = subprocess.check_output(["git", "show", f"{BASELINE}:{path}"], cwd=ROOT)
    if (ROOT / path).read_bytes() != raw:
        raise ValueError(f"Pinned input differs from worktree: {path}")
    return raw


def build():
    raw_inputs = {path: baseline_bytes(path) for path in INPUT_PATHS}
    inputs = {path: json.loads(raw) for path, raw in raw_inputs.items()
              if path.endswith(".json")}
    manifest = inputs[MANIFEST_PATH]
    assert manifest["registry_version"] == 31
    assert manifest["automatic_promotions"] == 0
    assert manifest["hard_discharge_count"] == 0
    assert manifest["digest"] == content_digest(manifest)
    assert tuple(c["client_id"] for c in manifest["clients"]) == CLIENT_IDS
    assert len(manifest["clients"]) == 4

    receipts = []
    seen_ids = set()
    for entry in manifest["clients"]:
        client = entry["client_id"]
        path = f"benchmark-clients/{client}-v31.json"
        spec = inputs[path]
        assert entry["path"] == path
        assert entry["spec_version"] == spec["spec_version"] == 31
        assert spec["schema"] == "BenchmarkClientSpec-v31"
        assert spec["client_id"] == client
        assert entry["digest"] == spec["digest"] == content_digest(spec)
        assert spec["automatic_promotions"] == 0
        assert spec["version_pins"]["automatic_promotions"] == 0
        assert spec["authority"] == "standing-client specification; no benchmark claim"
        assert all(isinstance(spec["type_guards"][k], str) and
                   spec["type_guards"][k].strip() for k in GUARD_KEYS)
        assert spec["forbidden_relaxations"] and spec["hostile_controls"]
        obligations = spec["hard_obligations"]
        assert len(obligations) == EXPECTED_COUNTS[client]
        residuals = {r["obligation_id"]: r["ast"]
                     for r in spec["normalized_residuals"]}
        assert len(residuals) == len(spec["normalized_residuals"]) == len(obligations)
        assert set(residuals) == {o["id"] for o in obligations}
        gates = []
        for obligation in obligations:
            gate_id = obligation["id"]
            assert gate_id not in seen_ids
            seen_ids.add(gate_id)
            assert obligation["status"] == "open"
            assert obligation["expected_type"].strip()
            assert obligation["statement"].strip()
            assert obligation["discharge_test"].strip()
            residual = residuals[gate_id]
            assert residual["op"] == "missing-native-output"
            assert residual["expected_type"] == obligation["expected_type"]
            assert residual["test"] == obligation["discharge_test"]
            gates.append({
                "obligation_id": gate_id,
                "statement": obligation["statement"],
                "expected_native_type": obligation["expected_type"],
                "native_discharge_test": obligation["discharge_test"],
                "declared_status_before": obligation["status"],
                "declared_status_after": obligation["status"],
                "residual_before": residual,
                "residual_after": residual,
                "residual_sha256": sha256(canonical(residual)),
                "guard_reference": f"{path}#/type_guards",
                "sentinel_result": "specification-consistent; declaration preserved",
                "mathematical_discharge_attempted": False,
                "reopening_condition": (
                    f"Supply {obligation['expected_type']} in this client's native receiver "
                    "under its coefficient/domain/branch/grading/variance guards, "
                    "with a named certificate for this discharge test; or supply a "
                    "strict typed residual reduction, exact obstruction, or matching "
                    "source theorem for manual adjudication."
                ),
            })
        receipts.append({
            "client_id": client,
            "spec_version": 31,
            "spec_path": path,
            "baseline_spec_digest": spec["digest"],
            "baseline_spec_sha256": sha256(raw_inputs[path]),
            "unchanged_spec_sha256": sha256(raw_inputs[path]),
            "target_interface": spec["target_interface"],
            "type_guards": spec["type_guards"],
            "forbidden_relaxations": spec["forbidden_relaxations"],
            "declared_hostile_controls": spec["hostile_controls"],
            "hostile_control_execution": "not replayed; declarations preserved",
            "inherited_version_pins_sha256": sha256(canonical(spec["version_pins"])),
            "gates": gates,
            "receipt": "digest-preserving specification-only blind receipt",
            "frontier_affectedness": "not evaluated; campaign frontier withheld",
            "typed_trigger_assessment": "no trigger established by specification checks",
            "reopening_policy": spec["reopening_policy"],
        })
    assert len(seen_ids) == 15
    atlas, grammar = inputs[ATLAS_PATH], inputs[GRAMMAR_PATH]
    packet = {
        "schema": "Theory355BlindBenchmarkSentinel-v1",
        "campaign": "Theory355",
        "role": "fresh bounded blind sentinel",
        "packet_state": "frozen advisory; main agent alone integrates",
        "repository_commit": BASELINE,
        "baseline_theory": "Theory354",
        "producer_path": "campaign-code/theory355/blind-sentinel.py",
        "producer_sha256": sha256(Path(__file__).read_bytes()),
        "input_allowlist": [
            {"path": path, "sha256": sha256(raw_inputs[path]),
             "read_scope": ("manifest metadata only; no atlas edges or grammar rules"
                            if path in (ATLAS_PATH, GRAMMAR_PATH)
                            else "protocol or standing-client specification")}
            for path in INPUT_PATHS
        ],
        "atlas_pin": {"path": ATLAS_PATH, "sha256": sha256(raw_inputs[ATLAS_PATH]),
                      "semantic_digest": atlas["target_semantic_digest"]},
        "grammar_pin": {"path": GRAMMAR_PATH,
                        "sha256": sha256(raw_inputs[GRAMMAR_PATH]),
                        "target_digest": grammar["target_digest"]},
        "benchmark_manifest_pin": {"path": MANIFEST_PATH, "registry_version": 31,
                                   "digest": manifest["digest"],
                                   "sha256": sha256(raw_inputs[MANIFEST_PATH])},
        "bounds": {
            "operation": "exact specification/digest/type/guard/residual/authority checks",
            "visible_clients": 4, "visible_native_hard_gates": 15,
            "route_searches": 0, "old_proof_replays": 0, "old_census_replays": 0,
            "atlas_edge_reads": 0, "grammar_rule_reads": 0,
            "campaign_frontier_reads": 0, "successor_reads": 0,
            "literature_reads": 0, "mirror_reads": 0,
            "candidate_packets_evaluated": 0,
        },
        "specification_checks": {
            "passed": True, "client_count": 4, "native_gate_count": 15,
            "gate_counts": EXPECTED_COUNTS,
            "manifest_and_client_digests_valid": True,
            "pinned_inputs_match_worktree": True,
            "obligation_and_residual_ids_bijective": True,
            "expected_types_and_discharge_tests_agree": True,
            "six_guard_keys_preserved": True,
            "declared_open_statuses_preserved": True,
            "native_vs_observer_authority_boundary_preserved": True,
        },
        "clients": receipts,
        "automatic_promotions": 0,
        "hard_gate_discharges": 0,
        "residual_reductions": 0,
        "mathematical_authority_changes": 0,
        "deep_attacks": 0,
        "no_path_claim": False,
        "absence_claim": False,
        "bounded_conclusion": (
            "The four pinned v31 specifications and all fifteen native hard gates "
            "are internally consistent at this receipt's structural check level. "
            "The receipt preserves the existing open declarations, guards and "
            "residuals. No campaign frontier or candidate is exposed, so it "
            "does not decide affectedness, route existence, or native solvability."
        ),
        "reopening_condition": (
            "After this packet is frozen, expose a typed frontier delta or "
            "changed dependency/source/schema/guard with a named benchmark "
            "receiver. Run a conditioned affectedness check; only a structural "
            "trigger justifies deeper work."
        ),
        "non_claims": [
            "No native theorem, benchmark discharge, or receiver realization is proved.",
            "The existing missing-native-output ASTs are declarations, not absence proofs.",
            "No bounded or unbounded path search was run.",
            "Preserving a spec digest does not certify every historical dependency.",
        ],
    }
    packet["digest"] = content_digest(packet)
    lines = [
        "# Theory355 blind benchmark sentinel",
        "",
        "Frozen advisory packet from a fresh bounded sentinel; main-agent integration remains the authority boundary.",
        "",
        f"Baseline commit: `{BASELINE}` (Theory354). Registry: v31. No campaign frontier, successor, source, literature, atlas edges, or grammar rules were exposed.",
        "",
        "The exact checks cover manifest/specification digests, stable obligation identities, native expected types, six explicit guards, normalized residual tests, and zero-promotion authority declarations. They pass for all four clients and fifteen native gates. Existing open declarations and residuals are preserved; no mathematical gate was replayed or discharged.",
        "",
        "| Client | v31 native hard gates | Receipt |",
        "|---|---:|---|",
    ]
    for receipt in receipts:
        lines.append(f"| {receipt['client_id']} | {len(receipt['gates'])} | digest-preserving specification-only |")
    lines += [
        "",
        "Each gate's exact expected native type, discharge test, unchanged residual AST and reopening condition appears in `theory355-blind-halo.json`. Declared hostile controls are retained; old proof and census checks were not replayed.",
        "",
        "No frontier delta or candidate was supplied. The packet therefore establishes no typed deep-attack trigger and makes no claim about affectedness, path existence, absence, or native solvability. It records zero promotions, discharges, residual reductions, and authority changes.",
        "",
        "Reopen after a typed frontier/dependency/source/schema/guard change reaches a named native benchmark receiver. A native output with the exact client guards and discharge certificate, strict residual reduction, exact obstruction, or theorem matching the missing hypotheses supports main-agent adjudication. Similarity and observer equality do not discharge a gate.",
        "",
        f"JSON content digest (canonical payload excluding its `digest` field): `{packet['digest']}`.",
        "",
        "Reproduce with `python3 campaign-code/theory355/blind-sentinel.py --check`. The producer reads only its explicit pinned allowlist; initial output creation is exclusive and never overwrites an existing packet.",
        "",
    ]
    return (json.dumps(packet, sort_keys=True, indent=2) + "\n").encode(), "\n".join(lines).encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="compare reproduced bytes against the frozen packet")
    args = parser.parse_args()
    outputs = build()
    if not args.check and any((ROOT / path).exists() for path in OUTPUT_PATHS):
        raise FileExistsError("Frozen output exists; use --check instead of overwriting")
    for path, raw in zip(OUTPUT_PATHS, outputs):
        target = ROOT / path
        if args.check:
            assert target.read_bytes() == raw, f"Frozen packet differs: {path}"
        else:
            with target.open("xb") as stream:
                stream.write(raw)
        print(f"{sha256(raw)}  {path}")
    print("4 clients; 15 native gates; specification checks pass; 0 promotions/discharges")


if __name__ == "__main__":
    main()
