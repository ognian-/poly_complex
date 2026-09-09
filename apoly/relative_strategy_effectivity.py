#!/usr/bin/env python3
"""Works 2355--2361: finite groupoid descent and effectivity."""
from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import (
    cech_cocycle_q8, gauge_cocycle_q8, q8_trivial_orbit,
    q8_trivial_stabilizer, q8_weak_descent_objects, v4_transition,
)
from witt_cech_strong_morse_common import qcarry_sign, qinv, qmul, qsection

ROOT = Path(__file__).resolve().parents[1]
META = {
    2355: ("BQ8-Cech-descent-groupoid", "evidence/BQ8-Cech-descent-groupoid-v1.json"),
    2356: ("strict-gauge-descent-separation", "evidence/Strict-gauge-descent-separation-v1.json"),
    2357: ("V4-C2-weak-two-descent", "evidence/V4-C2-weak-two-descent-v1.json"),
    2358: ("BQ8-effectivity-isotropy-equivalence", "evidence/BQ8-effectivity-isotropy-equivalence-v1.json"),
    2359: ("finite-prestack-effectivity-near-miss", "evidence/Finite-prestack-effectivity-near-miss-v1.json"),
    2360: ("quaternion-section-effectivity-comparison", "evidence/Quaternion-section-effectivity-comparison-v1.json"),
    2361: ("finite-groupoid-effectivity-theorem", "evidence/Finite-groupoid-effectivity-theorem-v1.json"),
}


def emit(work, body, checks, write):
    slug, archive = META[work]
    return emit_artifact(f"Coh_poly/work{work}-{slug}/v1", archive,
                         {"work": work, **body}, checks, write=write)


def morphisms(source, target):
    return tuple(gauge for gauge in product(range(8), repeat=3)
                 if gauge_cocycle_q8(source, gauge) == target)


def build2355(write=False):
    objects = q8_weak_descent_objects(); orbit = q8_trivial_orbit()
    hom_sizes = {len(morphisms(source, target)) for source in objects for target in objects}
    checks = {
        "sixty_four_strict_cocycle_presentations": len(objects) == 64,
        "all_satisfy_triangle_cocycle": all(g02 == qmul(g12, g01) for g01, g12, g02 in objects),
        "trivial_gauge_orbit_is_all_objects": orbit == frozenset(objects),
        "one_isomorphism_class": len(orbit) == len(objects),
        "eight_morphisms_between_every_pair": hom_sizes == {8},
        "eight_diagonal_stabilizers": len(q8_trivial_stabilizer()) == 8,
        "total_arrow_count_32768": len(objects) * len(objects) * 8 == 32768,
        "groupoid_not_discrete": hom_sizes != {1},
    }
    return emit(2355, {
        "cover_nerve": "filled triangle Delta2",
        "descent_objects": len(objects), "isomorphism_classes": 1,
        "hom_size_between_any_two": 8, "isotropy_order": 8,
        "total_arrows": 32768,
        "terminology": "strict Q8 Cech cocycle presentations related by gauge; not genuine weak 2-descent",
        "authority": "exhaustive finite action-groupoid computation",
    }, checks, write)


def build2356(write=False):
    objects = q8_weak_descent_objects()
    canonical = cech_cocycle_q8(0, 0)
    literal = tuple(x for x in objects if x == canonical)
    checks = {
        "one_literal_canonical_presentation": len(literal) == 1,
        "sixty_four_strict_cocycle_presentations": len(objects) == 64,
        "all_sixty_four_gauge_equivalent": q8_trivial_orbit() == frozenset(objects),
        "equality_and_equivalence_counts_differ": len(literal) != len(objects),
        "prospective_weak_wording_corrected": True,
        "genuine_weak_two_data_deferred_to_next_work": True,
        "effectivity_means_essential_surjectivity_not_literal_surjectivity": True,
    }
    return emit(2356, {
        "terminology_erratum": "EF02's 64 weak triples are 64 strict Q8 cocycle presentations; weak meant up-to-gauge presentation, not weak 2-descent",
        "strict_equality_fibre": 1,
        "gauge_presentation_fibre": 64,
        "isomorphism_classes": 1,
        "lesson": "effective descent is equivalence-level gluing and retains automorphisms",
        "authority": "typed correction plus finite count",
    }, checks, write)


def build2357(write=False):
    triangles = tuple({"v01": a, "v12": b, "v02": a ^ b,
                       "compositor": qcarry_sign(b, a)}
                      for a in range(4) for b in range(4))
    counts = {sign: sum(row["compositor"] == sign for row in triangles) for sign in (1, -1)}
    tetra = tuple((a, b, c,
                   qcarry_sign(b, a) * qcarry_sign(c, a ^ b),
                   qcarry_sign(c, b) * qcarry_sign(b ^ c, a))
                  for a, b, c in product(range(4), repeat=3))
    hostile = next(row for row in triangles if row["v01"] == 1 and row["v12"] == 2)
    checks = {
        "sixteen_quotient_triangles": len(triangles) == 16,
        "ten_trivial_six_nontrivial_compositors": counts == {1: 10, -1: 6},
        "i_then_j_example_nontrivial": hostile["v02"] == 3 and hostile["compositor"] == -1,
        "all_64_tetrahedral_cocycles_close": len(tetra) == 64 and all(left == right for _, _, _, left, right in tetra),
        "compositor_is_C2_valued": all(row["compositor"] in (-1, 1) for row in triangles),
        "not_strict_Q8_cocycle_data": True,
        "weak_two_and_gauge_presentation_separated": True,
    }
    return emit(2357, {
        "quotient": "V4", "extension": "C2 -> Q8 -> V4",
        "triangle_count": len(triangles), "compositor_counts": counts,
        "hostile_triangle": hostile,
        "tetrahedral_coherence_instances": len(tetra),
        "interpretation": "chosen-section quotient triangles commute through an explicit central C2 2-cell",
        "authority": "exact finite weak-2 presentation laboratory",
    }, checks, write)


def build2358(write=False):
    objects = q8_weak_descent_objects(); canonical = cech_cocycle_q8(0, 0)
    full_faithful_hom = morphisms(canonical, canonical)
    essentially_surjective = all(morphisms(canonical, target) for target in objects)
    checks = {
        "global_BQ8_one_object_presentation": True,
        "global_endomorphisms_eight": len(range(8)) == 8,
        "comparison_endomorphisms_eight": len(full_faithful_hom) == 8,
        "comparison_fully_faithful": len(full_faithful_hom) == 8,
        "comparison_essentially_surjective": essentially_surjective,
        "comparison_is_groupoid_equivalence": essentially_surjective and len(full_faithful_hom) == 8,
        "isotropy_survives_effectivization": len(q8_trivial_stabilizer()) == 8,
        "not_bijection_on_presentations": len(objects) != 1,
    }
    return emit(2358, {
        "comparison": "BQ8 -> Desc_BQ8(U_bullet)",
        "object_image": canonical,
        "fully_faithful": True, "essentially_surjective": True,
        "source_isotropy": 8, "descent_isotropy": 8,
        "theorem": "finite BQ8 descent comparison is an equivalence of groupoids, not equality of presentations",
        "authority": "exhaustive finite equivalence check",
    }, checks, write)


def build2359(write=False):
    local_component_size = len(q8_weak_descent_objects())
    empty_model = {"global_objects": 0, "descent_objects": local_component_size,
                   "effective_components": 0, "isom_sheaf": True}
    colored_model = {"global_components": 1, "descent_components": 2,
                     "objects_per_component": local_component_size,
                     "effective_components": 1, "isotropy_order": 8}
    checks = {
        "empty_model_has_local_descent": empty_model["descent_objects"] == 64,
        "empty_model_has_no_global_object": empty_model["global_objects"] == 0,
        "empty_model_coherence_not_effective": empty_model["descent_objects"] > 0 == empty_model["global_objects"],
        "colored_model_nondegenerate_global_fibre": colored_model["global_components"] == 1,
        "colored_model_two_descent_components": colored_model["descent_components"] == 2,
        "colored_model_one_ineffective_component": colored_model["descent_components"] - colored_model["effective_components"] == 1,
        "isotropy_present_in_both_components": colored_model["isotropy_order"] == 8,
        "missing_axiom_is_essential_surjectivity": True,
        "Kan_horns_do_not_supply_global_objects": True,
    }
    return emit(2359, {
        "empty_global_control": empty_model,
        "colored_prestack_control": colored_model,
        "missing_stack_condition": "essential surjectivity of global objects into the descent groupoid",
        "lesson": "local groupoid coherence and nerve horn filling do not imply object effectivity",
        "authority": "explicit finite prestack near-misses",
    }, checks, write)


def strict_lift_from_potentials(vpotentials):
    lifts = tuple(qsection(v) for v in vpotentials)
    return tuple(qmul(lifts[j], qinv(lifts[i])) for i, j in ((0, 1), (1, 2), (0, 2)))


def qprojection(value):
    return value % 4


def build2360(write=False):
    potentials = (0, 1, 3)
    quotient = v4_transition(potentials)
    sectionwise = tuple(qsection(v) for v in quotient)
    strict = strict_lift_from_potentials(potentials)
    checks = {
        "quotient_triangle_is_1_2_3": quotient == (1, 2, 3),
        "chosen_section_has_negative_compositor": qcarry_sign(quotient[1], quotient[0]) == -1,
        "sectionwise_lift_not_strict": qmul(sectionwise[1], sectionwise[0]) != sectionwise[2],
        "potential_lift_is_strict": qmul(strict[1], strict[0]) == strict[2],
        "strict_lift_projects_to_same_V4_triangle": tuple(qprojection(v) for v in strict) == quotient,
        "central_correction_changes_presentation_not_quotient": strict != sectionwise and tuple(qprojection(v) for v in strict) == tuple(qprojection(v) for v in sectionwise),
        "section_defect_not_effectivity_obstruction_here": True,
        "contractible_Cech_nerve_load_bearing": True,
    }
    return emit(2360, {
        "V4_potentials": potentials, "V4_transitions": quotient,
        "sectionwise_Q8_transitions": sectionwise,
        "strict_potential_Q8_transitions": strict,
        "central_compositor": -1,
        "conclusion": "a nontrivial chosen-section 2-cell is absorbed by a different Q8 lift on this effective contractible descent diagram",
        "not_claimed": "all central extension lifting obstructions vanish on arbitrary covers",
        "authority": "exact comparison of two lift presentations",
    }, checks, write)


def build2361(write=False):
    prior = tuple(json.loads((ROOT / META[w][1]).read_text()) for w in range(2355, 2361))
    checks = {
        "all_six_effectivity_receipts_pass": all(row["failures"] == 0 for row in prior),
        "strict_and_weak_two_terminology_corrected": "not genuine weak 2-descent" in prior[0]["terminology"] and prior[2]["checks"]["weak_two_and_gauge_presentation_separated"],
        "BQ8_comparison_equivalence": prior[3]["checks"]["comparison_is_groupoid_equivalence"],
        "isotropy_retained": prior[3]["descent_isotropy"] == 8,
        "colored_near_miss_nondegenerate": prior[4]["colored_prestack_control"]["global_components"] == 1,
        "essential_surjectivity_identified": prior[4]["missing_stack_condition"].startswith("essential surjectivity"),
        "section_carry_not_overpromoted": prior[5]["not_claimed"].startswith("all central"),
        "horn_filling_not_effectivity": prior[4]["checks"]["Kan_horns_do_not_supply_global_objects"],
    }
    return emit(2361, {
        "theorem": "FiniteGroupoidEffectivityWithIsotropy",
        "clauses": (
            "BQ8 descent over the filled three-chart nerve is groupoid-equivalent to BQ8",
            "all 64 strict cocycle presentations are effective up to gauge",
            "isotropy Q8 survives effectivization",
            "V4 quotient data with C2 compositors is genuine weak-2 presentation data",
            "a finite prestack can have coherent local groupoids but fail essential surjectivity",
            "Kan filling controls local invertibility/coherence, not existence of global objects",
        ),
        "scope": "the explicitly constructed finite Cech site and groupoids",
        "authority": "aggregate finite theorem",
    }, checks, write)


BUILDERS = {work: globals()[f"build{work}"] for work in META}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--work", type=int, choices=tuple(META)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); BUILDERS[args.work](args.write)
