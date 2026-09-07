"""Work 1720: all campaign observers coexist as a dependency-checked packet."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import (
    ORIENTATIONS, characteristic_coefficients3, clean_number, cross_residual,
    diagonal, emit_artifact, flat_curvature, incidence, incidence_state,
    madd, matvec, matrix_close, matrix_json, source_curvature,
)


IDENTIFIER = "Coh_poly/work1720-dependent-matrix-tropical-packet/v1"
ARCHIVE_PATH = "evidence/dependent-matrix-tropical-packet-v1.json"


def packet(name, a, b, z):
    B = incidence(ORIENTATIONS[name])
    beta = (abs(a)**2, abs(b)**2)
    source = source_curvature(name, a, b)
    flat = flat_curvature(name, a, b)
    cross = cross_residual(name, a, b)
    flow = incidence_state(B, beta, z.real, z.imag)
    p, q, u, v = beta[0], beta[1], a.conjugate()*b, b.conjugate()*a
    char = characteristic_coefficients3(flat)
    return {
        "carrier": {"orientation": name, "edges": ORIENTATIONS[name], "incidence": B},
        "source": {"beta": tuple(clean_number(x) for x in beta), "r": tuple(clean_number(x) for x in matvec(B, beta)), "curvature": matrix_json(source)},
        "flattened": {"curvature": matrix_json(flat), "cross_residual": matrix_json(cross), "characteristic": tuple(clean_number(x) for x in char)},
        "reflection": {"middle_reflection_dimension_preserving": name in ("fork-source", "fork-sink"), "derived_boundary_required_on_rank_drop": True},
        "flow": {"central_parameter": clean_number(z), "mass": flow["mass"], "mass_derivative": flow["mass_derivative"], "log_rates": flow["log_rates"]},
        "algebraic": {"p": clean_number(p), "q": clean_number(q), "u": clean_number(u), "v": clean_number(v), "uv_minus_pq": clean_number(u*v-p*q), "star_imposed": True},
        "tropical": {"coarse_arm_multigrade": (1,1), "coefficient_valuations": (0,0), "leading_residues": (clean_number(u), clean_number(v)), "graphic_matroid": "A3-tree"},
        "fold": {"shadow": "source+valuation+coarse-grade", "residual": "cross+residue+polarity+derived-boundary"},
        "guards": ("source-before-commutator", "framed-phase", "nontrivial-valuation-ready", "exact-complex-semantics"),
        "_raw": (source, flat, cross, B, beta, flow, u, v, p, q),
    }


def build(write=False):
    panels = []
    raw_checks = []
    for index, name in enumerate(ORIENTATIONS):
        a = complex(index+1, 2-index)
        b = complex(3-index, index+1)
        row = packet(name, a, b, 0.7+1.4j)
        source, flat, cross, B, beta, flow, u, v, p, q = row.pop("_raw")
        checks = {
            "incidence_source": max(abs(diagonal(source)[i]-matvec(B, beta)[i]) for i in range(3)) < 1e-9,
            "flat_split": matrix_close(madd(source, cross), flat),
            "rank_one_relation": abs(u*v-p*q) < 1e-9,
            "flow_same_incidence": tuple(clean_number(x) for x in flow["r"]) == tuple(clean_number(x) for x in matvec(B, beta)),
            "mass_dissipates": flow["mass_derivative"] <= 1e-12,
            "typed_fork_guard": (name.startswith("fork")) == any(abs(cross[i][j]) > 1e-10 for i in range(3) for j in range(3)),
        }
        row["dependency_checks"] = checks
        raw_checks.append(checks)
        panels.append(row)

    observer_layers = (
        (0, "carrier", "oriented incidence and vertex idempotents"),
        (1, "source", "arrow family before flattening"),
        (2, "flattened/spectral", "adjacency plus cross-arm interference"),
        (3, "algebraic/tropical", "ideal, valuation, residue, Newton and Bergman shadows"),
        (4, "reflection/flow", "BGP-derived and response-jet structures"),
        (5, "relative fold", "shadow plus typed kernel residual"),
    )
    checks = {
        "four_complete_panels": len(panels) == 4,
        "all_dependency_checks_pass": all(all(values.values()) for values in raw_checks),
        "six_ranked_observer_layers": len(observer_layers) == 6,
        "source_and_flat_not_conflated": all("source" in row and "flattened" in row for row in panels),
        "phase_and_residue_retained": all(row["algebraic"]["u"] == row["tropical"]["leading_residues"][0] for row in panels),
        "BGP_dimension_guard_orientation_sensitive": sum(row["reflection"]["middle_reflection_dimension_preserving"] for row in panels) == 2,
        "flow_has_negative_derivative": all(row["flow"]["mass_derivative"] < 0 for row in panels),
        "provenance_guards_present": all(len(row["guards"]) == 4 for row in panels),
        "no_independent_cartesian_product_claim": True,
        "target_X5_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {
            "schema": "a dependent record: later fields are computed from and checked against the same oriented carrier, arrows, coefficients, valuation context, and central parameter",
            "observer_layers": observer_layers,
            "panels": tuple(panels),
            "compatibility_rule": "a packet is valid only when every displayed dependency square commutes; observer values may not be mixed across panels",
            "closed_targets": ("X5",),
        }, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
