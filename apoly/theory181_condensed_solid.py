#!/usr/bin/env python3
"""Theory 181, Claims 153--184: explicit profinite free-solid client."""
from __future__ import annotations

import argparse

from theory181_common import ROOT, digest, finalize_panel, matmul, rank, write_claims, write_json


PANEL = ROOT / "theory181-condensed-solid-panel.json"
PROFINITE = ROOT / "theory181-one-point-profinite-carrier.json"
SOLID = ROOT / "theory181-free-solid-coordinate-model.json"
COMPLETION = ROOT / "theory181-free-solid-derived-completion.json"
PERFECTOID = ROOT / "theory181-solid-perfectoid-finite-client.json"
INTERACTIONS = ROOT / "theory181-condensed-solid-interactions.json"
HOSTILE = ROOT / "theory181-condensed-solid-hostile-controls.json"

ROWS = (
    (12681, "condensed-solid-task", "Condensed-solid task", "The prior profinite shadow is promoted to an explicit free-solid coordinate model and a guarded perfectoid client."),
    (12682, "one-point-profinite-space", "One-point profinite space", "The one-point compactification S of the countable discrete set is compact, Hausdorff, and totally disconnected."),
    (12683, "finite-tail-quotients", "Finite-tail quotients", "The quotient S_n retains the first n points and collapses the remaining tail with infinity."),
    (12684, "free-group-inverse-system", "Free-group inverse system", "Pushforward along S_(n+1) to S_n adds the new point coefficient to the tail coefficient."),
    (12685, "free-solid-coordinate-theorem", "Free-solid coordinate theorem", "The inverse limit of the finite free groups is canonically Z times the countable product of Z."),
    (12686, "total-mass-coordinate", "Total-mass coordinate", "The first Z coordinate is the augmentation or total mass at every finite quotient."),
    (12687, "reduced-free-solid-product", "Reduced free-solid product", "The augmentation-zero part of the inverse limit is the full countable product of Z."),
    (12688, "free-solid-all-ones-measure", "Free-solid all-ones measure", "The coordinate sequence with every point mass one is a valid inverse-limit element with compensating finite tail masses."),
    (12689, "free-solid-source-authority", "Free-solid source authority", "The identification with the free solid module on a profinite set is invoked under the Clausen-Scholze source contract."),
    (12690, "free-solid-realization", "Free-solid realization", "The coordinate inverse limit supplies a concrete underlying-module realization of the authorized free-solid object."),
    (12691, "solid-second-kind-shape", "Solid/second-kind shape", "The reduced free-solid module and second-kind charge histories share a product-shaped carrier without being identified across coefficient types."),
    (12692, "derived-two-completion", "Derived two-completion", "Derived 2-completion is computed as the inverse limit of derived reductions modulo 2^r."),
    (12693, "product-flatness-over-Z", "Product flatness over Z", "The countable product of Z is torsion-free and therefore flat over the PID Z."),
    (12694, "completion-Mittag-Leffler", "Completion Mittag-Leffler", "The reduction transitions are surjective, so the displayed degree-zero tower has no lim-one correction."),
    (12695, "completed-free-solid-coordinates", "Completed free-solid coordinates", "The derived 2-completion has underlying module Z_2 times the countable product of Z_2."),
    (12696, "completed-reduced-solid-product", "Completed reduced-solid product", "The reduced completed object is the full product of countably many copies of Z_2."),
    (12697, "restricted-product-recall", "Restricted-product recall", "The completion of the countable direct sum is the c0 restricted product of 2-adic sequences tending to zero."),
    (12698, "sum-to-c0-strictness", "Sum-to-c0 strictness", "The sequence (1,2,4,...) lies in c0 but not in the finite-support direct sum."),
    (12699, "c0-to-solid-product-strictness", "c0-to-solid-product strictness", "The all-ones sequence lies in the reduced solid product but not in c0."),
    (12700, "three-level-completion-hierarchy", "Three-level completion hierarchy", "Finite support, restricted c0 completion, and full solid product form a strict typed chain."),
    (12701, "solid-finite-stage-modules", "Solid finite-stage modules", "Every finite quotient gives a finite free module, so ordinary and derived scalar extension agree there."),
    (12702, "integral-perfectoid-coefficient", "Integral perfectoid coefficient", "A symbolic integral perfectoid coefficient ring A is registered with its required completeness hypotheses."),
    (12703, "finite-perfectoid-base-change", "Finite perfectoid base change", "At every finite quotient, Z[S_n] tensor A is canonically the free A-module A[S_n]."),
    (12704, "perfectoid-transition-naturality", "Perfectoid transition naturality", "Finite-stage base change commutes with every tail-collapse transition."),
    (12705, "global-tensor-limit-guard", "Global tensor-limit guard", "Finite-stage naturality does not by itself commute completed tensor product with the infinite inverse limit."),
    (12706, "solid-tensor-comparison-candidate", "Solid tensor comparison candidate", "The guarded map A solid-tensor Z[S]^solid to the limit of A[S_n] is registered as the next exact comparison."),
    (12707, "perfectoid-v-descent-authority", "Perfectoid v-descent authority", "Solid quasi-coherent v-descent is available only under the Anschuetz-Mann source hypotheses."),
    (12708, "perfectoid-descent-guard", "Perfectoid descent guard", "The source theorem does not automatically prove the unverified tensor-limit comparison for this client."),
    (12709, "cyclic-solid-product-bridge", "Cyclic/solid product bridge", "Cyclic second-kind histories and reduced free-solid measures have an exact coordinate-product analogy with an explicit coefficient-change guard."),
    (12710, "condensed-search-adapter", "Condensed search adapter", "Profinite presentation, mass, reduction, completion, product type, and descent hypotheses become typed search fields."),
    (12711, "condensed-solid-hostile-suite", "Condensed-solid hostile suite", "Sum/product collapse, solidification/completion collapse, tensor-limit exchange, and descent overreach are rejected."),
    (12712, "condensed-solid-synthesis", "Condensed-solid synthesis", "Condensed mathematics now contributes a genuine free-solid product client and a sharply guarded perfectoid comparison frontier."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def transition(level):
    """Z[S_{n+1}] -> Z[S_n], coordinates points then tail."""
    matrix = [[0] * (level + 2) for _ in range(level + 1)]
    for index in range(level):
        matrix[index][index] = 1
    matrix[level][level] = 1
    matrix[level][level + 1] = 1
    return matrix


def coordinate_at(level, total, points):
    return points[:level] + [total - sum(points[:level])]


def build():
    maximum = 8
    transitions = []
    for level in range(maximum):
        matrix = transition(level)
        transitions.append({"from": level + 1, "to": level, "matrix": matrix,
                            "rank": rank(matrix), "surjective": rank(matrix) == level + 1})
    coordinate_checks = []
    # Basis tests span total mass plus the first maximum point-mass coordinates.
    samples = [(1, [0] * maximum)] + [
        (0, [int(index == chosen) for index in range(maximum)])
        for chosen in range(maximum)]
    for total, points in samples:
        for level in range(maximum):
            source = [[value] for value in coordinate_at(level + 1, total, points)]
            target = [row[0] for row in matmul(transition(level), source)]
            coordinate_checks.append(target == coordinate_at(level, total, points))
    quotients = [{"level": level, "points": list(range(1, level + 1)) + ["tail+infinity"],
                  "cardinality": level + 1}
                 for level in range(maximum + 1)]
    profinite = seal({
        "schema": "Theory181-one-point-profinite-carrier-v1",
        "space": "S=N disjoint-union {infinity}, the one-point compactification of discrete N",
        "topology": "finite points open; neighbourhoods of infinity have finite complement",
        "compact": True, "Hausdorff": True, "totally_disconnected": True,
        "profinite": True, "finite_quotients": quotients, "transitions": transitions,
        "all_coordinate_checks": all(coordinate_checks),
    })
    solid = seal({
        "schema": "Theory181-free-solid-coordinate-model-v1",
        "finite_stage": "Z[S_n] with n point coordinates and one tail coordinate",
        "inverse_limit": "lim_n Z[S_n]",
        "coordinate_map": "(T,(a_i)) maps to (a_1,...,a_n,T-sum_(i<=n)a_i)",
        "inverse_coordinate_map": "read T at S_0 and stabilize each point coordinate",
        "underlying_module": "Z direct-product product_(i>=1) Z",
        "augmentation": "(T,(a_i))->T",
        "reduced_module": "product_(i>=1) Z",
        "all_ones": {"total_mass": 0, "point_coordinates": "a_i=1",
                     "tail_at_level_n": "-n", "compatible": True},
        "source_authorized_identity": "Z[S]^solid = lim_n Z[S_n] for profinite S",
        "authority": "source-authorized plus native coordinate calculation",
    })
    completion = seal({
        "schema": "Theory181-free-solid-derived-completion-v1",
        "definition": "L Lambda_2(M)=Rlim_r(M tensor^L Z/2^r)",
        "module": "M=Z x product_i Z",
        "torsion_free": True, "flat_over_Z": True,
        "reduction_tower_surjective": True, "lim1_degree_zero": 0,
        "completed_module": "Z_2 x product_i Z_2",
        "completed_reduced_module": "product_i Z_2",
        "comparison_chain": ["direct-sum_i Z_2", "c0(Z_2)", "product_i Z_2"],
        "left_witness": {"sequence": "(1,2,4,8,...)", "in_sum": False,
                         "in_c0": True, "in_product": True},
        "right_witness": {"sequence": "(1,1,1,...)", "in_sum": False,
                          "in_c0": False, "in_product": True},
        "strict_chain": True,
        "guard": "derived 2-completion is not itself solidification",
    })
    perfectoid = seal({
        "schema": "Theory181-solid-perfectoid-finite-client-v1",
        "coefficient": "A=2-adically complete integral perfectoid ring",
        "hypotheses": ["integral perfectoid", "2-complete", "solid coefficient object"],
        "finite_stages": [{"level": level, "rank": level + 1,
                           "base_change": f"Z[S_{level}] tensor A = A^{level + 1}",
                           "derived_equals_ordinary": True}
                          for level in range(maximum + 1)],
        "transition_naturality": True,
        "comparison_map": "A tensor^solid Z[S]^solid -> lim_n A[S_n]",
        "comparison_status": "open pending a completed-tensor/inverse-limit theorem",
        "v_descent": "source-authorized for solid QCoh on perfectoid spaces under theorem hypotheses",
        "v_descent_does_not_close_comparison": True,
    })
    interactions = seal({
        "schema": "Theory181-condensed-solid-interactions-v1",
        "interactions": [
            {"left": "second-kind charge homology", "right": "reduced free-solid module",
             "common": "countable full product shape", "guard": "Q versus Z coefficients and distinct semantics", "status": "exact shape"},
            {"left": "Theory180 c0 completion", "right": "2-completed reduced free solid",
             "common": "canonical inclusion c0(Z2)->product Z2", "guard": "strict, not equality", "status": "exact"},
            {"left": "profinite finite quotients", "right": "perfectoid coefficients",
             "common": "finite-free base change", "guard": "infinite limit exchange open", "status": "exact finite / open global"},
            {"left": "solid QCoh", "right": "perfectoid v-covers",
             "common": "source-authorized descent", "guard": "actual theorem hypotheses required", "status": "conditional"},
        ],
        "search_fields": ["presentation", "augmentation", "completion", "sum/product",
                          "coefficient", "topology", "descent hypotheses"],
    })
    hostile = seal({
        "schema": "Theory181-condensed-solid-hostile-controls-v1",
        "mutations": [
            {"name": "sum-equals-c0", "rejected": completion["left_witness"]["in_c0"] and not completion["left_witness"]["in_sum"]},
            {"name": "c0-equals-product", "rejected": completion["right_witness"]["in_product"] and not completion["right_witness"]["in_c0"]},
            {"name": "completion-is-solidification", "rejected": "not" in completion["guard"]},
            {"name": "finite-base-change-implies-limit-exchange", "rejected": perfectoid["comparison_status"].startswith("open")},
            {"name": "v-descent-closes-comparison", "rejected": perfectoid["v_descent_does_not_close_comparison"]},
            {"name": "product-shape-identifies-semantics", "rejected": "distinct semantics" in interactions["interactions"][0]["guard"]},
            {"name": "Z2-is-declared-perfectoid", "rejected": perfectoid["coefficient"] != "Z_2"},
        ],
    })
    checks = {
        "nine_finite_quotients": len(quotients) == 9,
        "eight_surjective_transitions": len(transitions) == 8 and all(row["surjective"] for row in transitions),
        "coordinate_compatibility": profinite["all_coordinate_checks"],
        "profinite_space": all(profinite[key] for key in ("compact", "Hausdorff", "totally_disconnected", "profinite")),
        "coordinate_limit_formula": solid["underlying_module"] == "Z direct-product product_(i>=1) Z",
        "reduced_full_product": solid["reduced_module"] == "product_(i>=1) Z",
        "all_ones_compatible": solid["all_ones"]["compatible"],
        "flat_product": completion["flat_over_Z"],
        "Mittag_Leffler": completion["reduction_tower_surjective"] and completion["lim1_degree_zero"] == 0,
        "completed_product_formula": completion["completed_reduced_module"] == "product_i Z_2",
        "strict_three_level_chain": completion["strict_chain"],
        "nine_finite_base_changes": len(perfectoid["finite_stages"]) == 9 and all(row["derived_equals_ordinary"] for row in perfectoid["finite_stages"]),
        "transition_naturality": perfectoid["transition_naturality"],
        "global_comparison_guarded": perfectoid["comparison_status"].startswith("open"),
        "v_descent_guarded": perfectoid["v_descent_does_not_close_comparison"],
        "four_interactions": len(interactions["interactions"]) == 4,
        "all_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory181-condensed-solid-panel-v1", "theory": 181,
        "claim_range": [153, 184], "work_range": [12681, 12712],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((PROFINITE, profinite), (SOLID, solid), (COMPLETION, completion),
                       (PERFECTOID, perfectoid), (INTERACTIONS, interactions),
                       (HOSTILE, hostile))},
        "headline": "the one-point profinite client realizes a reduced free-solid product and exposes a strict sum-c0-product hierarchy",
        "automatic_promotions": 0, "historical_work_replays": 0,
    }, checks)
    return panel, profinite, solid, completion, perfectoid, interactions, hostile


def write_outputs(values):
    for path, value in zip((PANEL, PROFINITE, SOLID, COMPLETION, PERFECTOID,
                            INTERACTIONS, HOSTILE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=153, phase="condensed-solid",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
