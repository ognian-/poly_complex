"""Declarative domain bundles consumed unchanged by the correspondence kernel."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd
import json

from circular_planar_partition_chart import BOUNDARY, fixture
from cotangent_ramification_common import root
from generative_correspondence_kernel import ConstructorSpec, TypedObject, construct
from generative_observer_collisions import ObserverSpec
from grove_response_common import response
from native_electroid_measurement import coordinates, grove_packet


def qkey(value): return (value.numerator, value.denominator)
def matrix_key(value): return tuple(tuple(qkey(entry) for entry in row) for row in value)
def vector_key(value): return tuple(qkey(entry) for entry in value)


@dataclass(frozen=True, slots=True)
class DomainBundle:
    identifier: str
    constructor: ConstructorSpec
    recipes: tuple[tuple[object, ...], ...]
    coarse: ObserverSpec
    fine: tuple[ObserverSpec, ...]
    guided_order: tuple[str, ...]


def build_objects(bundle: DomainBundle, split: str):
    return tuple(construct(bundle.constructor, recipe) for recipe in bundle.recipes if recipe[-1] == split)


def descriptor(bundle: DomainBundle):
    return {
        "identifier": bundle.identifier,
        "constructor": {
            "identifier": bundle.constructor.identifier, "output_kind": bundle.constructor.output_kind,
            "parameter_names": bundle.constructor.parameter_names, "cost": bundle.constructor.cost,
            "authority": bundle.constructor.authority,
        },
        "recipes": bundle.recipes,
        "coarse_observer": bundle.coarse.identifier,
        "fine_observers": tuple({"identifier": row.identifier, "cost": row.cost, "loss": row.loss,
                                  "authority": row.authority} for row in bundle.fine),
        "guided_order": bundle.guided_order,
    }


def network_bundle():
    def accepts(parameters):
        shape, a, b, c, tail, split = parameters
        return shape in ("star", "triangle", "triangle-leaf") and all(isinstance(v, int) and v > 0 for v in (a, b, c, tail)) and split in ("train", "holdout")

    def builder(parameters):
        shape, a, b, c, tail, split = parameters
        graphs = fixture((Q(a), Q(b), Q(c)), Q(tail)); index = ("star", "triangle", "triangle-leaf").index(shape)
        graph = graphs[index]; packet = grove_packet(*graph); lam = coordinates(packet)
        pivot = next(value for value in lam if value)
        return {
            "shape": shape, "weights": (a, b, c), "tail": tail, "split": split,
            "response": matrix_key(response(*graph, BOUNDARY)),
            "absolute_grove": vector_key(packet),
            "projective_Lam": vector_key(tuple(value / pivot for value in lam)),
            "edge_count": len(graph[1]),
        }

    spec = ConstructorSpec("native-electrical-network", "NetworkRealization",
                           ("shape", "a", "b", "c", "tail", "split"), 4,
                           "constructor-only", builder, accepts)
    recipes = tuple((shape, *weights, tail, split)
                    for split, panels in (("train", (((3, 4, 5), 2),)),
                                          ("holdout", (((3, 5, 7), 2), ((4, 6, 9), 5))))
                    for weights, tail in panels for shape in ("star", "triangle", "triangle-leaf"))
    applicable = lambda obj: obj.kind == "NetworkRealization"
    coarse = ObserverSpec("boundary-response", "NetworkRealization", "RationalMatrix", 1,
                          ("absolute-normalization", "carrier", "grove-history"), "observation-only", applicable,
                          lambda obj: (obj.payload["weights"], obj.payload["tail"], obj.payload["response"]))
    fine = (
        ObserverSpec("edge-count", "NetworkRealization", "NaturalNumber", 2,
                     ("incidence", "weights"), "observation-only", applicable, lambda obj: obj.payload["edge_count"]),
        ObserverSpec("projective-Lam", "NetworkRealization", "ProjectiveVector", 3,
                     ("absolute-normalization",), "observation-only", applicable, lambda obj: obj.payload["projective_Lam"]),
        ObserverSpec("absolute-grove-packet", "NetworkRealization", "RationalVector", 4,
                     (), "observation-only", applicable, lambda obj: obj.payload["absolute_grove"]),
    )
    return DomainBundle("network", spec, recipes, coarse, fine,
                        ("projective-Lam", "absolute-grove-packet", "edge-count"))


def morse_bundle():
    attacks = json.loads((root() / "evidence/torus-Morse-missing-face-attack-v1.json").read_text())
    cube_ids = tuple(sorted({row["carrier"] for row in attacks["attacks"] if row["carrier_kind"] == "moduli-cube"}))

    def accepts(parameters):
        cube_index, variant, split = parameters
        return isinstance(cube_index, int) and 0 <= cube_index < len(cube_ids) and variant in ("full", "delete-side", "delete-broken") and split in ("train", "holdout")

    def builder(parameters):
        cube_index, variant, split = parameters; cube = cube_ids[cube_index]
        if variant == "full": residual = (); removed = "none"; faces = 6
        else:
            prefix = "Q:" if variant == "delete-broken" else None
            witness = next(row for row in attacks["attacks"] if row["carrier"] == cube and row["carrier_kind"] == "moduli-cube"
                           and ((prefix is not None and row["removed_face"].startswith(prefix)) or (prefix is None and not row["removed_face"].startswith("Q:"))))
            residual = tuple(sorted(witness["second_boundary"].items())); removed = variant.removeprefix("delete-"); faces = 5
        return {
            "cube": cube, "variant": variant, "split": split,
            "chain_shadow": (attacks["unchanged_chain_maps_digest"], attacks["unchanged_chain_homotopy"]),
            "second_boundary": residual, "second_boundary_terms": len(residual),
            "face_count": faces, "removed_class": removed,
        }

    spec = ConstructorSpec("torus-continuation-carrier", "MorseContinuationCarrier",
                           ("cube_index", "variant", "split"), 4, "constructor-only", builder, accepts)
    recipes = tuple((cube_index, variant, split)
                    for split, cube_index in (("train", 0), ("holdout", 1))
                    for variant in ("full", "delete-side", "delete-broken"))
    applicable = lambda obj: obj.kind == "MorseContinuationCarrier"
    coarse = ObserverSpec("chain-shadow", "MorseContinuationCarrier", "ChainHomotopyShadow", 1,
                          ("parameter-cell", "face-incidence", "orientation"), "observation-only", applicable,
                          lambda obj: (obj.payload["cube"], obj.payload["chain_shadow"]))
    fine = (
        ObserverSpec("face-count", "MorseContinuationCarrier", "NaturalNumber", 1,
                     ("face-identity", "orientation"), "observation-only", applicable, lambda obj: obj.payload["face_count"]),
        ObserverSpec("second-boundary-term-count", "MorseContinuationCarrier", "NaturalNumber", 2,
                     ("support", "coefficients"), "observation-only", applicable, lambda obj: obj.payload["second_boundary_terms"]),
        ObserverSpec("oriented-second-boundary", "MorseContinuationCarrier", "OrientedChain", 4,
                     (), "observation-only", applicable, lambda obj: obj.payload["second_boundary"]),
    )
    return DomainBundle("Morse", spec, recipes, coarse, fine,
                        ("second-boundary-term-count", "oriented-second-boundary", "face-count"))


def smith_profile(matrix):
    entries = tuple(abs(value) for row in matrix for value in row)
    d1 = 0
    for value in entries: d1 = gcd(d1, value)
    determinant = abs(matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0])
    return (d1, determinant // d1) if d1 else (0, 0)


def mod_nullity(matrix, prime):
    # The generated matrices are diagonal; compute rank from their two diagonal entries.
    return 2 - sum(matrix[index][index] % prime != 0 for index in range(2))


def presentation_bundle():
    def accepts(parameters):
        shape, n, split = parameters
        return shape in ("cyclic", "balanced") and isinstance(n, int) and n >= 2 and split in ("train", "holdout")

    def builder(parameters):
        shape, n, split = parameters
        matrix = ((1, 0), (0, n * n)) if shape == "cyclic" else ((n, 0), (0, n))
        return {
            "shape": shape, "n": n, "split": split, "matrix": matrix,
            "coarse": (2, n * n, ((1, 0), (0, 1))), "Smith": smith_profile(matrix),
            "mod_nullities": tuple((prime, mod_nullity(matrix, prime)) for prime in (2, 3, 5, 7, 11, 13, 17, 19)),
        }

    spec = ConstructorSpec("rank-two-integral-presentation", "IntegralPresentation",
                           ("shape", "n", "split"), 2, "constructor-only", builder, accepts)
    recipes = tuple((shape, n, split) for split, values in (("train", (6, 10, 15)), ("holdout", (13, 17, 19)))
                    for n in values for shape in ("cyclic", "balanced"))
    applicable = lambda obj: obj.kind == "IntegralPresentation"
    coarse = ObserverSpec("rank-support-determinant", "IntegralPresentation", "CoarsePresentation", 1,
                          ("integral-elementary-divisors",), "observation-only", applicable,
                          lambda obj: (obj.payload["n"], obj.payload["coarse"]))
    fine_rows = []
    for index, prime in enumerate((2, 3, 5, 7, 11, 13, 17, 19)):
        fine_rows.append(ObserverSpec(f"mod-{prime}-nullity", "IntegralPresentation", "NaturalNumber", 2,
                                      ("prime-power-thickness",), "observation-only", applicable,
                                      lambda obj, position=index: obj.payload["mod_nullities"][position][1]))
    fine_rows.append(ObserverSpec("Smith-profile", "IntegralPresentation", "InvariantFactors", 8,
                                  (), "observation-only", applicable, lambda obj: obj.payload["Smith"]))
    return DomainBundle("presentation", spec, recipes, coarse, tuple(fine_rows),
                        ("Smith-profile",) + tuple(f"mod-{prime}-nullity" for prime in (2, 3, 5, 7, 11, 13, 17, 19)))


def domain_bundles(): return (network_bundle(), morse_bundle(), presentation_bundle())

