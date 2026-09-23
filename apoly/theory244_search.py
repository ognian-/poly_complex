#!/usr/bin/env python3
"""Bounded typed Theory244 route enumerator; search never promotes claims."""

from __future__ import annotations

import argparse
from collections import deque

from theory241_common import ROOT, seal, write_json


# These are receiver-typed construction actions, not proximity scores.
RULES = [
    ("mixed-corner-native-Chow", "C8Pair", "EdgeChow49", (), "theory244-edgepair.md"),
    ("raw-Chow-half-split", "RawD49", "HalfDifferenceChow49", (), "theory244-edgepair.md"),
    ("Ran-join-weighted-quotient", "SurfacePrimitive301", "ExceptionalOdd301", (), "theory244-cone-correspondence.md"),
    ("odd-localization", "ExceptionalOdd301", "MilnorOdd301", (), "theory244-cone-correspondence.md"),
    ("line-subpacket", "FermatLine49", "RawD49", (), "theory244-cone-correspondence.md"),
    ("Lefschetz-11", "SurfaceHodge175", "SurfaceDivisors175", (), "theory244-cone-correspondence.md"),
    ("cone-cycle", "SurfaceDivisors175", "LocalAlgebraic175", (), "theory244-cone-correspondence.md"),
    ("edge-to-raw-inclusion", "EdgeChow49", "RawD49", (), "theory244-edgepair.md"),
    ("period-frame-shape", "LocalRay49", "EdgeChow49", ("geometric_ray_to_Chow_map", "Hermitian_bilinear_normalization"), "theory244-edgepair.md"),
    ("affine-to-global-octic", "MilnorOdd301", "SmoothOcticChow", ("global_cycle_class_passage", "same_object_filtered_comparison"), "theory244-cone-correspondence.md"),
    ("explicit-nonline-divisor", "SurfaceDivisors175", "ExplicitNonline48", ("equations_for_48_divisors",), "theory244-cone-correspondence.md"),
    ("raw-cubic-to-Hodge-scheme", "RawThirdJet", "FullHodgeScheme", ("PGL_slice", "incidence_acceleration", "Gauss_Manin_connection"), "theory244-higher-jet.md"),
]
SEEDS = ("C8Pair", "RawD49", "SurfacePrimitive301", "SurfaceHodge175",
         "FermatLine49", "LocalRay49", "RawThirdJet")
TARGETS = ("EdgeChow49", "HalfDifferenceChow49", "ExceptionalOdd301",
           "MilnorOdd301", "LocalAlgebraic175", "SmoothOcticChow",
           "ExplicitNonline48", "FullHodgeScheme")


def enumerate_routes(depth=4):
    by_input = {}
    for name, source, target, debt, evidence in RULES:
        by_input.setdefault(source, []).append((name, target, debt, evidence))
    routes = []
    for seed in SEEDS:
        todo = deque([(seed, [], [], [], {seed})])
        while todo:
            current, names, debt, evidence, seen = todo.popleft()
            if names and current in TARGETS:
                routes.append({"id": f"T244-S{len(routes)+1:02d}",
                               "seed": seed, "target": current, "rules": names,
                               "guard_debt": sorted(set(debt)),
                               "evidence": evidence,
                               "status": "conditional" if debt else "receiver-local-checked",
                               "automatic_promotion": False})
            if len(names) == depth:
                continue
            for name, target, new_debt, source_file in by_input.get(current, ()):
                if target not in seen:
                    todo.append((target, names + [name], debt + list(new_debt),
                                 evidence + [source_file], seen | {target}))
    return routes


def build(write=False):
    routes = enumerate_routes()
    check = {
        "exact_edge_chow_route": any(r["seed"] == "C8Pair" and
            r["target"] == "EdgeChow49" and not r["guard_debt"] for r in routes),
        "exact_surface_to_milnor_route": any(r["seed"] == "SurfacePrimitive301" and
            r["target"] == "MilnorOdd301" and not r["guard_debt"] for r in routes),
        "nonline_existence_route": any(r["seed"] == "SurfaceHodge175" and
            r["target"] == "LocalAlgebraic175" and not r["guard_debt"] for r in routes),
        "ray_chow_not_auto_promoted": all(r["guard_debt"] for r in routes
            if r["seed"] == "LocalRay49"),
        "global_chow_not_auto_promoted": all(r["guard_debt"] for r in routes
            if r["target"] == "SmoothOcticChow"),
        "third_jet_guard_visible": all("PGL_slice" in r["guard_debt"]
            for r in routes if r["target"] == "FullHodgeScheme"),
    }
    assert all(check.values())
    payload = seal({
        "schema": "Theory244-guarded-typed-route-search-v1",
        "baseline": "Theory243 atlas and grammar pinned in theory244-plan.md",
        "depth_bound": 4,
        "rule_count": len(RULES),
        "routes": routes,
        "checks": check,
        "negative_scope": "No-path is bounded by this Theory244 typed slice, its 12 rules and depth four",
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory244-search.json", payload)
    return payload


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({"rules": result["rule_count"], "routes": len(result["routes"]),
           "guarded": sum(bool(r["guard_debt"]) for r in result["routes"])})
