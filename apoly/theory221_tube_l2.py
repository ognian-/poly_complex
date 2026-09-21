#!/usr/bin/env python3
"""Finite dihedral tube shadow, trace spectrum, and guarded L2 frontier."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction

from theory221_common import ROOT, finalize_panel, load, seal, write_json
from theory221_fuss_partition import even_noncrossing_partitions
from theory221_planar import orbit, rotate


def orbit_packets(n):
    family = even_noncrossing_partitions(n)
    seen = set(); packets = []
    group_order = max(1, 2 * n)
    for partition in family:
        if partition in seen:
            continue
        members = orbit(partition); seen.update(members)
        stabilizer = group_order // len(members)
        packets.append({"representative": partition, "orbit_size": len(members),
                        "stabilizer_order": stabilizer,
                        "reduced_cycle_determinant": len(members) ** 2})
    return packets


def build(write=False):
    receiver = load("theory221-receiver.json"); gram = load("theory221-gram.json")
    degrees = []
    for n in range(1, 6):
        family = even_noncrossing_partitions(n); packets = orbit_packets(n)
        histogram = Counter(packet["orbit_size"] for packet in packets)
        reduced_determinant = 1
        for packet in packets:
            reduced_determinant *= packet["reduced_cycle_determinant"]
        degrees.append({
            "n": n, "objects": len(family), "cyclic_group_order": 2 * n,
            "orbits": len(packets), "orbit_size_histogram":
                {str(key): value for key, value in sorted(histogram.items())},
            "zero_mass": Fraction(len(packets), len(family)),
            "reduced_rotation_laplacian_determinant": reduced_determinant,
            "orbit_stabilizer_checks": sum(packet["orbit_size"] * packet["stabilizer_order"] == 2 * n
                                            for packet in packets),
            "sample_packets": packets[:8],
        })
    rotation_checks = 0; failures = []
    for row in degrees:
        n = row["n"]
        for partition in even_noncrossing_partitions(n):
            current = partition
            for _ in range(2 * n):
                current = rotate(current, 1); rotation_checks += 1
            if current != partition:
                failures.append((n, partition))
    result = seal({
        "schema": "Theory221-finite-Fuss-dihedral-tube-shadow-v1",
        "parents": {"receiver": receiver["digest"], "Gram": gram["digest"]},
        "degree_packets": degrees,
        "zero_mass_profile": [row["zero_mass"] for row in degrees],
        "orbit_count_profile": [row["orbits"] for row in degrees],
        "rotation_action_checks": rotation_checks,
        "rotation_action_failures": failures,
        "spectral_law": (
            "on an orbit of size m, 2-R-R^-1 has one zero mode and reduced determinant m^2"),
        "finite_trace": (
            "the permutation representation and its action-groupoid algebra have a native finite positive trace"),
        "tube_guard": (
            "this is a dihedral action-groupoid tube shadow, not the tube algebra of a subfactor standard invariant"),
        "L2_torsion_status": {
            "rotation_determinants": "constructed degreewise",
            "chain_differential": "absent; the signed native-cap candidate has d^2 nonzero",
            "verdict": "no L2 torsion invariant yet",
        },
        "constructed_ports": ["FussDihedralTubeShadow", "RotationTraceSpectrum",
                              "DegreewiseReducedDeterminant"],
        "authority": "exact finite action, orbit-stabilizer, and cycle determinant theorem",
        "automatic_promotions": 0,
    })
    checks = {
        "five_degrees": len(degrees) == 5,
        "orbit_profile_exact": result["orbit_count_profile"] == [1, 2, 4, 10, 31],
        "zero_mass_profile_exact": result["zero_mass_profile"] == [Fraction(1), Fraction(2, 3),
            Fraction(1, 3), Fraction(2, 11), Fraction(31, 273)],
        "all_orbit_stabilizer_checks": all(row["orbit_stabilizer_checks"] == row["orbits"] for row in degrees),
        "cyclic_action_exact": rotation_checks > 3000 and not failures,
        "tube_not_overclaimed": "not the tube algebra" in result["tube_guard"],
        "torsion_not_overclaimed": result["L2_torsion_status"]["verdict"].startswith("no "),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-Fuss-tube-L2-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-tube-l2.json", result)
        write_json(ROOT / "theory221-tube-l2-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "orbits": result["orbit_count_profile"],
                      "zero_mass": result["zero_mass_profile"]}, indent=2, default=str))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
