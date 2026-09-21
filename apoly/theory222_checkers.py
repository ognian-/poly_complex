#!/usr/bin/env python3
"""Independent arithmetic, certificate, and hostile reconstruction for Theory222."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory222_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


ARTIFACTS = (
    "construction-sketch", "spine", "interfaces", "residual", "hypergraph",
    "automata", "markov", "join", "bar", "shaded", "tube", "calibration",
    "benchmarks", "adjudication", "discovery",
)


def partition_key(degree, partition):
    return (int(degree), tuple(tuple(int(x) for x in block) for block in partition))


def verify_markov_circuit(markov):
    certificate = next(row["certificate"] for row in markov["correction_grammar"]
                       if row["class"] == "diagonal monomial basis gauge")
    coefficients = Counter(); rhs = 0
    for row in certificate["circuit"]:
        scale = int(row["coefficient"]); witness = row["witness"]; n = int(witness["n"])
        for key, sign, degree in (("lifted", 1, n + 1), ("right", 1, n + 1),
                                  ("left", -1, n), ("lowered", -1, n)):
            coefficients[partition_key(degree, witness[key])] += scale * sign
        rhs += scale * int(row["rhs"])
    coefficients += Counter()  # discard exact zero entries
    return {
        "support": len(certificate["circuit"]),
        "coefficient_residual": [[repr(key), value] for key, value in coefficients.items() if value],
        "rhs_residual": rhs,
        "contradiction": not any(coefficients.values()) and rhs != 0,
    }


def factor_exponents(type_rows):
    # These are the irreducibles exposed by the exact n=5 factor-type packet.  Count
    # them from strings independently of the generator's aggregation code.
    answer = Counter()
    for multiplicity, expression in type_rows:
        compact = expression.replace(" ", "")
        atoms = (
            ("x^2-7*x+7", "(x^2-7*x+7)"),
            ("x^2-5*x+5", "(x^2-5*x+5)"),
            ("x-2", "(x-2)"), ("x-1", "(x-1)"),
        )
        reduced = compact
        for name, token in atoms:
            if token in reduced:
                tail = reduced.split(token, 1)[1]
                power = int(tail[1:].split("*", 1)[0]) if tail.startswith("^") else 1
                answer[name] += int(multiplicity) * power
                reduced = reduced.replace(token + (f"^{power}" if power != 1 else ""), "", 1)
        # Remaining standalone x, optionally powered; no longer confuse it with quadratics.
        factors = [part for part in reduced.split("*") if part]
        for factor in factors:
            if factor == "x": answer["x"] += int(multiplicity)
            elif factor.startswith("x^"):
                answer["x"] += int(multiplicity) * int(factor[2:])
    return dict(answer)


def build(write=False):
    artifacts = {name: load(f"theory222-{name}.json") for name in ARTIFACTS}
    markov = artifacts["markov"]; join = artifacts["join"]; bar = artifacts["bar"]
    interfaces = artifacts["interfaces"]; hypergraph = artifacts["hypergraph"]
    circuit = verify_markov_circuit(markov)
    rectangle = next(row["certificate"] for row in markov["correction_grammar"]
                     if row["class"] == "separable cup/cap monomial weights")
    corners = rectangle["corner_defects"]
    alternating = corners[0] + corners[1] - corners[2] - corners[3]
    exponents = factor_exponents(join["degree_five_factor_types"])
    dimensions = [bar["chain_dimensions"][str(k)] for k in range(4)]
    ranks = [0] + [bar["boundary_ranks_mod_1000003"][str(k)] for k in range(1, 4)] + [0]
    homology = [dimensions[k] - ranks[k] - ranks[k + 1] for k in range(4)]
    hostile = artifacts["calibration"]["hostile_controls"]
    result = seal({
        "schema": "Theory222-independent-checker-escalation-v1",
        "artifact_digests": {name: row["digest"] for name, row in artifacts.items()},
        "independent_reconstruction": {
            "rectangle_alternating_sum": alternating,
            "gauge_circuit": circuit,
            "degree_five_factor_exponents": exponents,
            "bar_euler_characteristic": sum((-1) ** k * value
                                                for k, value in enumerate(dimensions)),
            "bar_homology_from_ranks": homology,
            "interface_partition": {
                "reviewed": interfaces["reviewed_count"],
                "provisional": interfaces["provisional_count"],
                "opaque": interfaces["opaque_count"],
                "live_theory222_clients": 7,
                "parent_total": interfaces["reviewed_count"] - 7
                    + interfaces["provisional_count"] + interfaces["opaque_count"],
            },
            "tube_isotropy_loops": [row["isotropy_loop_arrows"]
                                      for row in artifacts["tube"]["rotation_groupoid_rows"]],
        },
        "counterexamples": [
            {"id": f"T222-CX-{index:02d}", "name": row["name"],
             "source": row["input"], "target": row["target"],
             "status": "rejected" if row["rejected"] else "unexpectedly-reachable"}
            for index, row in enumerate(hostile, 1)
        ],
        "authority": "independent certificate arithmetic and cross-artifact invariants",
        "automatic_promotions": 0,
    })
    checks = {
        "all_artifact_digests_valid": all(valid_digest(row) for row in artifacts.values()),
        "rectangle_reconstructed": alternating == rectangle["alternating_sum"] != 0,
        "gauge_circuit_is_contradiction": circuit["contradiction"]
            and circuit["support"] == 12 and circuit["rhs_residual"] == 1,
        "degree_five_factor_exponents": exponents == {
            "x": 273, "x-1": 572, "x-2": 112,
            "x^2-5*x+5": 20, "x^2-7*x+7": 2,
        },
        "bar_rank_reconstruction": homology == [1, 54, 0, 0],
        "bar_euler_matches_homology": result["independent_reconstruction"]["bar_euler_characteristic"]
            == sum((-1) ** k * value for k, value in enumerate(homology)) == -53,
        "all_atlas_nodes_partitioned": result["independent_reconstruction"]["interface_partition"]["parent_total"]
            == hypergraph["indexed_nodes"] == 25771,
        "all_eight_hostiles_rejected": len(hostile) == 8 and all(row["rejected"] for row in hostile),
        "diagram_shape_diversity": len(hypergraph["shape_histogram"]) >= 7,
        "tube_isotropy_profile": result["independent_reconstruction"]["tube_isotropy_loops"]
            == [2, 8, 24, 80, 310],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-independent-checker-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-checkers.json", result)
        write_json(ROOT / "theory222-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "reconstruction": result["independent_reconstruction"],
                      "counterexamples": len(result["counterexamples"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
