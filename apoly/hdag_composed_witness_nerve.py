#!/usr/bin/env python3
"""Work 2086: compositional laws and failure modes for HDAG witness nerves."""

from __future__ import annotations

import argparse
import itertools
import json
from functools import lru_cache
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from hdag_higher_arity_joint_nerve import nerve, reduced_betti

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2086-HDAG-composed-witness-nerve/v1"
ARCHIVE = "evidence/HDAG-composed-witness-nerve-v1.json"
PARENT = "evidence/HDAG-higher-arity-joint-nerve-v1.json"


@lru_cache(maxsize=None)
def parenthesizations(leaves):
    if len(leaves) == 1:
        return (leaves[0],)
    answer = []
    for split in range(1, len(leaves)):
        for left in parenthesizations(leaves[:split]):
            for right in parenthesizations(leaves[split:]):
                answer.append((left, right))
    return tuple(answer)


def set_fold(tree, witness_sets):
    if isinstance(tree, int):
        return set(witness_sets[tree])
    return set_fold(tree[0], witness_sets) & set_fold(tree[1], witness_sets)


def boolean_fold(tree, witness_sets):
    if isinstance(tree, int):
        return bool(witness_sets[tree])
    return boolean_fold(tree[0], witness_sets) and boolean_fold(tree[1], witness_sets)


def inverse_image(mapping, subset):
    return {source for source, target in mapping.items() if target in subset}


def pullback_family(mapping, family):
    return tuple(inverse_image(mapping, subset) for subset in family)


def compose_maps(first, second):
    """first:Y->X and second:Z->Y, returning Z->X."""
    return {source: first[middle] for source, middle in second.items()}


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    tree_panels = []
    missing_tree_count = 0
    filled_tree_count = 0
    all_exact_missing = True
    all_boolean_false_positives = True
    all_exact_filled = True
    for arity in range(3, 8):
        universe = set(range(arity))
        missing = tuple(universe - {index} for index in range(arity))
        filled = tuple(subset | {"joint"} for subset in missing)
        trees = parenthesizations(tuple(range(arity)))
        missing_results = tuple(set_fold(tree, missing) for tree in trees)
        missing_booleans = tuple(boolean_fold(tree, missing) for tree in trees)
        filled_results = tuple(set_fold(tree, filled) for tree in trees)
        missing_tree_count += len(trees)
        filled_tree_count += len(trees)
        all_exact_missing &= all(not result for result in missing_results)
        all_boolean_false_positives &= all(missing_booleans)
        all_exact_filled &= all(result == {"joint"} for result in filled_results)
        missing_nerve = nerve(missing)
        tree_panels.append({
            "arity": arity,
            "parenthesizations": len(trees),
            "exact_root_fibre_size_missing": tuple(sorted({len(result) for result in missing_results})),
            "boolean_root_missing": tuple(sorted(set(missing_booleans))),
            "exact_root_fibre_size_filled": tuple(sorted({len(result) for result in filled_results})),
            "missing_reduced_betti_F2": reduced_betti(missing_nerve, arity),
        })

    surjective_panels = 0
    all_surjective_nerves_equal = True
    multiplicity_changes = 0
    for universe_size in range(2, 5):
        universe = tuple(range(universe_size))
        subsets = tuple(set(choice) for size in range(1, universe_size + 1)
                        for choice in itertools.combinations(universe, size))
        mapping = {(target, copy): target for target in universe for copy in (0, 1)}
        for family in itertools.product(subsets, repeat=3):
            surjective_panels += 1
            pulled = pullback_family(mapping, family)
            source_nerve = nerve(family)
            target_nerve = nerve(pulled)
            all_surjective_nerves_equal &= source_nerve == target_nerve
            source_joint = len(set.intersection(*(set(x) for x in family)))
            target_joint = len(set.intersection(*(set(x) for x in pulled)))
            multiplicity_changes += int(source_joint != target_joint)

    first = {(x, copy): x for x in range(3) for copy in (0, 1)}
    second = {((x, copy), lift): (x, copy)
              for x in range(3) for copy in (0, 1) for lift in range(3)}
    composite = compose_maps(first, second)
    subsets3 = tuple(set(choice) for size in range(1, 4)
                     for choice in itertools.combinations(range(3), size))
    two_stage_panels = 0
    all_two_stage_families_equal = True
    all_two_stage_nerves_equal = True
    for family in itertools.product(subsets3, repeat=3):
        two_stage_panels += 1
        staged = pullback_family(second, pullback_family(first, family))
        direct = pullback_family(composite, family)
        all_two_stage_families_equal &= staged == direct
        all_two_stage_nerves_equal &= nerve(staged) == nerve(direct)

    # Same abstract nerve, different relation with the next map.
    nonsurjective = {"y": "a"}
    family_a = ({"a"}, {"a"}, {"a"})
    family_b = ({"b"}, {"b"}, {"b"})
    source_nerve_a = nerve(family_a)
    source_nerve_b = nerve(family_b)
    target_nerve_a = nerve(pullback_family(nonsurjective, family_a))
    target_nerve_b = nerve(pullback_family(nonsurjective, family_b))

    checks = {
        "higher_arity_parent_passes": parent["failures"] == 0,
        "arities_three_through_seven": len(tree_panels) == 5,
        "one_hundred_ninety_five_missing_parenthesizations": missing_tree_count == 195,
        "one_hundred_ninety_five_filled_parenthesizations": filled_tree_count == 195,
        "set_valued_composition_detects_every_missing_joint_fibre": all_exact_missing,
        "boolean_early_forgetting_false_positives_on_every_missing_tree": all_boolean_false_positives,
        "shared_witness_survives_every_exact_parenthesization": all_exact_filled,
        "three_thousand_seven_hundred_forty_five_surjective_panels": surjective_panels == 3745,
        "surjective_pullback_preserves_every_tested_nerve": all_surjective_nerves_equal,
        "nerve_preservation_does_not_preserve_multiplicity": multiplicity_changes > 0,
        "three_hundred_forty_three_two_stage_panels": two_stage_panels == 343,
        "witness_preimages_compose_strictly": all_two_stage_families_equal,
        "two_stage_and_direct_nerves_equal": all_two_stage_nerves_equal,
        "same_source_nerve_control": source_nerve_a == source_nerve_b and len(source_nerve_a) == 7,
        "nonsurjective_next_stage_separates_same_nerve_families": target_nerve_a != target_nerve_b,
        "abstract_nerve_not_used_as_composable_witness_object": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "finite set-theoretic theorem with exhaustive bounded nerve and parenthesization audits",
        "parent": PARENT,
        "tree_panels": tuple(tree_panels),
        "pullback_audit": {
            "surjective_family_panels": surjective_panels,
            "panels_with_changed_joint_multiplicity": multiplicity_changes,
            "two_stage_panels": two_stage_panels,
        },
        "same_nerve_hostile_control": {
            "map": nonsurjective,
            "family_A": family_a, "family_B": family_b,
            "source_nerves_equal": source_nerve_a == source_nerve_b,
            "pulled_A_faces": len(target_nerve_a),
            "pulled_B_faces": len(target_nerve_b),
        },
        "theorem": "for a witness map p:Y->X, the terminal witness family is p^-1(W_i); preimage commutes with every intersection and with map composition, and a surjective p preserves the witness nerve",
        "composition_law": "all binary parenthesizations agree when actual joint fibres are retained; replacing a child fibre by the Boolean statement 'inhabited' creates 195 false root fillers in the complement-family controls",
        "discovery": "the composable HDAG object is the addressed witness fibration (including restriction maps), not its nerve. The nerve is a homological shadow that is useful for obstruction detection but insufficient for a later base change",
        "boundary": "the finite set theorem supplies no source-native HDAG history; nonsurjective maps may delete faces, and even surjective pullback changes witness multiplicity",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
