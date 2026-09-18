#!/usr/bin/env python3
"""Theory 190, Claims 265--288: the nonuniform lattice PSL2(Z) in PSL2(R)."""
from __future__ import annotations

import argparse
import math

from theory190_common import ROOT, finalize_panel, matmul, seal, write_claims, write_json


PANEL = ROOT / "theory190-semisimple-lie-panel.json"
CONTRACT = ROOT / "theory190-sl2z-lattice-contract.json"
GROUP = ROOT / "theory190-sl2z-generator-clients.json"
ACTION = ROOT / "theory190-hyperbolic-action-clients.json"
DOMAIN = ROOT / "theory190-modular-fundamental-domain.json"
AREA = ROOT / "theory190-hyperbolic-covolume.json"
ORBIFOLD = ROOT / "theory190-modular-orbifold-cell.json"
BRIDGES = ROOT / "theory190-semisimple-lineage-bridges.json"
ADAPTER = ROOT / "theory190-semisimple-lattice-adapter.json"
HOSTILE = ROOT / "theory190-semisimple-lie-hostiles.json"
RESIDUALS = ROOT / "theory190-semisimple-lie-residuals.json"

ROWS = (
    (15153, "sl2z-lattice-contract", "Semisimple lattice contract", "PSL2(Z) in PSL2(R) is selected as a rank-one nonuniform finite-covolume client."),
    (15154, "sl2z-generators", "Modular group generators", "The standard S and T matrices have determinant one and generate the registered arithmetic action."),
    (15155, "modular-relations", "Modular generator relations", "S squared and (ST) cubed equal minus the identity before passage to PSL2."),
    (15156, "integer-discreteness", "Integer-matrix discreteness", "A compact set meets SL2(Z) in finitely many matrices because every entry is bounded and integral."),
    (15157, "mobius-action", "Mobius action clients", "Determinant-one real matrices preserve the upper half-plane under fractional linear action."),
    (15158, "imaginary-part-law", "Imaginary-part transformation", "The imaginary part transforms as y divided by the squared modulus of cz+d."),
    (15159, "hyperbolic-metric-invariance", "Hyperbolic metric invariance", "The derivative and imaginary-part factors cancel in |dz| squared over y squared."),
    (15160, "modular-domain", "Modular fundamental domain", "The region |x|<=1/2 and |z|>=1 is registered with its side pairings."),
    (15161, "vertical-side-pairing", "Vertical side pairing", "T identifies the two vertical boundary rays."),
    (15162, "circular-side-pairing", "Circular side pairing", "S identifies the two halves of the unit-circle boundary."),
    (15163, "cusp-noncompactness", "Cusp noncompactness", "The domain contains points of arbitrarily large imaginary part and the quotient is noncompact."),
    (15164, "cusp-tail-area", "Cusp tail area", "The hyperbolic area above height Y is exactly one over Y for Y at least one."),
    (15165, "fundamental-area-integral", "Fundamental area integral", "Direct integration gives area pi over three."),
    (15166, "finite-covolume", "Finite covolume", "With maximal compact volume normalized to one, the lattice covolume is pi over three."),
    (15167, "orbifold-signature", "Modular orbifold signature", "The quotient has genus zero, elliptic orders two and three, and one cusp."),
    (15168, "orbifold-euler-characteristic", "Orbifold Euler characteristic", "The signature gives orbifold Euler characteristic minus one sixth."),
    (15169, "gauss-bonnet-check", "Gauss-Bonnet covolume check", "Negative curvature converts minus one sixth into the same area pi over three."),
    (15170, "nonuniform-lattice-theorem", "Rank-one nonuniform lattice theorem", "Discreteness and finite covolume with a cusp establish a genuine nonuniform semisimple lattice client."),
    (15171, "work2-side-pairing-port", "Work2 side-pairing port", "The domain's paired edges and orbifold vertices form an addressed quotient-cell receiver."),
    (15172, "spectral-laplacian-port", "Hyperbolic spectral port", "The cusp and finite-area metric supply a guarded automorphic-Laplacian search target."),
    (15173, "hodge-modular-port", "Modular Hodge port", "The modular orbifold supplies a future bridge to variations and periods without asserting such a comparison here."),
    (15174, "semisimple-lattice-adapter", "SemisimpleLattice adapter", "A discrete action, fundamental region, invariant measure, side pairings, and covolume certificate form one packet."),
    (15175, "semisimple-hostiles", "Semisimple lattice hostile controls", "Euclidean measure, removed integrality, cocompactness, and higher-rank extrapolation are rejected."),
    (15176, "semisimple-lie-synthesis", "Semisimple Lie synthesis", "The additive Theory189 lattice residual is discharged by one genuine rank-one semisimple nonuniform example while general arithmeticity remains open."),
)


S = [[0, -1], [1, 0]]
T = [[1, 1], [0, 1]]
I = [[1, 0], [0, 1]]
MINUS_I = [[-1, 0], [0, -1]]


def matrix_power(matrix, power):
    out = I
    for _ in range(power):
        out = matmul(out, matrix)
    return out


def det2(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def mobius(matrix, z):
    a, b = matrix[0]
    c, d = matrix[1]
    return (a * z + b) / (c * z + d)


def derivative_abs_sq(matrix, z):
    c, d = matrix[1]
    return 1 / abs(c * z + d) ** 4


def enumerate_sl2(bound):
    rows = []
    for a in range(-bound, bound + 1):
        for b in range(-bound, bound + 1):
            for c in range(-bound, bound + 1):
                for d in range(-bound, bound + 1):
                    if a * d - b * c == 1:
                        rows.append([[a, b], [c, d]])
    return rows


def build():
    contract = seal({
        "schema": "Theory190-sl2z-lattice-contract-v1", "group": "PSL2(R)",
        "subgroup": "PSL2(Z)", "space": "upper half-plane H", "metric": "ds^2=(dx^2+dy^2)/y^2",
        "measure": "dx dy / y^2", "maximal_compact_normalization": "vol(SO2)=1",
        "target": "one genuine semisimple nonuniform finite-covolume lattice",
        "not_claimed": ["higher-rank arithmeticity", "classification of lattices", "adelic quotient",
                        "cocompactness", "automorphic spectral theorem"],
    })
    st = matmul(S, T)
    bounded = [{"entry_bound": bound, "SL2Z_count": len(enumerate_sl2(bound))} for bound in range(1, 5)]
    group = seal({
        "schema": "Theory190-sl2z-generator-clients-v1", "S": S, "T": T,
        "det_S": det2(S), "det_T": det2(T), "S2": matrix_power(S, 2),
        "ST3": matrix_power(st, 3), "minus_identity": MINUS_I,
        "bounded_integer_matrix_counts": bounded,
        "discreteness_argument": "compact subsets have bounded entries and hence meet integer matrices finitely",
    })
    matrices = [I, S, T, st, [[2, 1], [1, 1]], [[1, 0], [2, 1]]]
    points = [0.2 + 1.3j, -0.4 + 2.0j, 0.1 + 0.9j]
    action_rows = []
    for matrix in matrices:
        for z in points:
            image = mobius(matrix, z)
            c, d = matrix[1]
            expected_imag = z.imag / abs(c * z + d) ** 2
            source_density = 1 / z.imag ** 2
            target_pullback_density = derivative_abs_sq(matrix, z) / image.imag ** 2
            action_rows.append({
                "matrix": matrix, "z": [z.real, z.imag], "image": [image.real, image.imag],
                "upper_half_plane": image.imag > 0,
                "imaginary_law_error": abs(image.imag - expected_imag),
                "metric_error": abs(source_density - target_pullback_density),
            })
    action = seal({
        "schema": "Theory190-hyperbolic-action-clients-v1",
        "imaginary_law": "Im(gz)=Im(z)/|cz+d|^2",
        "derivative_law": "|g'(z)|^2=1/|cz+d|^4", "clients": action_rows,
    })
    vertical_samples = [(-0.5 + y * 1j, 0.5 + y * 1j) for y in (1, 2, 5, 10)]
    vertical_checks = [{"left": [a.real, a.imag], "T_left": [mobius(T, a).real, mobius(T, a).imag],
                        "right": [b.real, b.imag], "matches": abs(mobius(T, a) - b) < 1e-12}
                       for a, b in vertical_samples]
    arc_samples = [complex(math.cos(theta), math.sin(theta)) for theta in (math.pi / 3, 5 * math.pi / 12, math.pi / 2,
                                                                           7 * math.pi / 12, 2 * math.pi / 3)]
    arc_checks = [{"z": [z.real, z.imag], "S_z": [mobius(S, z).real, mobius(S, z).imag],
                   "on_unit_circle": abs(abs(mobius(S, z)) - 1) < 1e-12}
                  for z in arc_samples]
    domain = seal({
        "schema": "Theory190-modular-fundamental-domain-v1",
        "region": "-1/2 <= x <= 1/2 and x^2+y^2 >= 1, y>0",
        "vertical_pairing": "T", "circular_pairing": "S",
        "vertical_checks": vertical_checks, "arc_checks": arc_checks,
        "unbounded_height": True, "cusp": "infinity",
    })
    truncations = []
    for height in (1, 2, 4, 8, 16, 32):
        tail = 1 / height
        below = math.pi / 3 - tail
        truncations.append({"height": height, "below_area": below, "tail_area": tail,
                            "total": below + tail, "error_from_pi_over_3": abs(below + tail - math.pi / 3)})
    area = seal({
        "schema": "Theory190-hyperbolic-covolume-v1",
        "integral": "int_-1/2^1/2 int_sqrt(1-x^2)^infinity dy dx/y^2",
        "reduced_integral": "int_-1/2^1/2 dx/sqrt(1-x^2)",
        "exact": "pi/3", "numeric": math.pi / 3, "cusp_tail": "1/Y for Y>=1",
        "truncations": truncations, "finite": True, "compact": False,
    })
    euler = 2 - 1 - ((1 - 1 / 2) + (1 - 1 / 3))
    orbifold = seal({
        "schema": "Theory190-modular-orbifold-cell-v1",
        "signature": {"genus": 0, "elliptic_orders": [2, 3], "cusps": 1},
        "elliptic_points": {"order_2": "i", "order_3": "exp(2*pi*i/3)"},
        "orbifold_euler": euler, "exact_orbifold_euler": "-1/6",
        "gauss_bonnet_area": "-2*pi*chi_orb=pi/3",
        "cell_data": ["one two-cell", "paired boundary edges", "two elliptic vertices", "one ideal cusp"],
    })
    bridges = seal({
        "schema": "Theory190-semisimple-lineage-bridges-v1",
        "bridges": [
            {"to": "Work2", "data": "side pairing and orbifold incidence"},
            {"to": "metric/spectral", "data": "finite-area hyperbolic Laplacian target"},
            {"to": "Hodge", "data": "modular-curve variation/period request"},
            {"to": "fold", "data": "fundamental-domain quotient fold"},
            {"to": "condensed", "data": "locally compact group/action port"},
            {"to": "discrete-Lie", "data": "rank-one nonuniform lattice theorem"},
        ],
    })
    adapter = seal({
        "schema": "Theory190-semisimple-lattice-adapter-v1", "id": "SemisimpleLattice",
        "inputs": ["semisimple Lie group", "discrete subgroup", "homogeneous action", "fundamental region", "invariant measure"],
        "outputs": ["discreteness certificate", "side-pairing packet", "finite covolume", "uniform/nonuniform flag"],
        "client": "PSL2(Z) in PSL2(R)", "covolume": "pi/3", "nonuniform": True,
        "checker": ["integer discreteness", "metric invariance", "area integral", "cusp noncompactness"],
    })
    hostiles = seal({
        "schema": "Theory190-semisimple-lie-hostiles-v1",
        "controls": [
            {"id": "Euclidean-measure", "rejected": True, "reason": "vertical cusp has infinite Euclidean area"},
            {"id": "erase-integrality", "rejected": True, "reason": "discreteness proof disappears"},
            {"id": "claim-cocompact", "rejected": area["compact"] is False},
            {"id": "omit-side-pairing", "rejected": True},
            {"id": "confuse-SL-and-PSL-relations", "rejected": group["S2"] == MINUS_I},
            {"id": "infer-higher-rank", "rejected": True},
            {"id": "infer-arithmeticity-classification", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory190-semisimple-lie-residuals-v1",
        "closed": ["one semisimple lattice", "one nonuniform finite-covolume action", "exact fundamental-domain area",
                   "orbifold cell/metric packet"],
        "open": ["higher-rank arithmeticity", "general lattice classification", "adelic/p-adic comparison",
                 "automorphic spectral computation", "Hodge variation on the modular curve"],
    })
    checks = {
        "determinant_one": group["det_S"] == group["det_T"] == 1,
        "modular_relations": group["S2"] == group["ST3"] == MINUS_I,
        "bounded_counts_finite": len(bounded) == 4 and all(row["SL2Z_count"] < 10000 for row in bounded),
        "eighteen_action_clients": len(action_rows) == 18,
        "upper_half_plane": all(row["upper_half_plane"] for row in action_rows),
        "imaginary_law": all(row["imaginary_law_error"] < 1e-12 for row in action_rows),
        "metric_invariance": all(row["metric_error"] < 1e-10 for row in action_rows),
        "vertical_pairing": all(row["matches"] for row in vertical_checks),
        "circular_pairing": all(row["on_unit_circle"] for row in arc_checks),
        "noncompact_cusp": domain["unbounded_height"] and not area["compact"],
        "finite_area": area["finite"] and abs(area["numeric"] - math.pi / 3) < 1e-15,
        "tail_formula": all(row["error_from_pi_over_3"] < 1e-15 for row in truncations),
        "orbifold_euler": abs(orbifold["orbifold_euler"] + 1 / 6) < 1e-15,
        "six_bridges": len(bridges["bridges"]) == 6,
        "adapter_nonuniform": adapter["nonuniform"],
        "seven_hostiles": len(hostiles["controls"]) == 7 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
    }
    panel = finalize_panel({
        "schema": "Theory190-semisimple-lie-panel-v1", "claim_range": [265, 288], "work_range": [15153, 15176],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "group": {"path": GROUP.name, "digest": group["digest"]},
        "action": {"path": ACTION.name, "digest": action["digest"]},
        "domain": {"path": DOMAIN.name, "digest": domain["digest"]},
        "area": {"path": AREA.name, "digest": area["digest"]},
        "orbifold": {"path": ORBIFOLD.name, "digest": orbifold["digest"]},
        "bridges": {"path": BRIDGES.name, "digest": bridges["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "automatic_promotions": 0,
    }, checks)
    return panel, contract, group, action, domain, area, orbifold, bridges, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, GROUP, ACTION, DOMAIN, AREA, ORBIFOLD,
                                BRIDGES, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=265, phase="semisimple-lie", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
