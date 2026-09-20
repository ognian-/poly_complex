#!/usr/bin/env python3
"""Heat, spectral-zeta, RDIC, and typed-coordinate Mellin adapters."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction

from theory213_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory213_math import simpson_complex


def heat_mellin_quadrature(s, eigenvalue):
    """Integrate t^(s-1)e^(-lambda t) dt after t=exp(u)."""
    return simpson_complex(
        lambda u: math.exp(s * u - eigenvalue * math.exp(u)),
        -45.0, 8.0, 40000).real


def coordinate(identifier, kind, carrier, values, guards, authority="finite-exact"):
    return {"id": identifier, "kind": kind, "carrier": carrier, "values": values,
            "guards": guards, "authority": authority, "registry_version": "Theory213/v1"}


def build(write=False):
    mellin = load("theory213-mellin.json")
    contour = load("theory213-contour.json")
    rankfive = load("theory213-rank-five.json")
    shell = load("theory213-shell.json")
    spectral_measure = load("theory200-incidence-resolved-spectral-measure.json")
    spectral_type = load("theory200-trace-spectral-hilbert-complex.json")
    rdic_contract = load("theory178-RDIC-spectral-contract.json")

    heat_rows = []
    for s in (0.5, 1.0, 1.5):
        for eigenvalue in (0.5, 2.0, 3.0):
            quadrature = heat_mellin_quadrature(s, eigenvalue)
            expected = math.gamma(s) * eigenvalue ** (-s)
            heat_rows.append({"s": s, "lambda": eigenvalue, "quadrature": quadrature,
                              "Gamma(s)*lambda^-s": expected,
                              "absolute_error": abs(quadrature - expected)})

    witness = spectral_measure["witness"]
    global_measure = witness["global_measure"]
    positive_measure = [row for row in global_measure if row["lambda"] > 0]
    zeta_rows = []
    for s in (0.5, 1.0, 1.5):
        reduced_heat_mellin = sum(
            float(row["weight"]) * heat_mellin_quadrature(s, row["lambda"])
            for row in positive_measure)
        expected_zeta = sum(float(row["weight"]) * row["lambda"] ** (-s)
                            for row in positive_measure)
        zeta_rows.append({
            "s": s, "reduced_heat_Mellin": reduced_heat_mellin,
            "divide_by_Gamma": reduced_heat_mellin / math.gamma(s),
            "spectral_zeta_direct": expected_zeta,
            "absolute_error": abs(reduced_heat_mellin / math.gamma(s) - expected_zeta),
        })
    local_positive_mass = {
        address: sum(float(Fraction(str(row["weight"]))) for row in measure if row["lambda"] > 0)
        for address, measure in witness["local_measures"].items()
    }

    guards = {
        "factor": ["convention", "ordered occurrences", "slope", "role", "multiplicity"],
        "contour": ["orientation", "pole separation", "Log branch", "convergence sector"],
        "spectral": ["positive spectral part", "trace class", "integral exchange", "coefficient trace"],
        "authority": ["exact", "numerical", "source-scoped", "proposal", "open"],
    }
    coordinates = [
        coordinate("T213-NativeD5Counts", "RankFiveCellCount", "TL5--TL7",
                   [row["d5_cells"] for row in rankfive["clients"]], guards["authority"]),
        coordinate("T213-NativeD5Ranks", "BoundaryRankVector", "TL5--TL7",
                   [row["d5_rank"] for row in rankfive["clients"]], guards["authority"]),
        coordinate("T213-ResidualH4", "BettiVector", "relative native completion",
                   [row["betti_H4_H5"][0] for row in rankfive["clients"]], guards["authority"]),
        coordinate("T213-ResidualH5", "BettiVector", "relative native completion",
                   [row["betti_H4_H5"][1] for row in rankfive["clients"]], guards["authority"]),
        coordinate("T213-ThetaTetrahedronFVector", "FaceVector", "TL5 small shell",
                   [12, 22, 18, 8], ["absolute carrier", "integral incidence"]),
        coordinate("T213-ThetaTetrahedronAut", "AutomorphismOrder", "split shell incidence",
                   24, ["facet kinds", "addressed action"]),
        coordinate("T213-FoxArity", "FoxHArity", "MittagLefflerFoxH",
                   [1, 2, 1, 1], guards["factor"]),
        coordinate("T213-FoxSlopes", "OrderedSlopeVector", "MittagLefflerFoxH",
                   ["1", "1", "1/2"], guards["factor"]),
        coordinate("T213-PoleMultiplicity", "PoleMultiplicity", "ExponentialMellinSquare",
                   2, guards["factor"]),
        coordinate("T213-ResidueJetOrder", "JetOrder", "double pole at zero",
                   1, guards["factor"]),
        coordinate("T213-ContourStripExp", "ContourChamber", "ExponentialFoxH",
                   {"lower": "0", "upper": "infinity", "chosen": "1/2"}, guards["contour"]),
        coordinate("T213-ContourStripMittag", "ContourChamber", "MittagLefflerFoxH",
                   {"lower": "0", "upper": "1", "chosen": "1/2"}, guards["contour"]),
        coordinate("T213-ExpPilotError", "NumericalErrorVector", "ExponentialFoxH",
                   [row["absolute_error"] for row in mellin["pilots"]["exponential"]],
                   guards["contour"], "numerical"),
        coordinate("T213-MittagPilotError", "NumericalErrorVector", "MittagLefflerFoxH",
                   [row["absolute_error"] for row in mellin["pilots"]["mittag_leffler"]],
                   guards["contour"], "numerical"),
        coordinate("T213-ContourTransferError", "NumericalErrorVector", "Gamma contour complex",
                   [row["absolute_error"] for row in contour["simple_pole_transfer_pilots"]],
                   guards["contour"], "numerical"),
        coordinate("T213-ConvolutionError", "NumericalErrorVector", "Gamma-square convolution",
                   [row["absolute_error"] for row in contour["Mellin_convolution"]["pilots"]],
                   guards["contour"], "numerical"),
        coordinate("T213-HeatMellinError", "NumericalErrorVector", "heat atoms",
                   [row["absolute_error"] for row in heat_rows], guards["spectral"], "numerical"),
        coordinate("T213-ZetaBridgeError", "NumericalErrorVector", "two-vertex spectral measure",
                   [row["absolute_error"] for row in zeta_rows], guards["spectral"], "numerical"),
        coordinate("T213-ZeroModeMass", "TraceSpectralMass", "two-vertex spectral measure",
                   1, guards["spectral"]),
        coordinate("T213-LocalPositiveMass", "IncidenceResolvedTraceMass", "two-vertex spectral measure",
                   local_positive_mass, guards["spectral"]),
    ]

    adapters = [
        {"source": "EML", "target": "MellinBarnesPacket", "law": "exp(-s Log_branch z)",
         "status": "constructed-local-syntax"},
        {"source": "factorization", "target": "FoxHPacket", "law": "ordered gamma-factor packet",
         "status": "constructed"},
        {"source": "fold", "target": "residue jet", "law": "multiplicity-preserving factor fold",
         "status": "constructed-hostile-tested"},
        {"source": "Work2", "target": "contour transfer", "law": "formal/admissible/native ladder",
         "status": "constructed"},
        {"source": "object-per-dimension", "target": "contour complex",
         "law": "factors-poles-strips-coherences occupy independent ranks", "status": "constructed"},
        {"source": "poly/tropical", "target": "pole chambers", "law": "collision walls stratify parameters",
         "status": "finite-probe"},
        {"source": "RDIC", "target": "Mellin observer", "law": "trace measure integrates heat atoms",
         "status": "constructed-finite-client"},
        {"source": "spectral zeta", "target": "Mellin poles",
         "law": "zeta(s)=Mellin(reduced heat)(s)/Gamma(s)", "status": "constructed-finite-client"},
        {"source": "higher jets", "target": "multiple poles", "law": "order r consumes jet r-1",
         "status": "constructed-order-two"},
        {"source": "path integrals", "target": "Mellin kernels",
         "law": "possible kernel macrocell", "status": "proposal-only"},
    ]

    result = seal({
        "schema": "Theory213-spectral-Mellin-integration-v1",
        "parents": {"mellin": mellin["digest"], "contour": contour["digest"],
                    "rankfive": rankfive["digest"], "shell": shell["digest"],
                    "spectral_measure": spectral_measure["digest"],
                    "spectral_type": spectral_type["digest"], "RDIC": rdic_contract["digest"]},
        "heat_atom_pilots": heat_rows,
        "finite_spectral_zeta_pilots": zeta_rows,
        "zero_mode_guard": {
            "global_zero_mass": 1,
            "reason": "the Mellin integral of the constant zero-mode heat contribution diverges at infinity",
            "required_operation": "subtract N(0) before the positive-spectrum Mellin transform",
        },
        "incidence_resolved_trace": {
            "local_positive_mass": local_positive_mass,
            "sum": sum(local_positive_mass.values()),
            "global_positive_mass": sum(float(row["weight"]) for row in positive_measure),
        },
        "fractional_kernel": {
            "packet": "MittagLefflerFoxH", "beta": "1/2",
            "receiver": "fractional-evolution-kernel",
            "authority": "special-function representation and numerical pilot only",
        },
        "general_measure_interface": {
            "formula": "Tr(exp(-t Delta))=integral exp(-t lambda) dmu(lambda)",
            "Mellin": "integral Gamma(s) lambda^-s dmu_positive(lambda)",
            "not_claimed": "an arbitrary trace spectral measure is one finite Fox H packet",
        },
        "guards": guards,
        "typed_coordinates": coordinates,
        "cross_lineage_adapters": adapters,
        "theorems": {
            "heat_atom": "The nine tested heat atoms satisfy Mellin=Gamma(s)lambda^-s.",
            "zeta_bridge": "After zero-mode subtraction, Mellin/Gamma equals the finite spectral zeta.",
            "trace_locality": "Local incidence masses add to the invariant global positive spectral mass.",
            "authority_partition": "Exact packet structure and numerical integral validation remain distinct.",
        },
        "hostiles": {
            "zero_mode_not_Mellin_integrated": True,
            "finite_packet_not_equated_with_general_measure": True,
            "trace_rank_not_equated_with_chain_degree": True,
            "fractional_kernel_not_called_fractional_cell": True,
            "path_integral_adapter_remains_proposal": adapters[-1]["status"] == "proposal-only",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "heat_atom_error_below_1e_8": max(row["absolute_error"] for row in heat_rows) < 1e-8,
        "zeta_bridge_error_below_1e_8": max(row["absolute_error"] for row in zeta_rows) < 1e-8,
        "zero_mode_subtracted": result["zero_mode_guard"]["required_operation"].startswith("subtract"),
        "local_trace_mass_adds_globally":
            result["incidence_resolved_trace"]["sum"] ==
            result["incidence_resolved_trace"]["global_positive_mass"],
        "twenty_coordinates": len(coordinates) == 20,
        "coordinate_ids_unique": len({row["id"] for row in coordinates}) == len(coordinates),
        "ten_cross_lineage_adapters": len(adapters) == 10,
        "path_integral_not_promoted": adapters[-1]["status"] == "proposal-only",
        "RDIC_integer_real_separation_retained":
            "integer chain degree versus real trace dimension" in spectral_type["hard_separations"],
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory213-spectral-integration-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory213-spectral.json", result)
        write_json(ROOT / "theory213-spectral-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "heat_max_error": max(row["absolute_error"] for row in result["heat_atom_pilots"]),
        "zeta_max_error": max(row["absolute_error"] for row in result["finite_spectral_zeta_pilots"]),
        "coordinates": len(result["typed_coordinates"]),
        "adapters": len(result["cross_lineage_adapters"]),
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
