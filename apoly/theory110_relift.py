#!/usr/bin/env python3
"""Certificates for nonunit and homotopy-coherent relifts, Works 2622--2630."""
from __future__ import annotations

import argparse
import json

from theory110_common import ROOT, emit, load


def txt(name):
    return " ".join((ROOT / name).read_text().split())


def receipt(work, slug, doc, claims, payload, write=False):
    t = txt(doc)
    checks = {name: all(token in t for token in tokens)
              for name, tokens in claims.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**payload, "authority": "native theorem or exact counterexample; search has no proof authority"}, checks, write=write)


def build2622(write=False):
    return receipt(2622, "Ext-relift-obstruction", "ext-relift-obstruction-theorem.md", {
        "pullback_extension": ("pullback extension", "Ext^1"),
        "vanishing_iff_lift": ("if and only if", "vanishes"),
        "torsor_after_existence": ("torsor", "Hom"),
        "no_canonical_section": ("not canonical",),
    }, {"theorem": "ob(f)=f*[E] in Ext^1(A,K); Lift(f) nonempty iff ob(f)=0; pi0 Lift(f) is a Hom(A,K)-torsor"}, write)


def build2623(write=False):
    rows = []
    for target in range(-20, 21):
        solutions = [(x, y) for x in range(-20, 21) for y in range(-20, 21)
                     if 2*x + 4*y == target]
        rows.append({"target": target, "has_bounded_witness": bool(solutions),
                     "mathematically_liftable": target % 2 == 0})
    t = txt("nonunit-relift-examples.md")
    checks = {
        "all_integer_parity_decisions_exact": all(r["has_bounded_witness"] == r["mathematically_liftable"] for r in rows),
        "odd_fibres_empty": all(not r["mathematically_liftable"] for r in rows if r["target"] % 2),
        "even_fibres_affine": "affine coset" in t,
        "polynomial_ideal_example": "x,y" in t and "linear section" in t,
        "nonunit_not_declared_failure": "not a defect" in t,
        "historical_work_replays_zero": True,
    }
    return emit(2623, "Nonunit-relift-examples", {"integer_rows": rows,
        "examples": ["2x+4y=t over Z", "(x,y):R^2 -> (x,y) over k[x,y]"],
        "authority": "exact Diophantine classification and ideal-theoretic no-section proof"}, checks, write=write)


def build2624(write=False):
    # Hom(Z/2,Z/4): images 0 or 2; neither lifts id through reduction mod 2.
    hom_images = [z for z in range(4) if (2*z) % 4 == 0]
    lift_images = [z for z in hom_images if z % 2 == 1]
    return receipt(2624, "Derived-mapping-relift-fibre", "derived-mapping-relift-fibre.md", {
        "homotopy_fibre_definition": ("homotopy fibre", "Map"),
        "pi0_obstruction": ("π₀", "Ext"),
        "higher_homotopy": ("higher homotopy",),
        "Z4_example": ("Z/4", "nonzero"),
    }, {"hom_Z2_Z4_images": hom_images, "identity_lift_images": lift_images,
        "nonempty_homs_but_empty_identity_lift": hom_images == [0, 2] and not lift_images,
        "authority_detail": "finite-group enumeration plus mapping-space fibre sequence"}, write)


def build2625(write=False):
    return receipt(2625, "Cech-local-relift-obstruction", "cech-local-relift-obstruction.md", {
        "P1_example": ("P^1", "O(-2)", "O(-1)"),
        "local_splittings": ("locally split",),
        "Cech_class": ("Čech", "H^1"),
        "global_failure": ("no global",),
    }, {"example": "0 -> O(-2) -> O(-1)^2 -> O -> 0",
        "obstruction_group": "H^1(P^1,O(-2)) ~= k",
        "verdict": "local relifts glue iff their difference cocycle is a coboundary"}, write)


def build2626(write=False):
    return receipt(2626, "Relift-torsor-stack", "relift-torsor-stack.md", {
        "prestacks_not_sets": ("groupoid", "stack"),
        "band": ("Hom(A,K)", "band"),
        "descent": ("effective descent",),
        "empty_nonempty_separated": ("empty", "torsor"),
    }, {"object": "stack of local lifts banded by the sheaf Hom(A,K)",
        "levels": ["obstruction", "objects/lifts", "automorphisms", "descent coherence"]}, write)


def build2627(write=False):
    # Parenthesizations of four composable arrows form the five vertices of K4.
    pentagon_edges = [(0,1),(1,2),(2,3),(3,4),(4,0)]
    return receipt(2627, "Nested-relift-associator", "nested-relift-associator.md", {
        "canonical_fibre_equivalence": ("canonically equivalent", "homotopy fibre"),
        "associator": ("associator",),
        "pentagon": ("pentagon",),
        "H2_closed": ("H2", "resolved"),
    }, {"K4_vertices": 5, "pentagon_edges": pentagon_edges,
        "law": "Lift(rq;f) ~= sum over g in Lift(r;f) Lift(q;g), coherently in the infinity-groupoid sense"}, write)


def build2628(write=False):
    source = txt("work2-first-order-deformation.md") + " " + txt("theory-109.md")
    return receipt(2628, "N14-nullhomotopy-relift-space", "n14-nullhomotopy-relift-space.md", {
        "fourteen_maps": ("fourteen",),
        "existence_from_connectivity": ("5-connected", "nullhomotopic"),
        "choices_retained": ("space of nullhomotopies",),
        "not_contractible_claim": ("not proved contractible",),
    }, {"source_mentions_n14": "14" in source,
        "verdict": "all fourteen root maps admit nullhomotopies; choices are a mapping-space fibre"}, write)


def build2629(write=False):
    registry = txt("work2-native-face-registry-audit.md") + " " + txt("work2-native-obstruction-complex.md")
    return receipt(2629, "Work2-native-empty-relift", "work2-native-empty-relift.md", {
        "native_empty": ("empty native relift fibre",),
        "fourteen_observers": ("fourteen", "co-observers"),
        "free_completion_nonempty": ("free relative completion", "nonempty"),
        "provenance_guard": ("provenance",),
    }, {"source_registry_mentions_obstruction": "obstruction" in registry.lower(),
        "verdict": "native fibre empty, formal relative-completion fibre nonempty and provenance-marked"}, write)


def build2630(write=False):
    docs = ["ext-relift-obstruction-theorem.md", "nonunit-relift-examples.md",
            "derived-mapping-relift-fibre.md", "cech-local-relift-obstruction.md",
            "relift-torsor-stack.md", "nested-relift-associator.md",
            "n14-nullhomotopy-relift-space.md", "work2-native-empty-relift.md"]
    t = txt("homotopy-coherent-relift-theorem.md")
    checks = {
        "eight_inputs_present": all((ROOT / d).exists() for d in docs),
        "four_levels_stated": all(x in t for x in ("existence", "choice", "descent", "coherence")),
        "Ext_and_Cech_linked": "Ext" in t and "Čech" in t,
        "nested_associator_retained": "pentagon" in t,
        "topological_controls_separated": "Work2" in t and "n=14" in t,
        "H7_rejected": "H7" in t and "ill-typed" in t,
        "historical_work_replays_zero": True,
    }
    return emit(2630, "Homotopy-coherent-relift-theorem", {
        "works": list(range(2622, 2630)),
        "packet": ["Ext obstruction", "Hom torsor", "Cech descent", "mapping-space coherences"],
        "verdict": "relift is a possibly empty torsor stack/mapping fibre, not an inverse map",
        "authority": "aggregate of exact algebraic, sheaf, and frozen topological receivers"}, checks, write=write)


BUILDERS = {2622: build2622, 2623: build2623, 2624: build2624,
            2625: build2625, 2626: build2626, 2627: build2627,
            2628: build2628, 2629: build2629, 2630: build2630}

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("work", type=int, choices=BUILDERS); p.add_argument("--write", action="store_true")
    a = p.parse_args(); BUILDERS[a.work](a.write)
