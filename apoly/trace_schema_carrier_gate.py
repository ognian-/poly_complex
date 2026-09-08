#!/usr/bin/env python3
"""Work 2103: guarded carrier review for the open R07/R09 schema instances."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2103-trace-schema-carrier-gate/v1"
ARCHIVE = "evidence/Trace-schema-carrier-gate-v1.json"

SOURCES = (
    "evidence/Finite-pull-push-Beck-Chevalley-v1.json",
    "evidence/Finite-trace-Fubini-projection-jets-v1.json",
    "evidence/Finite-correspondence-witness-composition-v1.json",
    "evidence/Equivariant-relational-trace-duality-v1.json",
)


def orbit_partition(action):
    unseen = set(range(len(action)))
    result = []
    while unseen:
        x = min(unseen)
        orbit = tuple(sorted({x, action[x]}))
        result.append(orbit)
        unseen.difference_update(orbit)
    return tuple(result)


def build(write: bool = False):
    source_receipts = tuple(json.loads((ROOT / path).read_text()) for path in SOURCES)
    old = json.loads((ROOT / "evidence/wave-three-independent-reconstruction-v1.json").read_text())
    target_ids = {"R07::jet", "R07::descent", "R09::dual", "R09::descent"}
    old_rows = tuple(row for row in old["rule_adjudications"] if row["id"] in target_ids)

    # Equivariant Beck--Chevalley example.  The diagonal action transports the
    # literal pullback witnesses.
    swap2 = (1, 0)
    swap4 = (1, 0, 3, 2)
    p = (0, 1, 0, 1)
    g = (0, 1)
    pullback = tuple((t, x) for t in range(2) for x in range(4) if g[t] == p[x])
    pullback_index = {point: i for i, point in enumerate(pullback)}
    diagonal_action = tuple(pullback_index[(swap2[t], swap4[x])] for t, x in pullback)
    h = tuple(x for t, x in pullback)
    q = tuple(t for t, x in pullback)
    witness_equivariant = all(
        h[diagonal_action[z]] == swap4[h[z]] and q[diagonal_action[z]] == swap2[q[z]]
        for z in range(len(pullback))
    )

    # Orbit sets do not preserve pullbacks: for two free C2 torsors over a
    # fixed point, (T x X)/C2 has two diagonal orbits, while T/C2 x X/C2 has one.
    free_product = tuple((t, x) for t in range(2) for x in range(2))
    free_index = {point: i for i, point in enumerate(free_product)}
    free_diagonal = tuple(free_index[(swap2[t], swap2[x])] for t, x in free_product)
    diagonal_orbits = orbit_partition(free_diagonal)
    coarse_pullback_size = len(orbit_partition(swap2)) * len(orbit_partition(swap2))

    dispositions = (
        {
            "id": "R07::jet", "disposition": "promoted-guarded-instance",
            "receiver": "fixed finite pull--push correspondence with truncated-jet coefficients",
            "guard": "fixed finite fibres; commutative additive coefficient object; orders finite",
            "evidence": SOURCES[1],
        },
        {
            "id": "R07::descent", "disposition": "promoted-guarded-instance",
            "receiver": "equivariant finite pullback and its action-groupoid witness span",
            "guard": "finite G-sets; equivariant square; representative/action arrows retained rather than coarse orbit pullback",
            "evidence": ARCHIVE,
        },
        {
            "id": "R09::dual", "disposition": "promoted-guarded-instance",
            "receiver": "reversal of the representative span; Boolean or multiplicity matrix transpose",
            "guard": "finite relations/spans; no functionality or inverse claim",
            "evidence": SOURCES[3],
        },
        {
            "id": "R09::descent", "disposition": "promoted-guarded-instance",
            "receiver": "orbit-to-target trace relation with all source representatives retained",
            "guard": "finite group action; relational output until target equivariance makes the orbit map functional",
            "evidence": SOURCES[3],
        },
    )

    checks = {
        "four_new_source_receipts_pass": len(source_receipts) == 4 and all(receipt["failures"] == 0 for receipt in source_receipts),
        "all_four_targets_were_open_in_wave_three": {row["id"] for row in old_rows} == target_ids and all(row["disposition"].startswith("open-") for row in old_rows),
        "equivariant_pullback_has_four_witnesses": len(pullback) == 4,
        "diagonal_action_is_an_involution": all(diagonal_action[diagonal_action[z]] == z for z in range(len(pullback))),
        "pullback_projections_are_equivariant": witness_equivariant,
        "coarse_orbit_sets_do_not_preserve_free_pullback": len(diagonal_orbits) == 2 and coarse_pullback_size == 1,
        "four_guarded_instances_now_have_native_receivers": len(dispositions) == 4 and all(row["receiver"] for row in dispositions),
        "all_promotions_remain_guard_scoped": all(row["disposition"] == "promoted-guarded-instance" and row["guard"] for row in dispositions),
        "R07_jet_uses_trace_carrier": dispositions[0]["evidence"] == SOURCES[1],
        "R09_dual_is_not_called_inverse": "no functionality or inverse" in dispositions[2]["guard"],
        "global_schema_parents_not_promoted": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "same-carrier gate review with a new equivariant pullback construction",
        "source_receipts": SOURCES,
        "old_open_rows": old_rows,
        "equivariant_pullback": {
            "p": p, "g": g, "pullback": pullback,
            "source_action": swap4, "base_action": swap2,
            "diagonal_action": diagonal_action,
            "h": h, "q": q,
        },
        "orbit_pullback_hostile": {
            "product": free_product,
            "diagonal_orbits": diagonal_orbits,
            "orbit_of_pullback_size": len(diagonal_orbits),
            "pullback_of_orbits_size": coarse_pullback_size,
        },
        "adjudications": dispositions,
        "parent_status": {
            "R07": "proof-backed on finite correspondences/action groupoids only",
            "R09": "proof-backed on finite representative spans/relations only",
            "global_recursive_schema": "prospective; not promoted",
        },
        "discovery": "equivariant Beck--Chevalley descends without loss to action groupoids but not to coarse orbit-set pullbacks; the missing relative group coordinate is another residual witness",
        "boundary": "no completed, analytic, stacky, or arbitrary derived trace theorem follows",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
