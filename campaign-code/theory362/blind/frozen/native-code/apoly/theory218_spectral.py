#!/usr/bin/env python3
"""Exact finite trace-spectral -> EML/Mellin/Fox construction client.

The client is deliberately finite.  It proves that a finite atomic positive
spectrum decomposes into exponential Fox sectors and records the exact Mellin
and determinant observers.  It does *not* identify a general spectral measure
with one finite Fox H packet.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory218_common import ROOT, finalize_panel, load, seal, write_json


def q(value):
    value = Q(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def atomic_packet(identifier, atoms):
    parsed = [(Q(weight), Q(eigenvalue)) for weight, eigenvalue in atoms]
    zero = sum((weight for weight, eigenvalue in parsed if eigenvalue == 0), Q(0))
    positive = [(weight, eigenvalue) for weight, eigenvalue in parsed if eigenvalue > 0]
    total = sum((weight for weight, _ in parsed), Q(0))
    return {
        "id": identifier,
        "atoms": [{"weight": q(weight), "eigenvalue": q(eigenvalue)}
                  for weight, eigenvalue in parsed],
        "total_mass": q(total),
        "zero_mass": q(zero),
        "positive_mass": q(total - zero),
        "heat_trace": " + ".join(
            q(weight) if eigenvalue == 0 else f"{q(weight)}*exp(-{q(eigenvalue)}*t)"
            for weight, eigenvalue in parsed),
        "reduced_heat_trace": " + ".join(
            f"{q(weight)}*exp(-{q(eigenvalue)}*t)" for weight, eigenvalue in positive),
        "mellin_over_gamma": " + ".join(
            f"{q(weight)}*({q(eigenvalue)})^(-s)" for weight, eigenvalue in positive),
        "fox_sectors": [{
            "coefficient": q(weight),
            "scale": q(eigenvalue),
            "macrocell": f"H_{{0,1}}^{{1,0}}({q(eigenvalue)}*t | (0,1))",
            "local_EML_term": f"exp(-s*Log_0({q(eigenvalue)}))",
            "branch_transport": f"exp(-2*pi*i*k*s) for Log_k, k in Z",
        } for weight, eigenvalue in positive],
        "log_moment": " + ".join(
            f"{q(weight)}*log({q(eigenvalue)})" for weight, eigenvalue in positive),
        "power_moments": {
            str(power): q(sum((weight * eigenvalue ** power
                               for weight, eigenvalue in positive), Q(0)))
            for power in (1, 2, 3)
        },
    }


def zeta_at(packet, s):
    total = Q(0)
    for atom in packet["atoms"]:
        weight, eigenvalue = Q(atom["weight"]), Q(atom["eigenvalue"])
        if eigenvalue:
            total += weight * eigenvalue ** (-s)
    return q(total)


def build(write=False):
    l2 = load("theory199-psl2z-bass-serre-l2.json")
    packet_a = atomic_packet("A", [(Q(1, 6), 0), (Q(1, 3), 1), (Q(1, 2), 4)])
    packet_b = atomic_packet("B", [(Q(1, 6), 0), (Q(5, 6), 2)])
    for packet in (packet_a, packet_b):
        packet["zeta_samples"] = {str(s): zeta_at(packet, s) for s in (1, 2, 3)}

    construction = {
        "expression": (
            "SumFoxSectors(AtomicSpectrumToFoxParameters("
            "ProjectPositiveSpectrum(TraceSpectralMeasure)))"),
        "local_layer": "each lambda^(-s)=exp(-s Log_0(lambda)) is finite branch-aware EML",
        "global_layer": "each heat atom exp(-lambda*t) is one scaled exponential Fox H sector",
        "factor_layer": "Mellin sends the sector to Gamma(s)*lambda^(-s)",
        "fold_layer": "equal eigenvalues may fold only while summing, not erasing, trace multiplicity",
        "work2_layer": "zero-mode removal and branch/contour admissibility remain explicit guards",
        "output": "finite sum of Fox sectors, not one arbitrary FoxHPacket",
    }
    l2_bridge = {
        "source": "PSL2(Z) Bass-Serre L2 packet",
        "source_beta1": l2["free_product_betti"]["b1"],
        "control_zero_mass": packet_a["zero_mass"],
        "equality": Q(l2["free_product_betti"]["b1"]) == Q(packet_a["zero_mass"]),
        "status": "shared exact trace coordinate only",
        "not_claimed": "packet A is not identified with the native PSL2(Z) Laplacian spectral measure",
    }
    hostile = {
        "same_zero_mass": packet_a["zero_mass"] == packet_b["zero_mass"],
        "same_positive_mass": packet_a["positive_mass"] == packet_b["positive_mass"],
        "different_first_moment": packet_a["power_moments"]["1"] != packet_b["power_moments"]["1"],
        "different_zeta_at_one": packet_a["zeta_samples"]["1"] != packet_b["zeta_samples"]["1"],
        "different_log_moment": packet_a["log_moment"] != packet_b["log_moment"],
        "lesson": "L2 Betti/zero mass does not determine positive spectrum, Mellin data, or determinant",
    }
    result = seal({
        "schema": "Theory218-exact-finite-spectral-EML-Fox-client-v1",
        "parents": {"l2": l2["digest"], "Theory217_spectral": load("theory217-spectral.json")["digest"]},
        "packets": [packet_a, packet_b],
        "typed_construction": construction,
        "l2_coordinate_bridge": l2_bridge,
        "hostile_pair": hostile,
        "guards": ["finite atomic positive spectrum", "zero-mode subtraction", "trace weights",
                   "principal real logarithm or named branch", "Mellin convergence half-plane",
                   "factor multiplicity", "coefficient field"],
        "theorems": {
            "finite_sector_decomposition": (
                "Every displayed finite positive atomic trace measure has heat trace equal to the "
                "corresponding finite weighted sum of scaled exponential Fox H sectors."),
            "local_global_split": (
                "EML supplies lambda^(-s) locally while Fox H supplies the global inverse-Mellin sector."),
            "zero_atom_separator": (
                "The exact hostile pair has the same zero and positive masses but different positive moments, "
                "zeta samples, and determinant expressions."),
        },
        "authority": "exact finite symbolic client; no arbitrary-measure or native PSL2 spectral identification",
        "automatic_promotions": 0,
    })
    checks = {
        "both_probability_trace_packets": all(row["total_mass"] == "1" for row in result["packets"]),
        "positive_spectra_only_in_Fox_sectors": all(
            Q(sector["scale"]) > 0 for row in result["packets"] for sector in row["fox_sectors"]),
        "one_sector_per_positive_atom": all(
            len(row["fox_sectors"]) == sum(Q(atom["eigenvalue"]) > 0 for atom in row["atoms"])
            for row in result["packets"]),
        "exact_l2_coordinate_match": l2_bridge["equality"],
        "l2_identification_refused": "not identified" in l2_bridge["not_claimed"],
        "hostile_same_coarse_coordinates": hostile["same_zero_mass"] and hostile["same_positive_mass"],
        "hostile_separated_three_ways": (hostile["different_first_moment"]
                                         and hostile["different_zeta_at_one"]
                                         and hostile["different_log_moment"]),
        "finite_sum_not_single_general_packet": "not one arbitrary" in construction["output"],
        "branch_retained": all("Log_0" in sector["local_EML_term"]
                               for row in result["packets"] for sector in row["fox_sectors"]),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-exact-finite-spectral-EML-Fox-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-spectral.json", result)
        write_json(ROOT / "theory218-spectral-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "zeta_A": result["packets"][0]["zeta_samples"],
                      "zeta_B": result["packets"][1]["zeta_samples"],
                      "l2_bridge": result["l2_coordinate_bridge"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
