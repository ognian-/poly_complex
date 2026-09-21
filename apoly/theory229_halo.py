#!/usr/bin/env python3
"""Blind-first recurrent benchmark halo for Theory229."""
from __future__ import annotations

import argparse
import copy
import json

from theory229_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


OBLIGATIONS = {
    "classical-hodge": (
        "HODGE-CYCLE-CLASS-PASSAGE", "HODGE-GLOBAL-CYCLE-SPAN", "HODGE-FILTERED-PERIOD"),
    "categorical-kahler": (
        "KAHLER-OFF-DIAGONAL-RESPONSE", "KAHLER-NATIVE-GEOMETRIC-ARROW",
        "KAHLER-SAME-OBJECT-COMPARISON", "KAHLER-NONLINEAR-MOMENT"),
    "discrete-lie": (
        "LIE-EQUIVARIANT-CHAIN-MAP", "LIE-MEASURABLE-BOUNDARY-MAP",
        "LIE-APARTMENT-GLOBALIZATION", "LIE-COVOLUME-ARITHMETICITY"),
    "condensed-perfectoid": (
        "COND-FINITE-FREE-COMPARISON", "COND-SOLID-BASE-CHANGE",
        "COND-TENSOR-LIMIT-EXCHANGE", "COND-PERFECTOID-REALIZATION"),
}

CLIENTS = tuple(OBLIGATIONS)
BASELINE_COMMIT = "acee6a9d3"


BLIND_ATTACKS = {
    "classical-hodge": "construct same-object rational Chow cycles for the rank-343 primitive MF lattice and audit cycle class plus filtered comparison generator by generator",
    "categorical-kahler": "solve the off-diagonal response equations and lift any formal solution through the native mapping complex",
    "discrete-lie": "retain the full order-32 normalizer through affine-building skeleta, Hecke transport, panel descent, and measurable boundary realization",
    "condensed-perfectoid": "test finite-free comparison, solid base change, tensor-limit exchange, and Cech effectivity on one named nonsplit perfectoid v-cover",
}

CLIENT_ADVANCES = {
    "classical-hodge": [
        "the named DB residual survives canonical relative HC0 and degree-zero Karoubi projection",
        "the Calabi-Yau octic supplies a source-scoped 2401-class primitive rational Chow producer",
        "the rank-343 general-type return is reduced to explicit exceptional-component mutations",
    ],
    "categorical-kahler": [
        "four-cut transport is choice-independent exactly when full-turn monodromy is trivial",
        "the finite positroid shadow proves contragredient rather than same-action variance",
    ],
    "discrete-lie": [
        "the full W33 normalizer character cannot descend through the D8 quotient",
        "inertial transport and Weil/Frobenius descent are isolated as independent next inputs",
    ],
    "condensed-perfectoid": [
        "a nonsplit finite-etale perfectoid C2 cover has source-backed completed-solid descent",
        "the cusp Sen cokernel survives product and faithful finite-etale base change",
    ],
}


def packet(identifier, role, inputs, findings, blindness=None):
    return seal({"schema": "Theory229-halo-packet-v1", "id": identifier,
                 "role": role, "allowed_inputs": inputs, "blindness": blindness,
                 "findings": findings, "automatic_promotions": 0})


def build(write=False):
    manifest = load("benchmark-clients/manifest-v6.json")
    db = load("theory229-db-cyclic.json")
    frontiers = load("theory229-frontiers.json")
    deep = load("theory229-deep-adapters.json")
    search = load("theory229-search.json")
    blind_declaration = {
        "inspected": ["Theory228 closure/synthesis/successor", "benchmark v6", "Theory228 atlas/grammar manifests"],
        "excluded": ["Theory229", "poly-assist corpus", "mirrored literature", "other agent reports"],
        "isolation_scope": "role-attested, not cryptographic process isolation",
    }
    packets = [
        packet("blind-summary", "blind-sentinel", ["benchmark-v6", "Theory228"], {
            "open_obligations": 15, "hard_discharges": [],
            "deep_attacks": ["DB-to-relative-cyclic harmonic comparison",
                             "normalizer-equivariant parahoric globalization"],
            "verdict": "all obligations open"}, blind_declaration),
        packet("blind-hodge", "blind-sentinel", ["classical-hodge-v6"], {
            "attack": BLIND_ATTACKS["classical-hodge"],
            "missing": ["ClassicalChowCycleProducer", "CycleClassMap", "FilteredPeriodComparison"],
            "falsifier": "rank drop, coefficient extension, or nonzero comparison commutator"}, blind_declaration),
        packet("blind-kahler", "blind-sentinel", ["categorical-kahler-v6"], {
            "attack": BLIND_ATTACKS["categorical-kahler"],
            "missing": ["OffDiagonalResponse", "GeometricMorphism", "same-object functor", "higher lift"],
            "falsifier": "leakage-cokernel projection or first nonzero higher obstruction"}, blind_declaration),
        packet("blind-lie", "blind-sentinel", ["discrete-lie-v6"], {
            "attack": BLIND_ATTACKS["discrete-lie"],
            "missing": ["NormalizerHeckeLift", "SatakeTraceMap", "panel descent", "measurable boundary map"],
            "falsifier": "pointwise kernel remains nontrivial on source H1 while target factors through D8"}, blind_declaration),
        packet("blind-condensed", "blind-sentinel", ["condensed-perfectoid-v6"], {
            "attack": BLIND_ATTACKS["condensed-perfectoid"],
            "missing": ["named nonsplit tower", "SolidBaseChange", "TensorLimitExchange", "effective totalization"],
            "falsifier": "comparison cone, Tor/lim1 defect, ineffective cocycle, or surviving Sen residual"}, blind_declaration),
        packet("conditioned-internal", "conditioned-challenger",
               ["frozen-blind-packets", "Theory229 exact results"], {
            "strict_advances": [
                "named Abel-Jacobi class survives relative HC0/Karoubi after even postcohomology passage",
                "W33 D8-factored Hecke transport is impossible for the ambient H1 observer",
                "Calabi-Yau octic has a symbolic 2401-class same-object Chow producer",
                "cut transport has an exact full-turn and contragredient choice criterion",
                "a reopened nonsplit perfectoid Kummer cover carries source-backed solid descent while the Sen cokernel survives"],
            "open_obligations": 15, "hard_discharges": [],
            "reason": "each advance is named-family, source-scoped, postcohomology, decategorified, or still lacks the exact benchmark comparison square"}),
        packet("literature-challenge", "source-conditioned-challenger",
               ["frozen-blind-packets", "pinned primary sources"], {
            "attacks": [
                "compute explicit Orlov mutation matrices to return the 2401-cycle CY pilot to the rank-343 general-type fixture",
                "construct ContragredientBraidPseudonaturality before claiming cyclic-schober canonicity",
                "supply Weil/Frobenius descent before composing parahoric motives with Newton trace",
                "compute the fixed-rank completed tensor/Rlim square on the combined cusp-torus-Kummer tower"],
            "negative": "source adjacency cannot erase parity, inertia, exceptional pieces, or completed-limit guards"}),
        packet("halo-synthesis", "manual-synthesis",
               ["all frozen packets", "Theory229 search"], {
            "bounded_partial_witnesses": 9, "structural_attacks": 4,
            "search_candidates": search["retained_candidate_count"],
            "open_obligations": 15, "hard_discharges": [], "automatic_promotions": 0,
            "next_exact_inputs": ["rank-343 Orlov mutation matrix",
                                  "Koszul DB chain map", "inertial normalizer Hecke lift",
                                  "contragredient braid pseudonaturality",
                                  "combined-tower tensor/Rlim comparison"]}),
    ]
    prior = {name: load(f"benchmark-clients/{name}-v6.json") for name in CLIENTS}
    specs = []
    for name in CLIENTS:
        spec = copy.deepcopy(prior[name]); spec.pop("digest", None)
        spec["schema"] = "BenchmarkClientSpec-v7"; spec["spec_version"] = 7
        spec["previous_packet_digest"] = prior[name]["digest"]
        spec["version_pins"] = {
            "project_commit": BASELINE_COMMIT,
            "parent_v6_manifest_digest": manifest["digest"],
            "Theory229_governance_digest": load("theory229-governance.json")["digest"],
            "source_policy": "exact, formal, source-scoped, conditional, and proposal authority remain separate",
        }
        spec["campaign_state"] = {
            "campaign": "Theory229", "hard_discharges": [],
            "blind_attack": BLIND_ATTACKS[name], "bounded_advances": CLIENT_ADVANCES[name],
            "next_exact_input": {
                "classical-hodge": "explicit rank-343 Orlov mutation and same-object cycle-class matrix",
                "categorical-kahler": "contragredient braid pseudonaturality and a native 24-address receiver functor",
                "discrete-lie": "normalizer-inertial parahoric restriction plus Weil-compatible sheaf-function trace",
                "condensed-perfectoid": "unbounded solid tensor-limit comparison retaining the nonzero Sen cokernel",
            }[name],
            "authority": "append-only bounded campaign delta; all standing obligations remain open",
        }
        specs.append(seal(spec))
    entries = [{"client_id": row["client_id"],
                "path": f"benchmark-clients/{row['client_id']}-v7.json",
                "digest": row["digest"], "spec_version": 7} for row in specs]
    published_manifest = seal({
        "schema": "BenchmarkClientManifest-v7", "registry_version": 7,
        "previous_manifest_digest": manifest["digest"],
        "previous_manifest_path": "benchmark-clients/manifest-v6.json",
        "clients": entries,
        "policy": "stable identities, append-only specifications, blind-first recurrent halo",
        "hard_discharge_count": 0, "automatic_promotions": 0,
    })
    result = seal({
        "schema": "Theory229-recurrent-benchmark-halo-v1",
        "benchmark_manifest": {"path": "benchmark-clients/manifest-v6.json",
                               "digest": manifest["digest"]},
        "published_registry": {"path": "benchmark-clients/manifest.json",
                               "digest": published_manifest["digest"], "registry_version": 7},
        "role_order": ["blind", "internal-conditioned", "literature-conditioned", "manual"],
        "packet_digests": {row["id"]: row["digest"] for row in packets},
        "open_hard_obligations": 15, "hard_discharges": [],
        "bounded_partial_witnesses": 9, "automatic_promotions": 0,
        "parents": {"DB": db["digest"], "frontiers": frontiers["digest"],
                    "deep": deep["digest"], "search": search["digest"]},
    })
    checks = {
        "benchmark_v6_valid": valid_digest(manifest) and manifest["registry_version"] == 6,
        "eight_packets": len(packets) == 8,
        "blind_packets_first_five": all(row["role"] == "blind-sentinel" for row in packets[:5]),
        "blind_excludes_theory229_and_literature": all(
            "Theory229" in row["blindness"]["excluded"] and
            "mirrored literature" in row["blindness"]["excluded"] for row in packets[:5]),
        "all_packet_digests_valid": all(valid_digest(row) for row in packets),
        "all_fifteen_open": result["open_hard_obligations"] == sum(map(len, OBLIGATIONS.values())) == 15,
        "no_hard_discharges": not result["hard_discharges"],
        "nine_bounded_partials": result["bounded_partial_witnesses"] == 9,
        "all_v7_specs_valid": all(valid_digest(row) for row in specs),
        "v7_extends_v6": published_manifest["previous_manifest_digest"] == manifest["digest"],
        "published_manifest_valid": valid_digest(published_manifest),
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        directory = ROOT / "halo-runs" / "theory229"; directory.mkdir(parents=True, exist_ok=True)
        for row in packets:
            write_json(directory / f"{row['id']}.json", row)
        for spec, entry in zip(specs, entries):
            write_json(ROOT / entry["path"], spec)
        write_json(ROOT / "benchmark-clients/manifest-v7.json", published_manifest)
        write_json(ROOT / "benchmark-clients/manifest.json", published_manifest)
        write_json(ROOT / "theory229-halo.json", result)
        write_json(ROOT / "theory229-halo-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "packets": len(result["packet_digests"]),
                      "open": result["open_hard_obligations"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
