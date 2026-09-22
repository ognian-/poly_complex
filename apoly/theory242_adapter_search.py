#!/usr/bin/env python3
"""Small typed, guarded search over the new Theory 242 construction slice.

This is a proposal generator.  It deliberately keeps guard debts visible;
receiver-local mathematics, not graph reachability, grants authority.
"""

import json
from collections import deque
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Rule:
    name: str
    source: str
    target: str
    authority: str
    debt: tuple[str, ...] = ()
    evidence: str = ""


RULES = [
    Rule("ordered-difference", "ordered_pair", "anti_cycle", "proved", evidence="theory241-globalization.json"),
    Rule("square-98-projector", "anti_cycle", "relative_projector", "proved", evidence="theory242-fold-projector.md"),
    Rule("rational-invariant-descent", "relative_projector", "unordered_projector", "proved", evidence="theory242-fold-projector.md"),
    Rule("section-descent", "anti_cycle", "unordered_generator", "conditional", ("orientation_section",), "theory242-fold-projector.md"),
    Rule("local-product-thimbles", "collision_selected49", "local_period64", "proved-local", evidence="theory242-mellin-fourier.md"),
    Rule("finite-Fourier-inversion", "local_period64", "Fourier_response49", "proved-local", evidence="theory242-mellin-fourier.md"),
    Rule("unweighted-phase-fold", "local_period64", "phase_average_zero", "proved-local", evidence="theory242-mellin-fourier.md"),
    Rule("quadratic-sign-invariance", "local_period64", "period_square_invariant", "proved-local", evidence="theory242-mellin-fourier.md"),
    Rule("period-square-to-Chow-Casimir", "period_square_invariant", "Chow_Casimir49", "conditional", ("same_family_Gauss_Manin", "rational_polarization_comparison"), "theory242-psrdic-response-chart.md"),
    Rule("existing-Chow-Casimir", "collision_selected49", "Chow_Casimir49", "proved-selected", evidence="theory240-collision-mathematics.json"),
    Rule("collision-to-smooth-Hessian", "collision_selected49", "smooth_second_response", "conditional", ("same_family_Gauss_Manin", "filtered_transport"), "theory242-second-response.md"),
    Rule("selected-second-response", "signed_Fermat_W", "pure_W_obstruction", "proved-selected", evidence="theory242-second-response.md"),
    Rule("full-Hodge-scheme-from-pure-slice", "pure_W_obstruction", "full_Hodge_scheme", "conditional", ("mixed_incidence_Hessian", "higher_order_deformations"), "theory242-second-response.md"),
    Rule("relative-projector-to-arbitrary-Hodge", "unordered_projector", "classical_Hodge", "conditional", ("arbitrary_X_alpha_coverage",), "theory242-fold-projector.md"),
    Rule("multivariate-V-to-filtered-comparison", "source_multivariate_V", "filtered_nearby_comparison", "conditional", ("actual_holonomic_Gauss_Manin", "semistable_SNC_model"), "theory242-corpus.md"),
    Rule("Gamma-packet-to-Fox-H", "local_period64", "FoxH_native", "conditional", ("Mellin_Barnes_contour", "sector_and_pole_separation"), "theory242-mellin-fourier.md"),
]

SEEDS = ("ordered_pair", "collision_selected49", "signed_Fermat_W", "source_multivariate_V")
TARGETS = {
    "relative_projector", "unordered_projector", "unordered_generator",
    "Fourier_response49", "phase_average_zero", "period_square_invariant",
    "Chow_Casimir49", "smooth_second_response", "pure_W_obstruction",
    "full_Hodge_scheme", "classical_Hodge", "filtered_nearby_comparison",
    "FoxH_native",
}


def run():
    outgoing = {}
    for rule in RULES:
        outgoing.setdefault(rule.source, []).append(rule)
    routes = []
    for seed in SEEDS:
        frontier = deque([(seed, (), ())])
        while frontier:
            node, path, debt = frontier.popleft()
            if len(path) >= 4:
                continue
            for rule in outgoing.get(node, ()):
                new_path = path + (rule.name,)
                new_debt = tuple(sorted(set(debt) | set(rule.debt)))
                if rule.target in TARGETS:
                    routes.append({
                        "id": f"T242-S{len(routes)+1:02d}",
                        "seed": seed,
                        "target": rule.target,
                        "rules": list(new_path),
                        "guard_debt": list(new_debt),
                        "status": "checked-route" if not new_debt else "conditional-candidate",
                        "last_evidence": rule.evidence,
                    })
                frontier.append((rule.target, new_path, new_debt))
    assert len(routes) >= 12
    assert any(r["target"] == "classical_Hodge" and "arbitrary_X_alpha_coverage" in r["guard_debt"] for r in routes)
    assert any(r["target"] == "FoxH_native" and "Mellin_Barnes_contour" in r["guard_debt"] for r in routes)
    assert any(r["target"] == "unordered_generator" and "orientation_section" in r["guard_debt"] for r in routes)
    return {
        "schema": "Theory242-guarded-adapter-search-v1",
        "baseline": "Theory241 atlas/grammar; Theory242 exact local additions",
        "depth_bound": 4,
        "seeds": list(SEEDS),
        "rule_count": len(RULES),
        "routes": routes,
        "automatic_promotions": 0,
        "negative_scope": "No-path and guard debt are bounded by this finite slice, rule set, and depth 4.",
    }


if __name__ == "__main__":
    result = run()
    target = Path(__file__).resolve().parents[1] / "theory242-search.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"routes": len(result["routes"]), "guarded": sum(bool(r["guard_debt"]) for r in result["routes"]), "promotions": 0}))
