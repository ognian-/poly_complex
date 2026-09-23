#!/usr/bin/env python3
"""Bounded typed route exposure for Theory243; never an authority engine."""

from collections import deque
import json
from pathlib import Path


RULES = [
    # name, source, target, authority ceiling, guard debt, evidence
    ("mixed-restriction-D", "signed_Fermat_tangent", "normal_quadratic_D", "exact-local", (), "theory243-mixed-candidate.md"),
    ("polarized-normal-response", "normal_quadratic_D", "second_order_obstruction", "exact-local", (), "theory243-mixed-candidate.md"),
    ("second-order-to-full-scheme", "second_order_obstruction", "full_Hodge_scheme", "conditional", ("higher_order_arcs", "other_Hodge_equations"), "theory243-mixed-candidate.md"),
    ("Euler-reflection", "local_Mellin_period64", "cyclotomic_period_frame", "local-analytic", (), "theory243-period-frame.md"),
    ("cycle-Laplacian-metric", "cyclotomic_period_frame", "raw_period_Laplacian", "exact-frame", (), "theory243-period-frame.md"),
    ("Green-support-projection", "raw_period_Laplacian", "Chow_Gram_shape49", "exact-frame", (), "theory243-period-frame.md"),
    ("shape-to-rational-cycle-map", "Chow_Gram_shape49", "rational_period_Chow_map", "conditional", ("local_to_global_ray_map", "integral_2_primary", "branch_orientation_Tate", "actual_pairing"), "theory243-period-frame.md"),
    ("proper-filtered-nearby", "semistable_proper_SNC", "proper_filtered_GM", "source-scoped", (), "theory243-corpus.md"),
    ("local-ray-to-proper-GM", "cyclotomic_period_frame", "proper_filtered_GM", "conditional", ("local_to_global_ray_map", "rank_kernel", "branch_orientation_Tate"), "theory243-corpus.md"),
    ("proper-GM-to-rational-Chow", "proper_filtered_GM", "rational_period_Chow_map", "conditional", ("local_to_global_ray_map", "explicit_exceptional_pairing", "integral_2_primary", "double_locus_boundary"), "theory243-corpus.md"),
    ("selected-packet-to-classical-Hodge", "rational_period_Chow_map", "classical_Hodge", "conditional", ("arbitrary_X_alpha_cycle_coverage",), "theory243-plan.md"),
    ("Gamma-to-FoxH", "cyclotomic_period_frame", "native_FoxH", "conditional", ("Mellin_Barnes_contour", "sector_poles"), "theory243-corpus.md"),
    ("Thom-Sebastiani-surface", "Fermat_cone_sign_sector", "Fermat_primitive_Hodge301", "source-and-exact-local", (), "theory243-orthogonal-candidate.md"),
    ("Galois-Hodge-orbits", "Fermat_primitive_Hodge301", "rational_Hodge175", "exact-character", (), "theory243-orthogonal-candidate.md"),
    ("Lefschetz-one-one", "rational_Hodge175", "surface_divisors175", "classical-theorem", (), "theory243-orthogonal-candidate.md"),
    ("three-line-pairings", "Fermat_surface_lines", "line_span127", "exact-surface", (), "theory243-orthogonal-candidate.md"),
    ("surface-lines-to-global-Chow", "line_span127", "global_Chow_complement", "conditional", ("algebraic_Thom_Sebastiani_correspondence", "semistable_local_to_global", "projector_identification"), "theory243-orthogonal-candidate.md"),
    ("surface-divisors-to-global-Chow", "surface_divisors175", "global_Chow_complement", "conditional", ("explicit_non_line_divisors", "algebraic_Thom_Sebastiani_correspondence", "semistable_local_to_global"), "theory243-orthogonal-candidate.md"),
]

SEEDS = ("signed_Fermat_tangent", "local_Mellin_period64", "semistable_proper_SNC", "Fermat_cone_sign_sector", "Fermat_surface_lines")
TARGETS = {r[2] for r in RULES}


def run():
    outgoing = {}
    for r in RULES:
        outgoing.setdefault(r[1], []).append(r)
    routes = []
    for seed in SEEDS:
        queue = deque([(seed, (), (), ())])
        while queue:
            node, steps, debts, authorities = queue.popleft()
            if len(steps) >= 5:
                continue
            for name, source, target, authority, debt, evidence in outgoing.get(node, ()):
                new_steps = steps + (name,)
                new_debts = tuple(sorted(set(debts) | set(debt)))
                new_authorities = authorities + (authority,)
                if target in TARGETS:
                    routes.append({
                        "id": f"T243-S{len(routes)+1:02d}",
                        "seed": seed,
                        "target": target,
                        "rules": list(new_steps),
                        "guard_debt": list(new_debts),
                        "authority_ceiling": "conditional" if new_debts else "+".join(new_authorities),
                        "last_evidence": evidence,
                        "automatic_promotion": False,
                    })
                queue.append((target, new_steps, new_debts, new_authorities))
    assert routes
    assert any(r["target"] == "classical_Hodge" and "arbitrary_X_alpha_cycle_coverage" in r["guard_debt"] for r in routes)
    assert any(r["target"] == "native_FoxH" and "Mellin_Barnes_contour" in r["guard_debt"] for r in routes)
    assert any(r["target"] == "Chow_Gram_shape49" and not r["guard_debt"] for r in routes)
    return {
        "schema": "Theory243-guarded-adapter-search-v1",
        "baseline": "Theory242 atlas/grammar pinned in theory243-plan.md",
        "seeds": list(SEEDS),
        "depth_bound": 5,
        "rule_count": len(RULES),
        "routes": routes,
        "automatic_promotions": 0,
        "negative_scope": "No-path is bounded by the frozen slice, these rules and depth five; this is not search over all mathematics.",
    }


if __name__ == "__main__":
    packet = run()
    out = Path(__file__).resolve().parents[1] / "theory243-search.json"
    out.write_text(json.dumps(packet, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"rules": packet["rule_count"], "routes": len(packet["routes"]), "conditional": sum(bool(r["guard_debt"]) for r in packet["routes"])}))
