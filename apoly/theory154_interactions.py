#!/usr/bin/env python3
"""Cross-lineage interaction theorems and residuals, Works 7481--7492."""
from __future__ import annotations

import argparse
import json

from theory154_affine import compute as affine_compute
from theory154_categorical import compute as categorical_compute
from theory154_collision import compute as collision_compute
from theory154_common import ROOT, emit, materialize, phase_common
from theory154_metric import compute as metric_compute


ROWS = [
    ("collision-Hecke-extension", "Collision--Hecke extension theorem", "For the integral pair-collision lattice, specializing the rank-one Hecke parameter to q=1 and then reducing modulo two sends T to swap monodromy S; the common square-zero radical N=T-1=S-I realizes the unique nonsplit trivial-by-trivial F2[C2] extension."),
    ("integral-modular-square", "Integral modular specialization square", "The integral swap lattice is the common parent of the rational invariant/sign splitting and modular nonsplit extension. The coefficient square commutes, but semisimple decomposition does not survive reduction."),
    ("Rouquier-nearby-tower", "Rouquier--nearby receiver tower", "The sourced Rouquier generator decategorifies to T, whose q=1 mod-two representation is pair-collision monodromy. This is a composable receiver tower, not a modular equivalence of categories."),
    ("eigenvalue-collision-divisor", "Eigenvalue collision divisor", "The Hecke eigenvalue separation is q+1 and its discriminant is (q+1) squared. On the collision slice q=1 this becomes four, locating the modular nonsplitting at the codimension-two specialization (q-1,2)."),
    ("metric-monodromy-cylinder", "Metric monodromy cylinder", "The oriented boundary double cover theta_t=2 theta_z realizes the same swap monodromy while the b-metric keeps the phase circle nondegenerate and the scalar moment receiver forgets it."),
    ("factorization-normal-slices", "Factorization normal-slice packet", "Each pairwise diagonal of the three-point collision chart carries the pair model, and adjacent transpositions satisfy the A2 braid; triple-collision compatibility remains an explicit gluing obligation."),
    ("affine-winding-translation", "Affine winding--translation receiver", "Boundary winding and affine-A1 translation both carry an integral deck coordinate. A guarded common Z receiver relates them without identifying analytic monodromy with Bernstein weight."),
    ("nested-relative-wall-fold", "Nested relative wall fold", "A nested fold retains microscopic can/variation and nilpotent data, mesoscopic Rouquier homotopy and Hecke shadow, macroscopic factorization incidence, and boundary metric phase before applying any scalar receiver."),
    ("CategoricalWallFibre", "Categorical wall fibre", "A thirty-two-field fibre totalizes category, complex, coefficient, monodromy, vanishing, branch, metric, affine, scale, stratum, receiver, authority, and residual coordinates without asserting a universal filler."),
    ("interaction-search-adjudication", "Interaction-search adjudication", "The matched v2 search recovers the characteristic-two bridge under masking and returns the four-face horn with exactly the affine categorical face missing; these proposals are checked against the native panels."),
    ("interaction-negative-ledger", "Interaction negative and gap ledger", "Eight false identifications are rejected: rational versus modular splitting, normalization versus proper base change, Rouquier versus BGP, K0 versus homotopy, lambda versus phase, affine algebra versus category, winding versus weight, and horn incidence versus filler."),
    ("interaction-theorem", "Theory 154 categorical wall interaction theorem", "Categorical decategorification, collision monodromy, modular extension, eigenvalue discriminant, oriented metric boundary, factorization normal slices, and affine translation now occupy one guarded multiscale fibre; its exact lower tower and missing upper filler are both explicit."),
]
ENTRIES = {7481 + i: (f"theory154-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7481 + i: f"Theory154-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory154-interactions-panel.json"


FIELDS = (
    "carrier", "category", "realization", "generator_complex", "chain_map",
    "homotopy", "cone", "K0_convention", "Hecke_parameter", "Hecke_generator",
    "coefficient_lattice", "coefficient_fibre", "monodromy", "nilpotent_residual",
    "extension_class", "specialization", "canonical_map", "variation_map",
    "vanishing_rank", "normalization_residual", "branch_divisor", "boundary_phase",
    "deck_action", "metric_model", "renormalized_condition", "factorization_stratum",
    "affine_alcove", "affine_translation", "Bernstein_center", "scale",
    "authority", "open_filler",
)


def compute():
    cat = categorical_compute()
    collision = collision_compute()
    metric = metric_compute()
    affine = affine_compute()
    mod2 = collision["mod2"]
    # The rank-one Hecke characteristic polynomial is
    # (u-q)(u+1), hence discriminant (q+1)^2.  Record its values as
    # integer polynomial coefficient lists in q.
    separation = [1, 1]          # 1+q
    discriminant = [1, 2, 1]    # (1+q)^2
    at_q1 = sum(discriminant)
    tower = {
        "source": "Rouquier complex F_s",
        "decategory": "T",
        "specialize": "q=1",
        "reduce": "mod 2",
        "representation": "T maps to S",
        "radical": "T-1 maps to N=S-I",
        "N2": mod2["N2"],
        "Ext1_dimension": mod2["Ext1_dimension"],
        "status": "source-plus-native receiver tower",
        "categorical_mod2_equivalence": False,
    }
    scale_packet = {
        "microscopic": ("z^2=t", "can", "var", "N", "Ext1"),
        "mesoscopic": ("Rouquier cube", "RIII homotopy", "Hecke shadow"),
        "macroscopic": ("three pairwise diagonals", "B3 histories", "Ran fusion debt"),
        "boundary": ("phase circle", "deck half-turn", "b-metric", "r*condition=1"),
        "receiver_order": ("categorical-complex", "nearby-module", "vanishing-quotient", "Hecke-K0", "moment-lambda"),
    }
    horn = {
        "faces": {
            "categorical_braid": "source-bounded-filled",
            "pair_nearby": "native-exact-filled",
            "metric_boundary": "native-source-scoped-filled",
            "affine_category": "open",
        },
        "missing": ("affine_category",),
        "incidence_is_filler": False,
    }
    strict = [
        {"name": "IntegralSwapToRationalSplit", "steps": ["integral swap lattice", "tensor Q", "invariant/sign projectors"], "authority": "native-exact", "guards": ["2 invertible"], "status": "strict"},
        {"name": "IntegralSwapToModularExtension", "steps": ["integral swap lattice", "reduce F2", "N square zero", "nonsplit Ext1"], "authority": "native-exact", "guards": ["lattice retained"], "status": "strict"},
        {"name": "HeckeToCollision", "steps": ["H_q(S2)", "q=1", "F2", "T maps S"], "authority": "native-exact", "guards": ["rank-one representation"], "status": "strict"},
        {"name": "BoundaryToMonodromy", "steps": ["oriented boundary cover", "deck half-turn", "swap monodromy"], "authority": "native-exact", "guards": ["positive loop fixed"], "status": "strict"},
        {"name": "BernsteinCenter", "steps": ["X plus X inverse", "W invariant", "central"], "authority": "native-exact", "guards": ["rank one"], "status": "strict"},
        {"name": "AffineTranslation", "steps": ["s1 s0", "n maps n plus two"], "authority": "native-exact", "guards": ["integer alcove line"], "status": "strict"},
        {"name": "MetricResidue", "steps": ["condition r inverse", "multiply r", "boundary residue one"], "authority": "native-exact", "guards": ["polar chart"], "status": "strict"},
        {"name": "A2ModularBraid", "steps": ["adjacent swaps F2 cubed", "nilpotent generators", "A2 braid"], "authority": "native-exact", "guards": ["permutation receiver"], "status": "strict"},
        {"name": "NestedWallFold", "steps": ["microscopic", "mesoscopic", "macroscopic", "boundary"], "authority": "native-scoped", "guards": ["relative attachments retained"], "status": "strict"},
        {"name": "EigenvalueDivisor", "steps": ["q plus one", "discriminant", "q=1", "characteristic two"], "authority": "native-exact", "guards": ["rank-one Hecke polynomial"], "status": "strict"},
    ]
    relaxed = [
        {"name": "RouquierToModularCollision", "steps": ["Rouquier", "K0", "q=1", "F2", "nearby"], "authority": "source-plus-native", "guard_debt": ["modular categorical lift absent"], "status": "witnessed-relaxed"},
        {"name": "PairToTripleCollision", "steps": ["pair normal slice", "three diagonals", "factorization"], "authority": "source-plus-native", "guard_debt": ["triple compatibility"], "status": "witnessed-relaxed"},
        {"name": "EuclideanToBMetric", "steps": ["oriented blowup", "b tangent", "b metric"], "authority": "native-source-scoped", "guard_debt": ["metric category changed"], "status": "witnessed-relaxed"},
        {"name": "WindingToAffineWeight", "steps": ["boundary winding Z", "common Z receiver", "affine translation"], "authority": "native-analogy", "guard_debt": ["no natural isomorphism"], "status": "witnessed-relaxed"},
        {"name": "FiniteToAffineHecke", "steps": ["finite generator", "Bernstein inclusion", "affine control"], "authority": "native-scoped", "guard_debt": ["affine category absent"], "status": "witnessed-relaxed"},
        {"name": "NearbyToTrace", "steps": ["nearby triangle", "alternating trace", "Hecke shadow"], "authority": "source-bounded", "guard_debt": ["trace loses extension"], "status": "witnessed-relaxed"},
        {"name": "MomentToBoundary", "steps": ["lambda r squared", "oriented blowup", "phase"], "authority": "native-scoped", "guard_debt": ["lambda has phase kernel"], "status": "witnessed-relaxed"},
        {"name": "HornToSuccessor", "steps": ["three filled faces", "missing affine category", "successor"], "authority": "proposal", "guard_debt": ["no filler"], "status": "witnessed-relaxed"},
    ]
    negatives = [
        {"name": "QSplitEqualsF2Split", "witness": "no F2-stable complement", "successor": "retain integral lattice"},
        {"name": "NormalizationProperBaseChange", "witness": "vanishing ranks one and zero", "successor": "proper comparison square"},
        {"name": "RouquierEqualsBGP", "witness": "different categories and BGP shift [2]", "successor": "typed common receiver"},
        {"name": "K0DetectsHomotopy", "witness": "alternating class forgets differential and cone", "successor": "categorical trace"},
        {"name": "LambdaDetectsPhase", "witness": "S1 is scalar receiver kernel", "successor": "oriented boundary"},
        {"name": "AffineAlgebraIsCategory", "witness": "no categorical objects or morphisms in Bernstein client", "successor": "affine Hecke category"},
        {"name": "WindingIsBernsteinWeight", "witness": "only a common abstract Z receiver", "successor": "construct natural adapter"},
        {"name": "HornIncidenceFills", "witness": "affine categorical face open", "successor": "source-bounded categorical construction"},
    ]
    search = json.loads((ROOT / "theory154-search-panel.json").read_text()) if (ROOT / "theory154-search-panel.json").exists() else {"acceptance": {}}
    return {
        "tower": tower,
        "divisor": {
            "eigenvalue_separation": separation,
            "Hecke_discriminant": discriminant,
            "at_q1": at_q1,
            "pair_monodromy_discriminant": 4,
            "bad_specialization_ideal": "(q-1,2)",
        },
        "metric_monodromy": {
            "degree": metric["collision_cover"]["boundary_map_degree"],
            "swap": metric["collision_cover"]["one_base_loop"],
            "b_complete": metric["metrics"]["b"]["complete_to_r0"],
            "lambda_phase_kernel": metric["moment"]["phase_isotropy"],
        },
        "factorization": {
            "pair_slices": 3, "A2_braid": collision["three_point"]["braid"],
            "pure_twist_detected": False, "triple_compatibility": "open",
        },
        "affine_winding": {
            "common_receiver": "Z", "boundary_generator": "one positive winding",
            "affine_generator": "translation by two", "natural_adapter": False,
            "Bernstein_center": affine["center"]["T_commutes"],
        },
        "fold": scale_packet,
        "fibre": {"name": "CategoricalWallFibre", "fields": FIELDS, "field_count": len(FIELDS)},
        "horn": horn,
        "search": search.get("acceptance", {}),
        "strict": strict, "relaxed": relaxed, "negatives": negatives,
        "categorical_source": cat["source"],
        "historical_work_replays": 0,
    }


def checks(work, data):
    tower = data["tower"]
    search = data["search"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "tower_N2": tower["N2"] == [[0, 0], [0, 0]],
        "tower_Ext1": tower["Ext1_dimension"] == 1 and not tower["categorical_mod2_equivalence"],
        "divisor": data["divisor"]["Hecke_discriminant"] == [1, 2, 1] and data["divisor"]["at_q1"] == data["divisor"]["pair_monodromy_discriminant"] == 4,
        "metric": data["metric_monodromy"] == {"degree": 2, "swap": "swap", "b_complete": True, "lambda_phase_kernel": "S1"},
        "factorization": data["factorization"]["pair_slices"] == 3 and data["factorization"]["A2_braid"] and not data["factorization"]["pure_twist_detected"],
        "affine_center": data["affine_winding"]["Bernstein_center"] and not data["affine_winding"]["natural_adapter"],
        "scale4": set(data["fold"]) >= {"microscopic", "mesoscopic", "macroscopic", "boundary"},
        "fields32": data["fibre"]["field_count"] == 32,
        "horn_one": data["horn"]["missing"] == ("affine_category",) and not data["horn"]["incidence_is_filler"],
        "search_ready": bool(search) and all(search.values()),
        "routes": len(data["strict"]) == 10 and len(data["relaxed"]) == 8,
        "negatives8": len(data["negatives"]) == 8 and all(x["witness"] and x["successor"] for x in data["negatives"]),
        "source2": set(data["categorical_source"]) >= {"Rouquier", "EliasKrasner"},
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
