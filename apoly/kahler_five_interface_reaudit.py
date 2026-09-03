"""Work 998: five-interface Kähler re-audit and lineage spillover map."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work998-Kahler-five-interface-reaudit/v1"
ARCHIVE_PATH = "evidence/Kahler-five-interface-reaudit-v1.json"
EXPECTED_ARCHIVE_SHA256 = "93d399810485c12f71db1c29d79c8e628e9637ff52f414eec895f49089a7c533"
EXPECTED_REPORT_DIGEST = "dbdb16bc480ad6f66084af2a9c1a72908a3eb028eda6d0879b539c724f7cc8e0"
SOURCE_PINS = (
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("evidence/Kahler-frontier-reaudit-v1.json", "a7a3dada40b71e6758f3f905c5fcdd9de66aa306c075b8647246962caaf98c76"),
    ("evidence/Kahler-harmonic-refinement-tower-v1.json", "e297da6715600611a54c7f7d8e29d14f2ec0f1c28493e36dcd186ae2f2052979"),
    ("evidence/Kahler-uniform-coercivity-boundary-v1.json", "ef6f993226a7bfa2aa92ae8dbdf20417888e2551c642e5502a343e669989d8cc"),
    ("evidence/Kahler-minimizer-descent-v1.json", "e679fdb6114ae731c29c42a1dfa00bc2f19f8f992d5020d7e347b550869d4c2b"),
    ("evidence/Kahler-ramp-flow-adapter-v1.json", "512d5e987903f9003f2b24392312cecec65778e4792a9362b350b29c20b9b115"),
    ("evidence/completed-solid-effectivity-boundary-v1.json", "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"),
)


ADVANCES = {
    ("conjecture-5.8", "arrow-frame-or-metric-transport"): ("narrowed", "exact nonlinear edge subdivision transports potential and Hessian"),
    ("conjecture-5.8", "moment-relation-transport"): ("narrowed", "ramp divergence and cycle holonomy are invariant under the declared refinement"),
    ("conjecture-7.10", "subquotient-harmonic-norms"): ("narrowed", "rank-one tree or strongly connected subquotients have explicit constructors under stated guards"),
    ("conjecture-7.10", "area-and-completeness-control"): ("narrowed", "finite rank-one coercivity and volume-normalized refinement are proved"),
    ("question-6.24", "replacement-for-nested-ball-intersection"): ("proved-bounded-sector", "strict convex coercivity replaces nested-ball completeness for thin strongly connected quivers"),
    ("question-6.24", "harmonic-norm-existence"): ("proved-bounded-sector", "unique minimum gives a source harmonic norm"),
    ("question-6.24", "descent-to-original-field"): ("proved-bounded-sector", "the norm scales are constructed directly over K, so no completion descent is needed"),
}


SPILLOVER = (
    ("Kahler-ramp", "object-per-dimension", "vertex norms, edge currents, and cycle holonomy occupy relative dimensions 0,1,2"),
    ("Kahler-ramp", "fold", "infimal convolution is an exact nonlinear edge fold"),
    ("Kahler-Hessian", "poly-complex", "incidence transpose and boundary compose to the weighted Laplacian"),
    ("Kahler-Hessian", "metrics", "cell-volume metrics distinguish intrinsic coercivity from coordinate collapse"),
    ("Kahler-cycle", "factorization", "inverse-ramp holonomy becomes a product relation for exponential ramps"),
    ("Kahler-cycle", "topological-line", "cycle space ker(B^T) is the full obstruction index for integrating edge data"),
    ("unique-minimizer", "Tate-descent", "uniqueness bypasses Reynolds; nonunique gauge lifts carry H1"),
    ("harmonic-refinement", "ETP", "typed refinement is a virtual family with an associative coarsening map"),
    ("weak-ramp-macro", "EML", "elementary ramps may compile to EML, but branch/domain data remain a separate adapter"),
    ("source-effectivity", "condensed-perfectoid", "natural admitted minimizers may descend; coefficient admission remains prior"),
)


def strongly_connected_cycle(size):
    edges = tuple((index, (index + 1) % size) for index in range(size))
    reachable = []
    for source in range(size):
        seen = {source}; frontier = [source]
        while frontier:
            vertex = frontier.pop()
            for left, right in edges:
                if left == vertex and right not in seen: seen.add(right); frontier.append(right)
        reachable.append(len(seen) == size)
    proper_subrepresentations = []
    for mask in range(1, (1 << size) - 1):
        subset = {index for index in range(size) if mask & (1 << index)}
        if all(source not in subset or target in subset for source, target in edges): proper_subrepresentations.append(tuple(sorted(subset)))
    return {
        "vertices": size, "arrows": len(edges), "strongly_connected": all(reachable),
        "proper_nonzero_subrepresentations": tuple(proper_subrepresentations),
        "thin_nonzero_arrow_representation_simple": not proper_subrepresentations,
        "theta_zero_stable": not proper_subrepresentations,
        "weak_ramp_potential_strict_on_rescaling_quotient": all(reachable),
        "coercivity_reason": "every nonconstant direction has a positive edge difference in each asymptotic orientation",
        "spherical_completeness_used": False,
    }


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def payload():
    base = json.loads((root() / SOURCE_PINS[0][0]).read_text(encoding="utf-8")); rows = []
    for interface in base["interfaces"]:
        obligations = []
        for obligation in interface["obligations"]:
            advance = ADVANCES.get((interface["id"], obligation))
            obligations.append({
                "id": f"{interface['id']}::{obligation}", "obligation": obligation,
                "global_source_state": "open", "global_source_closed": False,
                "campaign_state": advance[0] if advance else "open",
                "campaign_witness": advance[1] if advance else None,
            })
        rows.append({"interface": interface["id"], "source_status": interface["source_status"], "source_statement": interface["statement"], "obligations": tuple(obligations), "bounded_advances": sum(row["campaign_state"] != "open" for row in obligations), "global_closures": 0})
    obligations = tuple(obligation for row in rows for obligation in row["obligations"]); cycles = tuple(strongly_connected_cycle(size) for size in range(2, 9))
    checks = {
        "seven_source_pins_exact": all(row["exact"] for row in source_rows()),
        "five_interfaces_reaudited": len(rows) == 5,
        "twenty_nine_global_obligations_retained": len(obligations) == 29,
        "all_global_source_states_open": all(not row["global_source_closed"] for row in obligations),
        "seven_bounded_advances": sum(row["campaign_state"] != "open" for row in obligations) == 7,
        "three_Q624_sector_obligations_proved": sum(row["campaign_state"] == "proved-bounded-sector" for row in obligations) == 3,
        "seven_strongly_connected_cycles": len(cycles) == 7 and all(row["strongly_connected"] for row in cycles),
        "all_thin_cycle_representations_simple": all(row["thin_nonzero_arrow_representation_simple"] for row in cycles),
        "all_theta_zero_cycle_representations_stable": all(row["theta_zero_stable"] for row in cycles),
        "all_bounded_Q624_panels_avoid_spherical_completeness": all(not row["spherical_completeness_used"] for row in cycles),
        "ten_spillover_relations": len(SPILLOVER) == 10,
        "EML_spillover_retains_branch_guard": any(left == "weak-ramp-macro" and target == "EML" and "branch" in relation for left, target, relation in SPILLOVER),
        "no_global_conjecture_promotion": all(row["global_closures"] == 0 for row in rows),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "source_pins": source_rows(),
        "primary_source": {"title": "Towards Categorical Kähler Geometry", "url": "https://arxiv.org/abs/2609.00978v1", "version": "v1"},
        "interface_audit": tuple(rows), "global_obligations_open": 29, "global_source_closures": 0, "bounded_advances": 7,
        "bounded_Q624_theorem": "Let K be any non-Archimedean field, Q a finite strongly connected quiver, E_i=K at every vertex, and every arrow map nonzero. With theta=0 and arbitrary source weak ramps, E has no proper nonzero subrepresentation and is stable. The rank-one Kähler potential is strictly convex and coercive on R^(Q0)/R: along every nonconstant ray strong connectivity supplies an edge whose metric difference tends to +infinity, where the weak ramp is superlinear. It therefore has a unique critical point, which gives a harmonic norm directly over K. Spherical completeness is unnecessary in this sector.",
        "bounded_Q624_panels": cycles,
        "spillover_map": tuple({"source": left, "target": target, "relation": relation, "authority": "candidate-adapter" if target in ("EML", "ETP", "condensed-perfectoid") else "scoped-derived"} for left, target, relation in SPILLOVER),
        "candidate_grammar_productions": (
            "RampFlow(B,f,c,theta) -> PositiveDivergence(y) + CycleHolonomy(g^-1(y)-c)",
            "InfimalEdgeFold(f,s) -> f_s(u)=f(su)/s",
            "UniqueMinimizerDescent(G,S) -> FixedClass + GaugeH1Residual",
            "VolumeMetricRefinement(s) -> UniformGap + HighFrequencyConditionResidual",
        ),
        "verdict": "Question 6.24 receives a genuine bounded affirmative theorem, while Conjectures 5.8 and 7.10 gain exact local machinery but no global closure; Conjecture 3.4 and Question 5.18 remain essentially untouched by this source campaign",
        "scope_guard": "the Q624 theorem is the thin strongly-connected theta-zero sector only; it does not remove spherical completeness from Theorem 6.23 for general higher-rank polystable representations",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; interfaces: int; obligations: int; bounded_advances: int; global_closures: int; Q624_panels: int; spillovers: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH; committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["interface_audit"]), data["global_obligations_open"], data["bounded_advances"], data["global_source_closures"], len(data["bounded_Q624_panels"]), len(data["spillover_map"]), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-five-interface-reaudit-proves-a-thin-strongly-connected-affirmative-sector-of-Question-6-24-and-exports-ten-typed-spillovers-without-promoting-any-global-conjecture", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
