#!/usr/bin/env python3
"""Blind-first recurrent benchmark halo and append-only v6 registry."""
from __future__ import annotations

import argparse
import copy
import json

from theory228_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


CLIENTS = ("classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid")
BASELINE_COMMIT = "229fde0cd"


BLIND_LANES = {
    "categorical-kahler": {
        "attack": "construct or obstruct a rotation-equivariant doubled-quiver/DG source carrying all 24 addresses, theta, star, positivity, and nonlinear moment",
        "falsifier": "nonzero projection to the 105-dimensional leakage cokernel or persistence of the six-into-four native obstruction",
    },
    "classical-hodge": {
        "attack": "replace the divisor calibration by one named higher-codimension primitive rational Hodge class and attempt an explicit rational Chow lift on the same object",
        "falsifier": "cycle-class image has smaller rational rank than the primitive Hodge target or comparison commutes only after scalar extension",
    },
    "discrete-lie": {
        "attack": "retain the full order-32 normalizer, including its C2^2 pointwise kernel, through an action groupoid and measurable boundary map",
        "falsifier": "the kernel acts nontrivially on source H1 but the proposed target or map factors through D8",
    },
    "condensed-perfectoid": {
        "attack": "test finite-free comparison, solid base change, tensor-limit exchange, and effective descent on one minimal nonsplit v-cover and perfectoid tower",
        "falsifier": "a derived-limit, completed-tensor, or choice-independence residual survives",
    },
}


INTERNAL = {
    "classical-hodge": [
        ("NamedDBAbelJacobiKernel228", "theory228-hodge-karoubi.json",
         "one named smooth projective blowup threefold; codimension-two Betti product zero with source-backed nonzero Abel-Jacobi/DB residual"),
        ("PrimitiveMFLattice343", "theory228-wave31-adapters.json",
         "one separated-variable m=2,d=8 family; rank arithmetic exact and Hodge theorem source-scoped; no general Chow producer"),
        ("BetaFilteredConvolution228", "theory228-corpus-exact.json",
         "Hodge-Tate/Kummer convolution only; not the smooth-projective filtered-period obligation"),
    ],
    "categorical-kahler": [
        ("C24InducedA2Source228", "theory228-cyclic-source.json",
         "48-dimensional exact source with 24 cyclic addresses, star and moment; address-faithful endpoint kernels at least 18 and 20 remain"),
        ("CyclicCutTransportObstruction228", "theory228-cyclic-planar.json",
         "length-four bounded exhaustive cut audit; no planar trace or native target arrow"),
    ],
    "discrete-lie": [
        ("W33HyperspecialResidue228", "theory228-wave31-adapters.json",
         "finite Sp4(F3) spherical residue/link and source-scoped parahoric motivic comparison; no normalizer-Hecke lift or measurable boundary"),
    ],
    "condensed-perfectoid": [
        ("PerfectoidSenCounterobserver228", "theory228-observer-relative.json",
         "truncated cusp cotangent cokernel exact and perfectoid preservation source-scoped; negative guard, not solid descent"),
    ],
}


NEXT_INPUT = {
    "classical-hodge": "a same-object executable classical Chow producer for the primitive matrix-factorization lattice, followed by a coefficient-correct filtered comparison",
    "categorical-kahler": "a graded source-to-target functor carrying the 48-dimensional cyclic A2 source onto the frozen receiver while preserving star, positivity, theta, all addresses, and nonlinear moment",
    "discrete-lie": "a normalizer-equivariant affine-building/action-groupoid lift and an almost-everywhere measurable boundary map beyond the finite Sp4(F3) residue",
    "condensed-perfectoid": "a named nonsplit v-cover with effective solid descent, tensor-limit exchange, and choice-independent perfectoid realization despite the Sen counterresidual",
}


def certificate(name, path, scope):
    packet = load(path)
    return {"name": name, "path": path, "digest": packet["digest"], "scope": scope,
            "bounded": True, "standing_hard_discharge": False}


def build(write=False):
    governance = load("theory228-governance.json")
    prior_path = "benchmark-clients/manifest-v5.json" if (ROOT / "benchmark-clients/manifest-v5.json").exists() else "benchmark-clients/manifest.json"
    prior_manifest = load(prior_path)
    if prior_manifest.get("registry_version") != 5 or not valid_digest(prior_manifest):
        raise RuntimeError("Theory228 halo must extend the frozen v5 registry")
    prior = {name: load(f"benchmark-clients/{name}-v5.json") for name in CLIENTS}
    blind = seal({
        "schema": "Theory228-blind-benchmark-sentinel-v1",
        "allowed_inputs": ["benchmark v5", "Theory227 closure", "Theory227 synthesis/frontier"],
        "excluded_inputs": ["Theory228 frontier", "Wave31", "poly-assist corpus", "reader reports"],
        "ranked_structural_attacks": ["upstream harmonic source presentation",
                                      "full-normalizer measurable globalization"],
        "client_lanes": BLIND_LANES, "hard_obligations_seen": 15,
        "hard_discharges": [], "verdict": "15/15 standing obligations remain open",
        "authority": "fresh blind advisory; no theorem promotions",
    })
    internal = seal({
        "schema": "Theory228-internal-frontier-conditioning-v1",
        "order": 2, "after_blind_digest": blind["digest"],
        "client_witnesses": {name: [certificate(*row) for row in INTERNAL[name]] for name in CLIENTS},
        "hard_discharges": [], "automatic_promotions": 0,
    })
    literature = seal({
        "schema": "Theory228-literature-conditioned-challenge-v1", "order": 3,
        "after_blind_digest": blind["digest"], "after_internal_digest": internal["digest"],
        "challenges": {
            "classical-hodge": ["map the named DB extension class into the cyclic harmonic summand",
                                "attempt a classical Chow lift of the rank-343 primitive MF lattice"],
            "categorical-kahler": ["test whether schober stabilization supplies cut transport without supplying star/positivity",
                                    "compare the C24 A2 source with the frozen 24-address receiver via an explicit graded functor"],
            "discrete-lie": ["lift W33 from a finite spherical residue to parahoric Hecke motives while retaining the nonsplit normalizer",
                             "only then seek a Satake/trace and measurable-boundary comparison"],
            "condensed-perfectoid": ["use the cusp/Sen cokernel as a hostile control for any proposed perfectoid descent packet"],
        },
        "deep_attacks": {
            "absolute-Hodge-Karoubi": {"path": "theory228-hodge-karoubi.json",
                "verdict": "conditional bridge; exact cyclic harmonic model and named DB counterobserver, but comparison map absent"},
            "W33-parahoric": {"path": "theory228-wave31-adapters.json",
                "verdict": "finite residue identification and motivic source route; normalizer lift and globalization absent"},
        },
        "hard_discharges": [], "automatic_promotions": 0,
    })

    specs = []
    for name in CLIENTS:
        spec = copy.deepcopy(prior[name]); spec.pop("digest", None)
        spec["schema"] = "BenchmarkClientSpec-v6"; spec["spec_version"] = 6
        spec["previous_packet_digest"] = prior[name]["digest"]
        spec["version_pins"] = {
            "project_commit": BASELINE_COMMIT,
            "parent_v5_manifest_digest": prior_manifest["digest"],
            "Theory228_governance_digest": governance["digest"],
            "blind_sentinel_digest": blind["digest"],
            "source_policy": "primary/source authority remains claim-local",
        }
        spec["campaign_state"] = {
            "campaign": "Theory228", "hard_discharges": [],
            "blind_attack": BLIND_LANES[name],
            "bounded_partial_witnesses": internal["client_witnesses"][name],
            "literature_challenge": literature["challenges"][name],
            "next_exact_input": NEXT_INPUT[name],
            "authority": "append-only bounded campaign delta; standing identity and all open obligations retained",
        }
        specs.append(seal(spec))

    entries = [{"client_id": row["client_id"],
                "path": f"benchmark-clients/{row['client_id']}-v6.json",
                "digest": row["digest"], "spec_version": 6} for row in specs]
    manifest = seal({
        "schema": "BenchmarkClientManifest-v6", "registry_version": 6,
        "previous_manifest_digest": prior_manifest["digest"],
        "previous_manifest_path": "benchmark-clients/manifest-v5.json",
        "clients": entries,
        "policy": "stable identities, append-only specifications, blind-first recurrent halo",
        "hard_discharge_count": 0, "automatic_promotions": 0,
    })
    deltas = {}
    for spec in specs:
        name = spec["client_id"]
        deltas[name] = seal({
            "schema": "Theory228-benchmark-client-delta-v1", "client_id": name,
            "blind": BLIND_LANES[name], "internal_witnesses": internal["client_witnesses"][name],
            "literature_challenge": literature["challenges"][name],
            "obligations": [{"id": row["id"], "status": "open",
                             "next_exact_input": NEXT_INPUT[name]}
                            for row in spec["hard_obligations"]],
            "hard_discharges": [], "automatic_promotions": 0,
        })
    run_manifest = seal({
        "schema": "Theory228-halo-run-manifest-v1",
        "ordered_layers": [
            {"name": "blind", "path": "halo-runs/theory228/blind-sentinel.json", "digest": blind["digest"]},
            {"name": "internal", "path": "halo-runs/theory228/internal-conditioning.json", "digest": internal["digest"]},
            {"name": "literature", "path": "halo-runs/theory228/literature-challenge.json", "digest": literature["digest"]},
        ],
        "client_deltas": {name: {"path": f"halo-runs/theory228/{name}-delta.json",
                                  "digest": deltas[name]["digest"]} for name in CLIENTS},
        "blind_frozen_before_conditioning": True, "manual_adjudication_required": True,
    })
    result = seal({
        "schema": "Theory228-recurrent-halo-v1", "run_manifest": run_manifest,
        "registry_manifest": manifest["digest"], "hard_obligations": 15,
        "open_hard_obligations": 15,
        "bounded_partial_witnesses": sum(len(rows) for rows in INTERNAL.values()),
        "hard_discharges": [], "deep_attack_count": 2,
        "main_conclusion": "Blind-first analysis remains unchanged by the corpus. Internal and literature layers add seven bounded witnesses and two conditional structural bridges, while all fifteen standing obligations remain open.",
        "automatic_promotions": 0,
    })
    ids = [row["id"] for spec in specs for row in spec["hard_obligations"]]
    checks = {
        "prior_v5_valid": valid_digest(prior_manifest) and prior_manifest["registry_version"] == 5,
        "blind_first": run_manifest["ordered_layers"][0]["digest"] == blind["digest"],
        "blind_excludes_corpus": "poly-assist corpus" in blind["excluded_inputs"],
        "fifteen_unique_obligations": len(ids) == len(set(ids)) == 15,
        "all_fifteen_open": all(row["status"] == "open" for delta in deltas.values() for row in delta["obligations"]),
        "seven_partial_witnesses": result["bounded_partial_witnesses"] == 7,
        "two_deep_attacks": result["deep_attack_count"] == 2,
        "all_v6_specs_valid": all(valid_digest(row) for row in specs),
        "all_specs_point_to_v5": all(row["previous_packet_digest"] == prior[row["client_id"]]["digest"] for row in specs),
        "manifest_valid": valid_digest(manifest),
        "zero_discharges_and_promotions": not result["hard_discharges"] and result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        directory = ROOT / "halo-runs" / "theory228"
        write_json(directory / "blind-sentinel.json", blind)
        write_json(directory / "internal-conditioning.json", internal)
        write_json(directory / "literature-challenge.json", literature)
        for name, delta in deltas.items():
            write_json(directory / f"{name}-delta.json", delta)
        write_json(directory / "run-manifest.json", run_manifest)
        if not (ROOT / "benchmark-clients/manifest-v5.json").exists():
            write_json(ROOT / "benchmark-clients/manifest-v5.json", prior_manifest)
        for spec, entry in zip(specs, entries):
            write_json(ROOT / entry["path"], spec)
        write_json(ROOT / "benchmark-clients/manifest.json", manifest)
        write_json(ROOT / "theory228-halo.json", result)
        write_json(ROOT / "theory228-halo-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "open": result["open_hard_obligations"],
                      "partials": result["bounded_partial_witnesses"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
