"""Prospectively frozen exact-cotangent bundles for the unchanged search kernel."""
from __future__ import annotations

import json

from cotangent_ramification_common import digest, root
from cross_domain_correspondence_common import DomainBundle
from generative_correspondence_kernel import ConstructorSpec, construct
from generative_observer_collisions import ObserverSpec


def read(path):
    return json.loads((root() / path).read_text())


def build_objects(bundle: DomainBundle, split: str):
    return tuple(construct(bundle.constructor, recipe) for recipe in bundle.recipes if recipe[-1] == split)


def continuation_bundle():
    gate = read("evidence/exact-graph-Floer-continuation-gate-v1.json")
    coherence = read("evidence/exact-graph-Floer-two-parameter-coherence-v1.json")
    cube_ids = tuple(row["id"] for row in coherence["compactified_moduli_cubes"])
    attacks = gate["single_face_attacks"]

    def accepts(parameters):
        cube_index, variant, split = parameters
        return isinstance(cube_index, int) and 0 <= cube_index < len(cube_ids) and variant in ("full", "delete-side", "delete-broken") and split in ("train", "holdout")

    def builder(parameters):
        cube_index, variant, split = parameters; cube = cube_ids[cube_index]
        if variant == "full":
            removed = "none"; residue = (); faces = 6
        else:
            wants_broken = variant == "delete-broken"
            witness = next(row for row in attacks if row["carrier"] == cube and row["carrier_kind"] == "moduli-cube" and row["removed_face"].startswith("Q:") == wants_broken)
            removed = witness["removed_face"]
            residue = tuple(sorted(witness["second_boundary_residue"].items()))
            faces = 5
        return {
            "cube": cube, "variant": variant, "split": split,
            "chain_shadow": digest((coherence["chain_map_xy"], coherence["chain_map_yx"], coherence["chain_homotopy"])),
            "face_count": faces, "removed_face": removed,
            "second_boundary": residue, "second_boundary_terms": len(residue),
            "orientation_intact": True,
        }

    spec = ConstructorSpec("exact-Floer-coherence-carrier", "ExactFloerContinuationCarrier",
                           ("cube_index", "variant", "split"), 4, "constructor-only", builder, accepts)
    recipes = tuple((index, variant, split)
                    for split, indices in (("train", (0, 1)), ("holdout", (2, 3)))
                    for index in indices for variant in ("full", "delete-side", "delete-broken"))
    applicable = lambda obj: obj.kind == "ExactFloerContinuationCarrier"
    coarse = ObserverSpec("Floer-chain-homotopy-shadow", spec.output_kind, "ChainShadow", 1,
                          ("parameter-faces", "orientation", "compactification"), "observation-only", applicable,
                          lambda obj: (obj.payload["cube"], obj.payload["chain_shadow"]))
    fine = (
        ObserverSpec("Floer-face-count", spec.output_kind, "NaturalNumber", 1,
                     ("face-identity", "orientation"), "observation-only", applicable, lambda obj: obj.payload["face_count"]),
        ObserverSpec("Floer-boundary-support", spec.output_kind, "NaturalNumber", 2,
                     ("coefficients", "face-identity"), "observation-only", applicable, lambda obj: obj.payload["second_boundary_terms"]),
        ObserverSpec("Floer-oriented-second-boundary", spec.output_kind, "OrientedChain", 4,
                     (), "observation-only", applicable, lambda obj: obj.payload["second_boundary"]),
    )
    return DomainBundle("exact-Floer-continuation", spec, recipes, coarse, fine,
                        ("Floer-boundary-support", "Floer-oriented-second-boundary", "Floer-face-count"))


def scale_bundle():
    def accepts(parameters):
        scale, split = parameters
        return isinstance(scale, int) and not isinstance(scale, bool) and scale != 0 and split in ("train", "holdout")

    def builder(parameters):
        scale, split = parameters; magnitude = abs(scale)
        return {
            "scale": scale, "split": split,
            "chain_ranks": (1, 2, 1), "homology_ranks": (1, 2, 1),
            "action_by_generator": (("M", 2 * scale), ("X", 0), ("Y", 0), ("m", -2 * scale)),
            "energy_spectrum": (2 * magnitude, 4 * magnitude),
            "homological_degree_by_generator": (("M", 2 if scale > 0 else 0), ("X", 1), ("Y", 1), ("m", 0 if scale > 0 else 2)),
            "epsilon_unit": 1,
        }

    spec = ConstructorSpec("scaled-exact-cotangent-brane", "FilteredExactGraphComplex",
                           ("signed_scale", "split"), 2, "constructor-only", builder, accepts)
    recipes = tuple((scale, split) for split, scales in (("train", (1, -1, 2, -2)), ("holdout", (3, -3, 5, -5))) for scale in scales)
    applicable = lambda obj: obj.kind == "FilteredExactGraphComplex"
    coarse = ObserverSpec("unfiltered-Floer-homology", spec.output_kind, "RankProfile", 1,
                          ("action", "energy", "generator-grading", "orientation"), "observation-only", applicable,
                          lambda obj: (obj.payload["chain_ranks"], obj.payload["homology_ranks"]))
    fine = (
        ObserverSpec("Maslov-grading-by-generator", spec.output_kind, "GradedProfile", 1,
                     ("scale-magnitude", "action", "energy"), "observation-only", applicable, lambda obj: obj.payload["homological_degree_by_generator"]),
        ObserverSpec("strip-energy-spectrum", spec.output_kind, "FilteredSpectrum", 2,
                     ("action-sign", "generator-grading"), "observation-only", applicable, lambda obj: obj.payload["energy_spectrum"]),
        ObserverSpec("action-by-generator", spec.output_kind, "FilteredSpectrum", 3,
                     ("strip-incidence", "orientation-lines"), "observation-only", applicable, lambda obj: obj.payload["action_by_generator"]),
        ObserverSpec("full-filtered-brane-signature", spec.output_kind, "TypedFilteredComplex", 6,
                     (), "observation-only", applicable,
                     lambda obj: (obj.payload["action_by_generator"], obj.payload["energy_spectrum"], obj.payload["homological_degree_by_generator"])),
    )
    return DomainBundle("exact-Floer-scale", spec, recipes, coarse, fine,
                        ("action-by-generator", "Maslov-grading-by-generator", "strip-energy-spectrum", "full-filtered-brane-signature"))


def polygon_bundle():
    fold = read("evidence/exact-graph-Ainfinity-fold-v1.json")
    relation_ports = tuple(row["port"] for row in fold["K4_relation_panels"])

    def accepts(parameters):
        relation_index, variant, split = parameters
        return isinstance(relation_index, int) and 0 <= relation_index < len(relation_ports) and variant in ("full", "delete-left", "delete-right", "unsigned") and split in ("train", "holdout")

    def builder(parameters):
        relation_index, variant, split = parameters; port = relation_ports[relation_index]
        if variant == "full": endpoint_count = 2; boundary = (); orientation_kind = "signed-complete"
        elif variant == "delete-left": endpoint_count = 1; boundary = (("right", 1),); orientation_kind = "signed-missing-left"
        elif variant == "delete-right": endpoint_count = 1; boundary = (("left", -1),); orientation_kind = "signed-missing-right"
        else: endpoint_count = 2; boundary = (("left", 1), ("right", 1)); orientation_kind = "unsigned-complete"
        return {
            "port": port, "variant": variant, "split": split,
            "strict_q2_shadow": "q1=0; q2 associative",
            "endpoint_count": endpoint_count, "formal_boundary": boundary,
            "boundary_terms": len(boundary), "orientation_kind": orientation_kind,
            "q3_status": "not determined by strict shadow",
        }

    spec = ConstructorSpec("K4-Floer-relation-carrier", "ExactFloerPolygonCarrier",
                           ("relation_index", "variant", "split"), 4, "constructor-only", builder, accepts)
    recipes = tuple((index, variant, split)
                    for split, indices in (("train", (0, 1)), ("holdout", (2, 3)))
                    for index in indices for variant in ("full", "delete-left", "delete-right", "unsigned"))
    applicable = lambda obj: obj.kind == "ExactFloerPolygonCarrier"
    coarse = ObserverSpec("strict-q2-shadow", spec.output_kind, "AssociativeShadow", 1,
                          ("K4-incidence", "orientation", "q3", "moduli-components"), "observation-only", applicable,
                          lambda obj: (obj.payload["port"], obj.payload["strict_q2_shadow"]))
    fine = (
        ObserverSpec("K4-endpoint-count", spec.output_kind, "NaturalNumber", 1,
                     ("endpoint-identity", "orientation"), "observation-only", applicable, lambda obj: obj.payload["endpoint_count"]),
        ObserverSpec("K4-boundary-support", spec.output_kind, "NaturalNumber", 2,
                     ("endpoint-identity", "coefficients"), "observation-only", applicable, lambda obj: obj.payload["boundary_terms"]),
        ObserverSpec("K4-orientation-kind", spec.output_kind, "OrientationType", 2,
                     ("component-geometry",), "observation-only", applicable, lambda obj: obj.payload["orientation_kind"]),
        ObserverSpec("K4-oriented-boundary", spec.output_kind, "OrientedChain", 4,
                     (), "observation-only", applicable, lambda obj: obj.payload["formal_boundary"]),
    )
    return DomainBundle("exact-Floer-polygon", spec, recipes, coarse, fine,
                        ("K4-boundary-support", "K4-orientation-kind", "K4-oriented-boundary", "K4-endpoint-count"))


def domain_bundles():
    return (continuation_bundle(), scale_bundle(), polygon_bundle())
