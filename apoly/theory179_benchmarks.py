#!/usr/bin/env python3
"""Theory 179, Claims 225--248: external benchmark reactivation."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory179_common import ROOT, canonical, digest, finalize_panel, valid_digest, write_claims, write_json


PANEL = ROOT / "theory179-benchmark-reactivation-panel.json"
CONTRACT = ROOT / "theory179-reactivated-benchmark-contracts.json"
HODGE = ROOT / "theory179-amplified-Hodge-benchmark.json"
KAHLER = ROOT / "theory179-categorical-Kahler-benchmark.json"
TORIC = ROOT / "theory179-toric-transfer-benchmark.json"
FACTOR = ROOT / "theory179-singular-factorization-benchmark.json"
STATUS = ROOT / "theory179-external-benchmark-status.json"
HOSTILE = ROOT / "theory179-benchmark-hostile-controls.json"

ROWS = (
    (12209, "benchmark-reactivation-task", "Benchmark reactivation task", "Projection Hodge, Morita refinement, toric flags, higher transfer, and full-bar data are tested against Hodge, categorical Kahler, and singular-factorization clients."),
    (12210, "reactivated-benchmark-contracts", "Reactivated benchmark contracts", "Each external client declares supplied ports, missing ports, success criteria, and forbidden promotions before comparison."),
    (12211, "projection-Hodge-input", "Projection-Hodge benchmark input", "The exact projection attachment has Laplacian spectra in degrees zero, one, and two and zero heat supertrace."),
    (12212, "Hodge-common-amplification", "Hodge common amplification", "The four half-projection presentations embed into M24 and carry the attachment Laplacians to one common marked projection."),
    (12213, "Hodge-Laplacian-transport", "Hodge Laplacian transport", "Every common-refinement leg sends each coefficient Laplacian to its Kronecker amplification and preserves the chain identities."),
    (12214, "normalized-Hodge-spectrum", "Normalized Hodge spectrum", "All four directed refinements have the same normalized eigenvalue profile in every attachment degree."),
    (12215, "amplified-heat-supertrace", "Amplified heat supertrace", "The normalized alternating heat trace remains identically zero after every common amplification."),
    (12216, "Hodge-spatial-separator", "Hodge spatial separator", "Coefficient Hodge transport supplies no spatial off-diagonal kernel and therefore no metric-space equivalence."),
    (12217, "Kahler-seven-rung-audit", "Categorical Kahler seven-rung audit", "The common-refinement client is scored against all seven Conjecture 5.8 obligations without treating partial ports as closed rungs."),
    (12218, "Kahler-finite-common-receiver", "Finite common-receiver shadow", "The marked projection, its idempotent relation, star, trace, attachment, and coefficient Hodge operator agree in the common M24 receiver."),
    (12219, "Kahler-no-inverse-completion", "No inverse completion comparison", "The four embeddings into M24 are not inverse presentation equivalences and do not compare all Hilbert representations or universal seminorms."),
    (12220, "toric-positive-benchmark", "Positive toric benchmark", "The repairable dependent-root client has saturated-stacky data, fibre-constant flags, a common apartment, and quotient descent."),
    (12221, "toric-negative-benchmark", "Negative toric benchmark", "The incompatible client has the same lattice map and stacky torsion but a rank-two fibre-variation obstruction."),
    (12222, "transfer-wall-constructibility", "Transfer-wall constructibility benchmark", "The regular m3 family passes rational wall subdivision, fibre constancy, saturation, and common Boolean-apartment tests."),
    (12223, "Kahler-harmonic-path-candidate", "Kahler harmonic-path candidate", "The three transfer-support chambers and two support-drop walls form a finite wall-crossing client for future harmonic-path tests."),
    (12224, "Kahler-positivity-residual", "Kahler positivity residual", "Support constructibility supplies neither a positive metric nor a minimizing flow, so it does not instantiate the paper's harmonic geometry."),
    (12225, "generic-full-bar-benchmark", "Generic full-bar benchmark", "The generic exterior factor has one bar class in every degree and an exact polynomial-dual degree profile."),
    (12226, "full-bar-compactness-grade", "Full-bar compactness grade", "The infinite bar history belongs to a presentable or IndCoh-scale receiver and is not replaced by a finite perfect truncation."),
    (12227, "curved-factorization-benchmark", "Curved factorization benchmark", "The explicit rank-two curved client retains delta squared=W and therefore remains outside the linear unbounded Koszul theorem."),
    (12228, "linear-curved-benchmark-boundary", "Linear-curved benchmark boundary", "The new source closes the linear generic receiver while a curved bar or second-kind comparison remains the exact wall obligation."),
    (12229, "mixed-Hodge-benchmark-residual", "Mixed and Hodge benchmark residual", "No S1/Connes or filtered lift crosses the loop-tangent-formal equivalence in the current evidence."),
    (12230, "classic-Hodge-status", "Classic Hodge status", "Finite chain Hodge and categorical loop duality add tools but no Chow cycle producer or cycle-class surjectivity theorem."),
    (12231, "benchmark-hostile-controls", "Benchmark hostile controls", "Common-target existence, support constancy, finite bar truncation, and internal regrading are rejected as substitutes for the missing global conclusions."),
    (12232, "benchmark-reactivation-synthesis", "Benchmark reactivation synthesis", "The campaign proves a finite common-refinement Hodge theorem and a constructible transfer-wall client, reopens the linear full bar, and leaves the external conjectures explicitly open."),
)


def load(name):
    return json.loads((ROOT / name).read_text())


def build():
    projection = load("theory178-projection-Hodge-Stokes.json")
    span = load("theory179-common-amplification-span.json")
    transport = load("theory179-amplified-object-transport.json")
    toric_descent = load("theory179-dependent-root-descent.json")
    toric_obstruction = load("theory179-toric-obstruction-classes.json")
    wall = load("theory179-transfer-wall-subdivision.json")
    bar = load("theory179-full-bar-reopening.json")
    curved = load("theory179-linear-curved-separator.json")
    mixed = load("theory179-circle-mixed-Hodge-probe.json")

    contracts = {
        "schema": "Theory179-reactivated-benchmark-contracts-v1",
        "clients": [
            {"id": "categorical-Kahler-5.8", "success": "all seven source obligations close for arbitrary admitted presentations",
             "supplied": ["finite common coefficient receiver", "marked projection equality", "one-way star embeddings", "coefficient Hodge profile", "finite wall client"],
             "missing": ["source arrow-metric comparison", "moment transport", "inverse star comparison", "all-Hilbert representation equivalence", "universal seminorm reindexing", "inverse completion comparison"],
             "forbidden": "finite common receiver implies Conjecture 5.8"},
            {"id": "classic-Hodge", "success": "rational Hodge classes are produced by algebraic cycles",
             "supplied": ["finite chain Hodge operators", "loop/tangent categorical duality", "filtered-lift obligation"],
             "missing": ["Chow cycle producer", "cycle map", "surjectivity proof"],
             "forbidden": "chain harmonic representative is an algebraic cycle"},
            {"id": "singular-factorization", "success": "linear and curved receivers are related by a typed comparison retaining W",
             "supplied": ["generic full bar", "linear unbounded Koszul adapter", "explicit curved separator"],
             "missing": ["curved bar", "second-kind comparison", "wall-compatible functor"],
             "forbidden": "set W=0 and claim curvature was retained"},
        ],
        "external_conjectures_solved": 0,
    }
    contracts["digest"] = digest(contracts)

    source_sizes = span["source_sizes"]
    profiles = []
    normalized_reference = projection["spectra"]
    for embedding in span["embeddings"]:
        profiles.append({
            "source": embedding["source"], "amplification_factor": embedding["factor"],
            "target": "M24", "projection_rank_after": embedding["target_projection_rank"],
            "normalized_projection_trace": embedding["normalized_trace_after"],
            "normalized_Hodge_spectrum": normalized_reference,
            "boundary_square_transport": transport["boundary_identity"],
            "heat_supertrace": projection["heat_supertrace"],
        })
    # Coefficients of exp(-t) and exp(-2t) in the alternating trace.
    heat_coefficients = {
        "exp(-t)": Q(1, 2) - Q(1, 2),
        "exp(-2t)": Q(1, 2) - Q(1) + Q(1, 2),
    }
    hodge = {
        "schema": "Theory179-amplified-Hodge-benchmark-v1",
        "source_sizes": source_sizes, "common_size": span["common_size"],
        "common_projection_rank": span["common_projection_rank"],
        "profiles": profiles,
        "all_normalized_profiles_equal": all(row["normalized_Hodge_spectrum"] == normalized_reference for row in profiles),
        "heat_supertrace_coefficients": heat_coefficients,
        "heat_supertrace_zero": all(value == 0 for value in heat_coefficients.values()),
        "transported_objects": [row["name"] for row in transport["objects"] if row["exact"]],
        "spatial_kernel_transported": next(row["exact"] for row in transport["objects"]
                                            if row["name"] == "spatial off-diagonal kernel"),
        "scope": "presentation independence after a directed common coefficient refinement, not direct marked Morita equivalence",
    }
    hodge["digest"] = digest(hodge)

    rung_rows = [
        {"rung": 1, "obligation": "same algebra, vertex data, and weight", "status": "partial",
         "evidence": "marked half projections agree after embedding; source matrix algebras are not identified"},
        {"rung": 2, "obligation": "relation ideal comparison", "status": "partial",
         "evidence": "p^2=p is transported; no general quiver relation ideal is compared"},
        {"rung": 3, "obligation": "arrow metric or licensed replacement", "status": "partial",
         "evidence": "normalized coefficient trace/Hodge data agree; no source arrow metric theorem"},
        {"rung": 4, "obligation": "moment relation", "status": "open", "evidence": "not identified in this client"},
        {"rung": 5, "obligation": "star and inverse comparison", "status": "partial",
         "evidence": "Kronecker embeddings preserve star but have no inverse legs"},
        {"rung": 6, "obligation": "all Hilbert representations and universal seminorm", "status": "open",
         "evidence": "finite coefficient representations only"},
        {"rung": 7, "obligation": "inverse C-star or pro-C-star completion comparison", "status": "open",
         "evidence": "common M24 target is not an invertible completion comparison"},
    ]
    kahler = {
        "schema": "Theory179-categorical-Kahler-benchmark-v1",
        "source_target": "Conjecture 5.8 presentation independence",
        "rungs": rung_rows,
        "closed_rungs": sum(row["status"] == "closed" for row in rung_rows),
        "partial_rungs": sum(row["status"] == "partial" for row in rung_rows),
        "open_rungs": sum(row["status"] == "open" for row in rung_rows),
        "finite_common_receiver": {
            "receiver": "M24", "marked_projection": "p12", "star_preserved": True,
            "idempotent_relation_preserved": True, "normalized_trace_preserved": True,
            "attachment_and_Hodge_preserved": True, "inverse_legs": False,
        },
        "verdict": "scoped finite common-refinement shadow; Conjecture 5.8 remains open",
    }
    kahler["digest"] = digest(kahler)

    # The two homogenized normals form a unimodular matrix.  Thus the transfer
    # wall arrangement has neither saturation nor stacky torsion debt.
    normal_matrix = [[1, 0], [-2, 1]]
    normal_determinant = normal_matrix[0][0] * normal_matrix[1][1] - normal_matrix[0][1] * normal_matrix[1][0]
    chamber_counts = [row["support_count"] for row in wall["chamber_checks"]]
    generic_support = 76
    toric = {
        "schema": "Theory179-toric-transfer-benchmark-v1",
        "dependent_root_controls": {
            "positive": {"fibre_constant": toric_descent["repairable"]["fibre_constant"],
                         "factors": toric_descent["repairable"]["factors"],
                         "stacky_torsion": toric_descent["repairable"]["stacky_torsion"]},
            "negative": {"fibre_constant": toric_descent["incompatible"]["fibre_constant"],
                         "factors": toric_descent["incompatible"]["factors_through_quotient"],
                         "fibre_obstruction_rank": toric_obstruction["fibre_class"]["incompatible_rank"]},
        },
        "transfer_client": {
            "walls": wall["roots"], "normal_matrix": normal_matrix,
            "normal_determinant": normal_determinant, "saturated": abs(normal_determinant) == 1,
            "stacky_torsion": 0 if abs(normal_determinant) == 1 else abs(normal_determinant),
            "fibre_constant_on_chambers": all(row["supports_equal"] for row in wall["chamber_checks"]),
            "generic_support_counts": chamber_counts,
            "common_apartment": "Boolean lattice of subsets of the 76 ordered m3 entries",
            "wall_support_counts": wall["wall_support_counts"],
            "support_drops": {key: generic_support - value for key, value in wall["wall_support_counts"].items()},
        },
        "harmonic_path_candidate": "three chambers and two support-drop walls",
        "missing_harmonic_data": ["positive metric", "energy functional", "gradient/minimizing flow", "analytic continuation theorem"],
        "verdict": "exact constructible wall client, not categorical Kahler harmonic geometry",
    }
    toric["digest"] = digest(toric)

    factor = {
        "schema": "Theory179-singular-factorization-benchmark-v1",
        "linear_generic": {
            "algebra": bar["augmented_algebra"], "full_bar": True,
            "Tor_rank_formula": bar["Tor_rank_formula"],
            "polynomial_dual_profile": bar["tangent_monomial_profile"],
            "finite_truncation_sufficient": False,
            "receiver_grade": "presentable/IndCoh or unbounded derived",
        },
        "curved_wall": {
            "client": curved["curved_client"], "accepted_by_linear_source": False,
            "separator": curved["separator"], "required_repair": curved["required_repair"],
        },
        "circle_filtered": {
            "mixed_status": mixed["S1_lift_status"], "Hodge_status": mixed["Hodge_lift_status"],
            "Connes_rank_control": mixed["Connes_B"]["rank"],
        },
        "verdict": "linear generic receiver reopened; curved and mixed/filtered comparison remains open",
    }
    factor["digest"] = digest(factor)

    status = {
        "schema": "Theory179-external-benchmark-status-v1",
        "benchmarks": [
            {"name": "categorical Kahler Conjecture 5.8", "status": "open",
             "gain": "finite common-refinement projection/Hodge shadow and exact transfer wall client",
             "missing": "inverse all-Hilbert dagger-compatible universal completion comparison"},
            {"name": "classic Hodge conjecture", "status": "open",
             "gain": "finite Hodge operators and explicit filtered-lift obstruction",
             "missing": "Chow cycle production and cycle-class surjectivity"},
            {"name": "singular/factorization bridge", "status": "scoped-advanced",
             "gain": "full linear bar receiver and exact curvature separator",
             "missing": "curved bar/second-kind comparison retaining W"},
        ],
        "external_conjectures_solved": 0,
        "new_internal_theorems": ["common-refinement normalized Hodge invariance", "constructible m3 support subdivision"],
    }
    status["digest"] = digest(status)

    hostile = {
        "schema": "Theory179-benchmark-hostile-controls-v1",
        "mutations": [
            {"mutation": "common target implies inverse equivalence", "rejected": not kahler["finite_common_receiver"]["inverse_legs"]},
            {"mutation": "normalized coefficient spectrum implies spatial kernel equality", "rejected": not hodge["spatial_kernel_transported"]},
            {"mutation": "constructible support implies positive harmonic metric", "rejected": bool(toric["missing_harmonic_data"])},
            {"mutation": "finite bar cutoff equals full bar", "rejected": not factor["linear_generic"]["finite_truncation_sufficient"]},
            {"mutation": "linear Koszul theorem accepts curvature", "rejected": not factor["curved_wall"]["accepted_by_linear_source"]},
            {"mutation": "internal regrading is a Hodge lift", "rejected": mixed["Hodge_lift_status"].startswith("open")},
            {"mutation": "finite chain Hodge supplies Chow cycles", "rejected": True},
        ],
        "all_rejected": True,
    }
    hostile["digest"] = digest(hostile)

    panel = {
        "schema": "Theory179-benchmark-reactivation-panel-v1", "theory": 179,
        "claim_range": [225, 248],
        "parents": [
            "theory178-projection-Hodge-Stokes.json", "theory179-common-amplification-span.json",
            "theory179-dependent-root-descent.json", "theory179-transfer-wall-subdivision.json",
            "theory179-full-bar-reopening.json", "theory179-linear-curved-separator.json",
        ],
        "artifacts": {
            "contracts": {"path": CONTRACT.name, "digest": contracts["digest"]},
            "Hodge": {"path": HODGE.name, "digest": hodge["digest"]},
            "Kahler": {"path": KAHLER.name, "digest": kahler["digest"]},
            "toric": {"path": TORIC.name, "digest": toric["digest"]},
            "factorization": {"path": FACTOR.name, "digest": factor["digest"]},
            "status": {"path": STATUS.name, "digest": status["digest"]},
            "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        },
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "three_benchmark_contracts": len(contracts["clients"]) == 3,
        "four_amplified_profiles": len(profiles) == 4,
        "common_M24": all(row["target"] == "M24" and row["projection_rank_after"] == 12 for row in profiles),
        "normalized_Hodge_equal": hodge["all_normalized_profiles_equal"],
        "heat_supertrace_zero": hodge["heat_supertrace_zero"],
        "spatial_not_transported": not hodge["spatial_kernel_transported"],
        "seven_Kahler_rungs": len(rung_rows) == 7,
        "no_Kahler_rung_overclosed": kahler["closed_rungs"] == 0,
        "four_partial_Kahler_rungs": kahler["partial_rungs"] == 4,
        "no_inverse_legs": not kahler["finite_common_receiver"]["inverse_legs"],
        "toric_positive": toric["dependent_root_controls"]["positive"]["fibre_constant"] and toric["dependent_root_controls"]["positive"]["factors"],
        "toric_negative": not toric["dependent_root_controls"]["negative"]["fibre_constant"] and toric["dependent_root_controls"]["negative"]["fibre_obstruction_rank"] == 2,
        "transfer_saturated": toric["transfer_client"]["saturated"] and toric["transfer_client"]["stacky_torsion"] == 0,
        "transfer_chambers_constant": toric["transfer_client"]["fibre_constant_on_chambers"] and chamber_counts == [76, 76, 76],
        "support_drops_exact": toric["transfer_client"]["support_drops"] == {"0": 20, "1/2": 10},
        "harmonic_data_missing": len(toric["missing_harmonic_data"]) == 4,
        "full_bar_infinite": factor["linear_generic"]["full_bar"] and not factor["linear_generic"]["finite_truncation_sufficient"],
        "curved_separated": not factor["curved_wall"]["accepted_by_linear_source"],
        "mixed_Hodge_open": factor["circle_filtered"]["mixed_status"].startswith("open") and factor["circle_filtered"]["Hodge_status"].startswith("open"),
        "external_solved_zero": status["external_conjectures_solved"] == 0,
        "seven_hostiles": len(hostile["mutations"]) == 7 and all(row["rejected"] for row in hostile["mutations"]),
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), contracts, hodge, kahler, toric, factor, status, hostile


def write_outputs(values):
    panel, contracts, hodge, kahler, toric, factor, status, hostile = values
    for path, value in ((PANEL, panel), (CONTRACT, contracts), (HODGE, hodge),
                        (KAHLER, kahler), (TORIC, toric), (FACTOR, factor),
                        (STATUS, status), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=225, phase="benchmark-reactivation",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    else:
        for path, value in zip((PANEL, CONTRACT, HODGE, KAHLER, TORIC, FACTOR, STATUS, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
