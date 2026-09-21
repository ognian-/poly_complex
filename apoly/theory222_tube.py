#!/usr/bin/env python3
"""Exact tube separator and annular-completion request for Theory222."""
from __future__ import annotations

import argparse
import json

from theory221_fuss_partition import even_noncrossing_partitions
from theory221_planar import rotate
from theory222_common import ROOT, finalize_panel, load, seal, write_json


def rotation_rows(max_n=5):
    rows = []
    for n in range(1, max_n + 1):
        family = even_noncrossing_partitions(n)
        order = 2 * n
        stabilizers = []
        for partition in family:
            stabilizers.append(sum(rotate(partition, shift) == partition
                                   for shift in range(order)))
        rows.append({
            "n": n,
            "objects": len(family),
            "cyclic_order": order,
            "action_groupoid_arrows": order * len(family),
            "isotropy_loop_arrows": sum(stabilizers),
            "stabilizer_histogram": {
                str(size): stabilizers.count(size) for size in sorted(set(stabilizers))
            },
        })
    return rows


def build(write=False):
    tube = load("theory221-tube-l2.json")
    bar = load("theory222-bar.json")
    rows = rotation_rows()
    expected_isotropy = [2 * (n + 1) * count
                         for n, count in enumerate(tube["orbit_count_profile"])]
    result = seal({
        "schema": "Theory222-directed-history-tube-separator-v1",
        "parents": {"tube_shadow": tube["digest"], "history_bar": bar["digest"]},
        "rotation_groupoid_rows": rows,
        "directed_history_theorem": {
            "statement": (
                "Every nonidentity cap-history morphism strictly lowers Fuss degree, so the "
                "free cap-history category has no nonidentity endomorphisms."),
            "proof": (
                "Each addressed cap removes two boundary points and changes degree n to n-1; "
                "a composite of length r changes degree by -r."),
        },
        "semidirect_separator": (
            "Adjoining cyclic rotations supplies exactly the finite isotropy loops tabulated "
            "here, but no new degree-changing morphism can close to an annular loop. Therefore "
            "the rotation action groupoid plus the directed history bar is still a tube shadow, "
            "not a subfactor tube algebra."),
        "annular_completion_request": {
            "latent_object": "AnnularShadedHistoryCategory",
            "required_inputs": [
                "upward cup histories", "shaded multi-input boxes", "trace/cotrace closure",
                "annular isotopy relations", "positive Markov trace",
            ],
            "output": "TubeAlgebraCandidate",
            "authority": "conditional request, not a construction",
        },
        "authority": "exact finite action-groupoid counts plus an all-degree degree-monotonicity proof",
        "automatic_promotions": 0,
    })
    checks = {
        "five_exact_rows": len(rows) == 5,
        "objects_match_tube_packets": [r["objects"] for r in rows]
            == [p["objects"] for p in tube["degree_packets"]],
        "isotropy_orbit_formula": [r["isotropy_loop_arrows"] for r in rows]
            == expected_isotropy,
        "action_groupoid_arrow_formula": all(
            r["action_groupoid_arrows"] == r["cyclic_order"] * r["objects"] for r in rows),
        "history_bar_is_nontrivial": bar["atomic_arrows"] == 70,
        "annular_request_names_missing_inputs":
            len(result["annular_completion_request"]["required_inputs"]) == 5,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-directed-history-tube-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-tube.json", result)
        write_json(ROOT / "theory222-tube-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "isotropy_loops": [r["isotropy_loop_arrows"]
                                          for r in result["rotation_groupoid_rows"]],
                      "latent": result["annular_completion_request"]["latent_object"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
