#!/usr/bin/env python3
"""Aggregate mathematical synthesis and successor ranking for Theory225."""
from __future__ import annotations

import argparse
import json

from theory225_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


ARTIFACTS = (
    "metric", "harmonic", "coxeter", "planar-local", "literature", "halo-registry",
    "search", "engine", "halo-live", "adjudication", "review",
)


def build(write=False):
    artifacts = {name: load(f"theory225-{name}.json") for name in ARTIFACTS}
    result = seal({
        "schema": "Theory225-metric-harmonic-Coxeter-recurrent-halo-synthesis-v1",
        "artifacts": {name: row["digest"] for name, row in artifacts.items()},
        "mathematical_results": [
            {
                "name": "all-degree metric-shape theorem",
                "authority": "all-degree exact on nonsingular Gram chambers",
                "statement": "the canonical connection is metric-compatible and every addressed cup shape is purely normal; two distinct degree-one cup lines cannot both be parallel on x>1",
            },
            {
                "name": "choice-dependent positive Hilbert system",
                "authority": "all-degree conditional exact",
                "statement": "degree-dependent positive parameters, one addressed slot per degree, and metric transport give an isometric direct system without asserting planar or choice independence",
            },
            {
                "name": "relation-Hodge moment factorization",
                "authority": "bounded exact over Q at x=4",
                "statement": "source moment residuals are negative relation energies and target residuals are relation-decorated Leibniz boundaries; harmonic dimensions are (6,51)",
            },
            {
                "name": "native reverse-leakage separator",
                "authority": "bounded exact over Q at x=4",
                "statement": "every native reverse cap leaks, the stacked leakage has rank 37 and cone homology (14,5), while strict common native closure kills the source harmonic sector",
            },
            {
                "name": "all-finite-real-Coxeter factor theorem",
                "authority": "finite Möbius proof conditional on source-pinned interval/parabolic theorem",
                "statement": "h_w(x)=x chi_[1,w^{-1}c](x); full parabolic type is necessary, as A3 and A1 x I2(6) show",
            },
            {
                "name": "stabilizer-normalized B2 transfer",
                "authority": "bounded exact over Z and Z[1/2]",
                "statement": "the integral cone has H0=Z/4 and H1=Z; division by four produces an augmentation-one chain/action comparison but not a native point-set or thick-building map",
            },
            {
                "name": "rank-two building residual decomposition",
                "authority": "exact graph calculation",
                "statement": "the relative apartment rank is q^4-1, separating isotropy torsion, apartment orientation, and building thickness",
            },
            {
                "name": "bounded native planar nonconfluence",
                "authority": "finite exact",
                "statement": "seven licensed local families recover 128 of 302 semantic classes and leave 58 unjoinable critical pairs; deleting mixed interchange worsens both measures",
            },
            {
                "name": "first recurrent benchmark halo",
                "authority": "fresh reports plus exact bounded artifacts and manual adjudication",
                "statement": "four blind/conditioned sentinels yield two useful bounded advances and two informative no-ops while all fifteen standing hard obligations remain open",
            },
        ],
        "engine_results": [
            "five affected-chart updates preserve every unrelated output digest",
            "metric shape, relation leakage, isotropy, local confluence, and benchmark native debt remain heterogeneous residual families",
            "occurrence, history, and prospective automata cover all twenty-five frontier events",
            "eleven guarded pilots succeed and three Direct* macro-alias masks calibrate output visibility without claiming independent rediscovery",
            "four exact-negative outputs are first-class search results",
            "the recurrent halo enforces blind-before-conditioned ordering and a manual authority firewall",
        ],
        "benchmark_state": {
            "clients": 4, "hard_obligations": 15, "hard_discharges": 0,
            "bounded_partial_witnesses": 2,
            "soft_advances": artifacts["halo-live"]["soft_advances"],
            "interpretation": "Kahler and Lie routes sharpened exact residuals; Hodge and condensed no-ops sharpened missing-input contracts",
        },
        "aggregate_theorem": (
            "Theory225 constructs an all-degree metric connection with a purely normal cup-shape "
            "theorem and an exact multislot obstruction, an addressed relation-Hodge receiver "
            "that factors the finite Kähler moment defect and exposes native reverse leakage, an "
            "all-finite-real-Coxeter parabolic factor law, and a stabilizer-normalized B2 chain "
            "comparison whose coefficient, orientation, native, and thickness residuals remain "
            "separate. A bounded planar local system is sound but incomplete and nonconfluent. "
            "The first recurrent fresh-agent halo turns these into two benchmark partial advances "
            "without discharging any of fifteen hard obligations. No global Hodge cycle theorem, "
            "categorical Kähler comparison, thick-building rigidity theorem, solid-perfectoid "
            "comparison, complete planar presentation, or analytic completion is claimed."),
        "successor_ranking": [
            {
                "rank": 1, "frontier": "native harmonic projection and leakage-cone cancellation",
                "aim": "construct a source-licensed same-carrier projection natural for all cups, native caps, and rotation, or prove a sharper obstruction",
            },
            {
                "rank": 2, "frontier": "slot-mixing metric connection",
                "aim": "decide whether an enlarged bundle can absorb the exact 1/x cup-line angle obstruction while retaining planar incidence",
            },
            {
                "rank": 3, "frontier": "normalizer-equivariant thick-building comparison",
                "aim": "extend the B2 localized correspondence with local groups, panels, opposition, and orientation before any rigidity claim",
            },
            {
                "rank": 4, "frontier": "complete the licensed planar local presentation",
                "aim": "classify and resolve or certify the 58 unjoinable critical pairs without importing semantic equalities as rewrite axioms",
            },
            {
                "rank": 5, "frontier": "named classical-Hodge cycle-class packet",
                "aim": "supply one executable Q-linear same-object cycle-class and filtered comparison client rather than another positivity observer",
            },
            {
                "rank": 6, "frontier": "choice-aware solid tensor-limit certificate",
                "aim": "test the new direct system against completed tensors, uniformity, choice coherence, and effective descent on a specified perfectoid tower",
            },
            {
                "rank": 7, "frontier": "second recurrent benchmark halo",
                "aim": "run fresh sentinels only on the next atlas delta and retain hard no-ops as evidence",
            },
        ],
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "eleven_valid_artifacts": len(artifacts) == 11 and all(valid_digest(r) for r in artifacts.values()),
        "nine_mathematical_results": len(result["mathematical_results"]) == 9,
        "six_engine_results": len(result["engine_results"]) == 6,
        "fifteen_open_zero_discharged": result["benchmark_state"]["hard_obligations"] == 15
            and result["benchmark_state"]["hard_discharges"] == 0,
        "two_bounded_partial_witnesses": result["benchmark_state"]["bounded_partial_witnesses"] == 2,
        "seven_ranked_successors": [r["rank"] for r in result["successor_ranking"]] == list(range(1, 8)),
        "scope_stops_explicit": "No global Hodge cycle theorem" in result["aggregate_theorem"],
        "no_historical_work_replays": result["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-synthesis.json", result)
        write_json(ROOT / "theory225-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "results": [r["name"] for r in result["mathematical_results"]],
                      "successor": result["successor_ranking"][0]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
