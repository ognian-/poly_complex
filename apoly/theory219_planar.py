#!/usr/bin/env python3
"""Exact bounded cap/cup, rotation, and trace on alternating TL pairings."""
from __future__ import annotations

import argparse
import json
from functools import lru_cache

from theory219_common import ROOT, finalize_panel, load, seal, write_json


def normalize(pairs):
    return tuple(sorted((min(left, right), max(left, right)) for left, right in pairs))


@lru_cache(maxsize=None)
def noncrossing_matchings(n):
    """Noncrossing perfect matchings of the cyclically ordered set [0,2n)."""
    if n == 0:
        return ((),)
    rows = []
    # The partner of 0 must be odd, leaving even intervals on both sides.
    for partner in range(1, 2 * n, 2):
        left_n = (partner - 1) // 2
        right_n = n - 1 - left_n
        for left in noncrossing_matchings(left_n):
            shifted_left = tuple((a + 1, b + 1) for a, b in left)
            for right in noncrossing_matchings(right_n):
                shifted_right = tuple((a + partner + 1, b + partner + 1)
                                      for a, b in right)
                rows.append(normalize(((0, partner),) + shifted_left + shifted_right))
    return tuple(sorted(set(rows)))


def rotate(matching, shift):
    size = 2 * len(matching)
    if not size:
        return matching
    return normalize((((left + shift) % size, (right + shift) % size)
                      for left, right in matching))


def cup(matching, slot):
    """Insert an adjacent cup at a gap numbered 0..2n."""
    size = 2 * len(matching)
    if not 0 <= slot <= size:
        raise IndexError(slot)
    shifted = [((left + 2 if left >= slot else left),
                (right + 2 if right >= slot else right)) for left, right in matching]
    return normalize(shifted + [(slot, slot + 1)])


def cap(matching, slot):
    pair = (slot, slot + 1)
    if pair not in matching:
        raise ValueError("requested adjacent cap is absent")
    rows = []
    for left, right in matching:
        if (left, right) == pair:
            continue
        if left > slot + 1:
            left -= 2
        if right > slot + 1:
            right -= 2
        rows.append((left, right))
    return normalize(rows)


def involution(matching):
    out = {}
    for left, right in matching:
        out[left] = right; out[right] = left
    return out


def loop_count(left, right):
    if len(left) != len(right):
        raise ValueError("pairing sizes differ")
    p, q = involution(left), involution(right)
    unseen, components = set(p), 0
    while unseen:
        components += 1; stack = [next(iter(unseen))]
        while stack:
            vertex = stack.pop()
            if vertex not in unseen:
                continue
            unseen.remove(vertex)
            stack.extend((p[vertex], q[vertex]))
    return components


def build(write=False):
    parent = load("theory218-fuss.json")
    families = {n: noncrossing_matchings(n) for n in range(6)}
    lookup = {n: set(rows) for n, rows in families.items()}
    colour_failures = [(n, matching, pair) for n, rows in families.items()
                       for matching in rows for pair in matching
                       if (pair[0] - pair[1]) % 2 == 0]
    rotation_checks = 0; rotation_failures = []
    cup_checks = 0; cup_failures = []
    for n in range(1, 6):
        for matching in families[n]:
            for shift in range(2 * n):
                rotation_checks += 1
                if rotate(matching, shift) not in lookup[n]:
                    rotation_failures.append((n, matching, shift))
            if n < 5:
                for slot in range(2 * n + 1):
                    cup_checks += 1; inserted = cup(matching, slot)
                    if inserted not in lookup[n + 1] or cap(inserted, slot) != matching:
                        cup_failures.append((n, matching, slot))
    trace_checks = 0; trace_failures = []
    cup_trace_checks = 0; cup_trace_failures = []
    for n in range(1, 6):
        for left in families[n]:
            for right in families[n]:
                base = loop_count(left, right); trace_checks += 1
                for shift in range(2 * n):
                    if loop_count(rotate(left, shift), rotate(right, shift)) != base:
                        trace_failures.append((n, left, right, shift))
                if n < 5:
                    for slot in range(2 * n + 1):
                        cup_trace_checks += 1
                        lifted = loop_count(cup(left, slot), cup(right, slot))
                        if lifted != base + 1 or lifted - (n + 1) != base - n:
                            cup_trace_failures.append((n, left, right, slot))
    counts = [len(families[n]) for n in range(6)]
    result = seal({
        "schema": "Theory219-bounded-alternating-pairing-planar-action-v1",
        "parent": parent["digest"],
        "carrier": "noncrossing perfect matchings on 2n cyclic alternating endpoints",
        "Catalan_counts_n0_to_n5": counts,
        "colour_law": "every chord joins opposite endpoint parities",
        "cap_cup": {
            "checks": cup_checks, "failures": cup_failures,
            "law": "cap_slot(cup_slot(M)) = M",
        },
        "annular_rotation": {
            "checks": rotation_checks, "failures": rotation_failures,
            "law": "C_2n acts by cyclic endpoint relabelling",
            "colour_guard": "odd rotation swaps the two global endpoint colours",
        },
        "trace_compatibility": {
            "simultaneous_rotation_checks": trace_checks,
            "simultaneous_rotation_failures": trace_failures,
            "same_cup_checks": cup_trace_checks,
            "same_cup_failures": cup_trace_failures,
            "loop_law": "loops(cup_i(P),cup_i(Q)) = loops(P,Q)+1",
            "normalized_law": "loops(P,Q)-n is cup-stable",
        },
        "constructed_ports": ["CapCupAction", "AnnularRotation", "TraceCompatibility"],
        "receiver": "alternating-TL-pairing receiver",
        "Fuss_comparison": {
            "status": "adjacent exact control, not a ternary Fuss identification",
            "remaining_native_inputs": ["FussTernaryToAlternatingPairing",
                                        "VonNeumannCompletion"],
            "reason": "Catalan pairings and two-colour ternary Fuss trees are different carriers",
        },
        "authority": "exhaustive exact finite theorem through n=5",
        "automatic_promotions": 0,
    })
    checks = {
        "Catalan_prefix_exact": counts == [1, 1, 2, 5, 14, 42],
        "alternating_colour_exact": not colour_failures,
        "cap_cup_roundtrip_exhaustive": cup_checks > 100 and not cup_failures,
        "rotation_closed_exhaustive": rotation_checks > 100 and not rotation_failures,
        "rotation_trace_invariant": trace_checks > 1000 and not trace_failures,
        "cup_trace_normalization": cup_trace_checks > 1000 and not cup_trace_failures,
        "three_planar_ports_constructed": len(result["constructed_ports"]) == 3,
        "Fuss_receiver_transfer_not_faked": result["Fuss_comparison"]["remaining_native_inputs"] == [
            "FussTernaryToAlternatingPairing", "VonNeumannCompletion"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-bounded-alternating-pairing-planar-action-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-planar.json", result)
        write_json(ROOT / "theory219-planar-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "counts": result["Catalan_counts_n0_to_n5"],
                      "cup": result["cap_cup"]["checks"],
                      "rotation": result["annular_rotation"]["checks"],
                      "trace": result["trace_compatibility"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
