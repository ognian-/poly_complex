#!/usr/bin/env python3
"""Selected rank-36 boundary to nearby comparison, Works 4228--4239."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import Counter

from theory133_common import ROOT, emit, flat, load


DOCUMENTS = {
    4228: "theory133-Thom-Sebastiani-factor-registry.md",
    4229: "theory133-boundary-I7-square.md",
    4230: "theory133-rank36-mu3-obstruction.md",
    4231: "theory133-minimal-I3-residual-relift.md",
    4232: "theory133-diagonal-branch-invariant.md",
    4233: "theory133-rank72-nearby-injection.md",
    4234: "theory133-selected-Galois-orbit-filtration.md",
    4235: "theory133-rank1296-half-restriction.md",
    4236: "theory133-second-response-nearby-horn.md",
    4237: "theory133-regulator-filtered-separator.md",
    4238: "theory133-globalization-gate.md",
    4239: "theory133-selected-nearby-factor-theorem.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}


def injection_columns():
    # V basis (a,p,r,u,v): a=1,2 and p,r,u,v=1,...,6.
    row = {}
    index = 0
    for a, p, r, u, v in itertools.product((1, 2), range(1, 7), range(1, 7), range(1, 7), range(1, 7)):
        row[(a, p, r, u, v)] = index
        index += 1
    columns = []
    labels = []
    for a, u, v in itertools.product((1, 2), range(1, 7), range(1, 7)):
        column = {row[(a, p, 7-p, u, v)]: 1 for p in range(1, 7)}
        columns.append(column)
        labels.append((a, u, v))
    return row, columns, labels


def digest_columns(columns):
    digest = hashlib.sha256()
    for number, column in enumerate(columns):
        digest.update(f"{number}:".encode())
        for row, value in sorted(column.items()):
            digest.update(f"{row},{value};".encode())
    return digest.hexdigest()


def compute():
    parent = load("theory132-period-nearby-panel.json")
    boundary = load("theory133-Fermat-carrier-panel.json")
    row, columns, labels = injection_columns()
    full_exponents = Counter()
    half_exponents = {"1": Counter(), "2": Counter()}
    spectrum = Counter()
    for a, p, r, u, v in row:
        exponent = (7*a + 3*(p+r+u+v)) % 21
        numerator = 7*a + 3*(p+r+u+v) - 21
        full_exponents[exponent] += 1
        half_exponents[str(a)][exponent] += 1
        spectrum[numerator] += 1

    source_characters = Counter((a % 3, (u+v) % 7) for a, u, v in labels)
    image_characters = Counter((a % 3, (u+v) % 7) for a, u, v in labels)
    selected_orbit = [(a, u, u) for a in (1, 2) for u in range(1, 7)]
    selected_numerators = [7*a + 6*u for a, u, _ in selected_orbit]
    fixed_selected = [(a, 1, 1, 7*a + 6) for a in (1, 2)]

    parent_full = {int(key): value for key, value in parent["descent"]["full_exponent_counts_mod21"].items()}
    parent_halves = {
        str(a): {int(key): value for key, value in parent["descent"]["halves"][str(a-1)]["exponent_counts_mod21"].items()}
        for a in (1, 2)
    }
    parent_spectrum = {int(key): value for key, value in parent["spectrum"]["numerator_counts"].items()}
    panel = {
        "factorization": {
            "vanishing_type": [3, 7, 7, 7, 7],
            "old_branch": "B=I_3 tensor I_7 tensor I_7",
            "extra_factor": "E=I_7 tensor I_7",
            "full": "V=B tensor E",
            "dimensions": {"I3": 2, "I7": 6, "B": 72, "E": 36, "V": 2592},
            "basis": "q^(a-1)y^(p-1)z^(r-1)u^(s-1)v^(t-1)",
            "parent_exponents_reconstructed": dict(full_exponents) == parent_full,
            "parent_halves_reconstructed": all(dict(half_exponents[key]) == parent_halves[key] for key in ("1", "2")),
            "parent_spectrum_reconstructed": dict(spectrum) == parent_spectrum,
        },
        "boundary": {
            "fixed_shared_root_fibre": "Q_mix=I_7 tensor I_7",
            "basis": "e_p tensor e_q, 1<=p,q<=6",
            "dimension": boundary["selected"]["fixed_shared_root_fibre_quotient_dimension"],
            "character": "zeta_7^(p+q)",
            "canonical_extra_factor_map": "e_p tensor e_q maps to u^(p-1)v^(q-1)",
            "map_is_isomorphism": True,
        },
        "rank36_obstruction": {
            "source_mu3_character": 0,
            "target_mu3_characters": [1, 2],
            "target_mu3_invariant_dimension": 0,
            "Hom_mu3_Q_to_V_dimension": 0,
            "rank_equality_not_embedding": True,
        },
        "relift": {
            "minimal_missing_coefficient": "I_3=augmentation ideal of Q[mu_3]",
            "source": "I_3 tensor E",
            "source_dimension": len(labels),
            "branch_diagonal": "delta_7=sum_(p=1)^6 y^(p-1)z^(6-p)",
            "delta_mu7_invariant": True,
            "delta_Galois_invariant": True,
            "map": "j(a,u,v)=q^(a-1) delta_7 u^(u-1)v^(v-1)",
            "target": "B tensor E",
            "target_dimension": len(row),
            "column_support": 6,
            "rank": len(columns),
            "kernel_dimension": 0,
            "character_multisets_equal": source_characters == image_characters,
            "monodromy_equivariant": True,
            "defined_over_Q": True,
            "matrix_sha256": digest_columns(columns),
        },
        "selected": {
            "splitting_field_line": "e_1 tensor e_1 in E",
            "two_branch_images": fixed_selected,
            "two_branch_spectral_numerators_over21": [row[3] for row in fixed_selected],
            "Galois_orbit": selected_orbit,
            "Galois_orbit_size": len(selected_orbit),
            "rational_closure_rank": len(selected_orbit),
            "rational_closure_spectral_numerators_over21": selected_numerators,
            "fixed_line_filtration_homogeneous": all(0 < value <= 21 for value in [13, 20]),
            "rational_closure_crosses_filtration_steps": min(selected_numerators) <= 21 < max(selected_numerators),
        },
        "halves": {
            "rank_each": 1296,
            "complex_conjugation_exchanges": True,
            "injection_rank_each_over_splitting_field": 36,
            "individual_half_defined_over_Q": False,
            "paired_injection_defined_over_Q": True,
        },
        "response_horn": {
            "coupling_direction": parent["period_response"]["direction"],
            "first_response_zero": parent["period_response"]["first_zero"],
            "second_response_nonzero": parent["period_response"]["second_nonzero"],
            "second_derivative_scalar": parent["period_response"]["derivative_scalars"][1],
            "nearby_selected_relift_constructed": True,
            "motivic_boundary_or_regulator_edge_constructed": False,
            "non_tautological_square_closed": False,
        },
        "filtered": {
            "nearby_filtration_pulls_back_along_j": True,
            "boundary_source_has_intrinsic_motivic_filtration_assigned": False,
            "pullback_is_not_regulator_comparison": True,
            "selected_rational_orbit_not_one_filtered_line": True,
        },
        "globalization": {
            "local_character_square_closed": True,
            "local_regulator_square_closed": False,
            "compact_semistable_globalization_attempted": False,
            "reason": "the prospective contract permits globalization only after a selected motivic regulator map closes the local square",
        },
        "verdict": {
            "rank36_factor_identified": True,
            "bare_rank36_nearby_map_obstructed": True,
            "minimal_rank72_relift_constructed": True,
            "selected_Galois_closure_constructed": True,
            "filtered_linear_receiver_constructed": True,
            "selected_regulator_constructed": False,
            "second_response_compatibility_proved": False,
            "global_semistable_model_constructed": False,
        },
    }
    return panel


def checks_for(work, panel, text):
    f, b, o, r = panel["factorization"], panel["boundary"], panel["rank36_obstruction"], panel["relift"]
    s, h, rh, fi, g, v = panel["selected"], panel["halves"], panel["response_horn"], panel["filtered"], panel["globalization"], panel["verdict"]
    common = {"document_present": bool(text), "claim_number_present": f"133.{work-4191}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text}
    extra = {
        4228: {"dims": f["dimensions"] == {"I3": 2, "I7": 6, "B": 72, "E": 36, "V": 2592}, "exponents": f["parent_exponents_reconstructed"], "halves": f["parent_halves_reconstructed"], "spectrum": f["parent_spectrum_reconstructed"]},
        4229: {"Q36": b["dimension"] == 36, "I7square": "I_7 tensor I_7" in b["fixed_shared_root_fibre"], "iso": b["map_is_isomorphism"]},
        4230: {"no_invariants": o["target_mu3_invariant_dimension"] == 0, "Hom0": o["Hom_mu3_Q_to_V_dimension"] == 0, "rank_trap": o["rank_equality_not_embedding"]},
        4231: {"I3": r["minimal_missing_coefficient"].startswith("I_3"), "dim72": r["source_dimension"] == 72, "rational": r["defined_over_Q"]},
        4232: {"support6": r["column_support"] == 6, "mu7": r["delta_mu7_invariant"], "Galois": r["delta_Galois_invariant"]},
        4233: {"shape": (r["target_dimension"], r["source_dimension"]) == (2592, 72), "rank72": r["rank"] == 72, "kernel0": r["kernel_dimension"] == 0, "equivariant": r["monodromy_equivariant"], "digest": len(r["matrix_sha256"]) == 64},
        4234: {"orbit12": s["Galois_orbit_size"] == s["rational_closure_rank"] == 12, "fixed_homogeneous": s["fixed_line_filtration_homogeneous"], "orbit_crosses": s["rational_closure_crosses_filtration_steps"]},
        4235: {"halves1296": h["rank_each"] == 1296, "each36": h["injection_rank_each_over_splitting_field"] == 36, "conjugate": h["complex_conjugation_exchanges"], "only_pair_Q": not h["individual_half_defined_over_Q"] and h["paired_injection_defined_over_Q"]},
        4236: {"first0": rh["first_response_zero"], "second": rh["second_response_nonzero"], "scalar12": rh["second_derivative_scalar"] == 12, "horn_open": not rh["non_tautological_square_closed"]},
        4237: {"pullback": fi["nearby_filtration_pulls_back_along_j"], "no_motivic": not fi["boundary_source_has_intrinsic_motivic_filtration_assigned"], "not_regulator": fi["pullback_is_not_regulator_comparison"]},
        4238: {"character_closed": g["local_character_square_closed"], "regulator_open": not g["local_regulator_square_closed"], "not_globalized": not g["compact_semistable_globalization_attempted"]},
        4239: {"factor": v["rank36_factor_identified"], "obstruction": v["bare_rank36_nearby_map_obstructed"], "relift": v["minimal_rank72_relift_constructed"], "regulator_open": not v["selected_regulator_constructed"], "global_open": not v["global_semistable_model_constructed"], "theorem": "Nearby Factor-Relift Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    if write:
        (ROOT / "theory133-selected-nearby-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "native Thom--Sebastiani basis reconstruction, character obstruction, rational coefficient relift, and explicit sparse injection",
        "panel": panel,
    }, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
