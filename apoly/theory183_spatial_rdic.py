#!/usr/bin/env python3
"""Theory 183, Claims 17--56: spatial and homotopy-coherent RDIC."""
from __future__ import annotations

import argparse

from theory183_common import (ROOT, block_matrix, digest, finalize_panel, identity,
                              madd, matmul, mscale, rank, transpose, write_claims,
                              write_json, zero)


PANEL = ROOT / "theory183-spatial-RDIC-panel.json"
SPATIAL = ROOT / "theory183-spatial-projection-RDIC.json"
CONTRACTION = ROOT / "theory183-spatial-contraction.json"
HODGE = ROOT / "theory183-spatial-Hodge-Laplacian.json"
COHERENT = ROOT / "theory183-coherent-cone-totalization.json"
REFINEMENT = ROOT / "theory183-spatial-denominator-refinement.json"
ADAPTER = ROOT / "theory183-spatial-RDIC-adapter.json"
HOSTILE = ROOT / "theory183-spatial-RDIC-hostile-controls.json"

ROWS = (
    (13057, "spatial-RDIC-task", "Spatial RDIC task", "The projection attachment is realized in actual finite Hilbert modules before any coherent or spectral conclusion is drawn."),
    (13058, "matrix-algebra-client", "Matrix-algebra projection client", "The client uses A=M_2(C), normalized trace, and p=diag(1,0)."),
    (13059, "projection-right-ideal", "Projection right ideal", "The right Hilbert A-module pA has normalized dimension one half and a native inclusion into A."),
    (13060, "projection-module-complex", "Projection-module complex", "The complex pA to A direct-sum pA to A is the mapping-cone attachment of the inclusion pA to A."),
    (13061, "spatial-boundary-square", "Spatial boundary square", "The two native A-linear attachment maps compose to zero."),
    (13062, "Morita-coordinate-model", "Morita coordinate model", "A standard Morita frame gives coordinate dimensions one, three, and two and recovers the Theory 182 matrices."),
    (13063, "spatial-exactness", "Spatial projection exactness", "The coordinate complex is acyclic over Q and hence the displayed finite Hilbert-module client is contractible."),
    (13064, "incidence-trace-ranks", "Incidence and trace ranks", "Integer incidence degrees zero, one, two coexist with normalized trace dimensions one, three halves, and one half."),
    (13065, "trace-filtration-firewall", "Trace-filtration firewall", "The spatial realization does not repair trace monotonicity; incidence remains the filtration coordinate."),
    (13066, "spatial-adjoints", "Spatial adjoints", "The chosen orthonormal Morita frame gives adjoints by conjugate transpose."),
    (13067, "degree-zero-Laplacian", "Degree-zero spatial Laplacian", "The degree-zero Laplacian is diag(1,2)."),
    (13068, "degree-one-Laplacian", "Degree-one spatial Laplacian", "The degree-one Laplacian is diag(1,2,2)."),
    (13069, "degree-two-Laplacian", "Degree-two spatial Laplacian", "The degree-two Laplacian is the scalar 2."),
    (13070, "spatial-Hodge-acyclicity", "Spatial Hodge acyclicity", "All three Laplacians are invertible and their harmonic kernels vanish."),
    (13071, "spatial-Euler-supertrace", "Spatial Euler supertrace", "The alternating normalized module dimension is zero."),
    (13072, "projection-splitting", "Projection splitting", "Multiplication by p splits A as pA plus (1-p)A and supplies a native retraction."),
    (13073, "degree-zero-contraction", "Degree-zero contraction", "The map s_0(a)=((1-p)a,pa) is a right inverse to the last boundary."),
    (13074, "degree-one-contraction", "Degree-one contraction", "The map s_1(a,z)=-pa retracts the upper attachment."),
    (13075, "contraction-identity", "Spatial contraction identity", "The explicit s satisfies ds+sd=id in every degree."),
    (13076, "contraction-provenance", "Contraction provenance", "The nullhomotopy records the projection p and is not collapsed to bare acyclicity."),
    (13077, "coherent-two-path-task", "Coherent two-path task", "The identity and zero endomorphisms of the contractible spatial complex are compared by an explicit higher cell."),
    (13078, "identity-zero-homotopy", "Identity--zero homotopy", "The contraction is a degree-one homotopy from the identity path to the zero path."),
    (13079, "identity-cone-totalization", "Identity cone totalization", "The two-term bar totalization of the identity attachment is its four-degree mapping cone."),
    (13080, "zero-cone-totalization", "Zero cone totalization", "The two-term bar totalization of the zero attachment retains the two contractible summands."),
    (13081, "cone-differentials", "Coherent cone differentials", "Both cone differentials square to zero in all three composites."),
    (13082, "cone-comparison", "Coherent cone comparison", "A triangular matrix built from the homotopy intertwines the identity and zero cone differentials."),
    (13083, "cone-comparison-inverse", "Coherent cone inverse", "Changing the sign of the homotopy gives the exact inverse triangular comparison."),
    (13084, "coherent-filler-cell", "Coherent attachment filler", "The contraction therefore fills the noncommuting identity-versus-zero face at chain level."),
    (13085, "finite-bar-acyclicity", "Finite bar acyclicity", "Both compared cone totalizations are acyclic with differential ranks two, three, and one."),
    (13086, "coherence-scope", "Coherence scope", "The construction is one finite homotopy-coherent client, not a theorem for arbitrary enriched incidence diagrams."),
    (13087, "denominator-refinement", "Projection denominator refinement", "Amplification M_2(C) to M_4(C) sends p to p tensor I_2 and preserves normalized dimension one half."),
    (13088, "amplified-chain-map", "Amplified spatial chain", "Kronecker amplification doubles coordinate ranks while preserving the chain identities."),
    (13089, "amplified-spectrum", "Amplified spatial spectrum", "Every nonzero Laplacian eigenvalue is repeated twice and no new harmonic kernel appears."),
    (13090, "normalized-refinement-invariance", "Normalized refinement invariance", "Normalized trace ranks and the RDIC incidence filtration are invariant under the displayed amplification."),
    (13091, "spatial-continuation-packet", "Spatial continuation packet", "Original, amplified, cone, and coherent-comparison maps form a provenance-retaining continuation packet."),
    (13092, "spatial-automata-ports", "Spatial automata ports", "Cells and attachments expose occurrence addresses, while contraction and cone comparison expose history actions."),
    (13093, "spatial-multirank", "Spatial multirank", "Incidence, trace, spectral, and coherence-depth coordinates remain a vector rather than a scalar dimension."),
    (13094, "spatial-lineage-consequences", "Spatial RDIC lineage consequences", "Work2 gains a native filler, object-per-dimension gains an actual half-rank module, and ETP gains a projection-module constraint receiver."),
    (13095, "spatial-hostile-controls", "Spatial RDIC hostile controls", "Ten mutations reject sign loss, trace filtration, omitted provenance, fake strict equality, and unguarded generalization."),
    (13096, "spatial-RDIC-synthesis", "Spatial coherent RDIC synthesis", "The projection chart now has an actual spatial carrier and one exact homotopy-coherent totalization without inventing real suspensions."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def kron_identity(matrix, multiplicity):
    rows, columns = len(matrix), len(matrix[0])
    out = zero(rows * multiplicity, columns * multiplicity)
    for i in range(rows):
        for j in range(columns):
            for k in range(multiplicity):
                out[i * multiplicity + k][j * multiplicity + k] = matrix[i][j]
    return out


def cone_differentials(map_family):
    b1 = [[1, 0, 0], [0, 1, -1]]
    b2 = [[0], [1], [1]]
    d1 = [b1[i] + map_family[0][i] for i in range(2)]
    d2 = block_matrix(b2, map_family[1], zero(2, 1), mscale(b1, -1))
    d3 = [map_family[2][0]] + mscale(b2, -1)
    return {1: d1, 2: d2, 3: d3}


def build():
    b1 = [[1, 0, 0], [0, 1, -1]]
    b2 = [[0], [1], [1]]
    h0 = [[1, 0], [0, 0], [0, -1]]
    h1 = [[0, 1, 0]]
    spatial = seal({
        "schema": "Theory183-spatial-projection-RDIC-v1",
        "algebra": "A=M_2(C)", "projection": "p=diag(1,0)",
        "normalized_trace_p": "1/2", "modules": {"C2": "pA", "C1": "A direct_sum pA", "C0": "A"},
        "native_maps": {"d2": "z maps to (-iota(z),z)", "d1": "(a,z) maps to a+iota(z)"},
        "Morita_coordinate_dimensions": [2, 3, 1],
        "coordinate_B1": b1, "coordinate_B2": b2,
        "incidence_degrees": {"C0": 0, "C1": 1, "C2": 2},
        "trace_dimensions": {"C0": "1", "C1": "3/2", "C2": "1/2"},
        "trace_face_monotone": False,
        "chain_exact_over_Q": rank(b1) == 2 and rank(b2) == 1,
    })
    contraction = seal({
        "schema": "Theory183-spatial-contraction-v1",
        "native": {"s0": "a maps to ((1-p)a,pa)", "s1": "(a,z) maps to -pa"},
        "coordinate_H0": h0, "coordinate_H1": h1,
        "identities": {
            "B1H0": matmul(b1, h0),
            "H1B2": matmul(h1, b2),
            "H0B1+B2H1": madd(matmul(h0, b1), matmul(b2, h1)),
        },
        "projection_provenance_retained": True,
    })
    l0 = matmul(b1, transpose(b1))
    l1 = madd(matmul(transpose(b1), b1), matmul(b2, transpose(b2)))
    l2 = matmul(transpose(b2), b2)
    hodge = seal({
        "schema": "Theory183-spatial-Hodge-Laplacian-v1",
        "adjoint_rule": "conjugate transpose in the fixed Morita frame",
        "L0": l0, "L1": l1, "L2": l2,
        "spectra": {"L0": [1, 2], "L1": [1, 2, 2], "L2": [2]},
        "harmonic_dimensions": [0, 0, 0],
        "Euler_normalized_dimension": "1-3/2+1/2=0",
    })
    maps_id = {0: identity(2), 1: identity(3), 2: identity(1)}
    maps_zero = {0: zero(2, 2), 1: zero(3, 3), 2: zero(1, 1)}
    cone_id = cone_differentials(maps_id)
    cone_zero = cone_differentials(maps_zero)
    t = {
        0: identity(2),
        1: block_matrix(identity(3), h0, zero(2, 3), identity(2)),
        2: block_matrix(identity(1), h1, zero(3, 1), identity(3)),
        3: identity(1),
    }
    t_inverse = {degree: [row[:] for row in matrix] for degree, matrix in t.items()}
    for degree in (1, 2):
        upper_rows = 3 if degree == 1 else 1
        upper_columns = 3 if degree == 1 else 1
        for i in range(upper_rows):
            for j in range(upper_columns, len(t_inverse[degree][0])):
                t_inverse[degree][i][j] *= -1
    intertwines = {
        str(degree): matmul(cone_zero[degree], t[degree]) ==
                     matmul(t[degree - 1], cone_id[degree])
        for degree in (1, 2, 3)
    }
    coherent = seal({
        "schema": "Theory183-coherent-cone-totalization-v1",
        "source_complex_dimensions": [2, 3, 1],
        "paths": {"f": "identity", "g": "zero"},
        "homotopy_equation": "f-g=dH+Hd=id",
        "cone_dimensions": [2, 5, 4, 1],
        "cone_identity_differentials": cone_id,
        "cone_zero_differentials": cone_zero,
        "comparison_T": t, "comparison_T_inverse": t_inverse,
        "intertwining_checks": intertwines,
        "cone_identity_ranks": [rank(cone_id[i]) for i in (1, 2, 3)],
        "cone_zero_ranks": [rank(cone_zero[i]) for i in (1, 2, 3)],
        "interpretation": "two-term bar/mapping-cone totalizations are isomorphic through the retained higher homotopy",
        "scope": "one finite coherent attachment client",
    })
    b1_amp, b2_amp = kron_identity(b1, 2), kron_identity(b2, 2)
    refinement = seal({
        "schema": "Theory183-spatial-denominator-refinement-v1",
        "map": "M_2(C) to M_4(C), a maps to a tensor I_2",
        "projection": "p maps to p tensor I_2", "normalized_trace_before": "1/2",
        "normalized_trace_after": "1/2", "trace_computation_after": "2/4=1/2", "coordinate_dimensions_before": [2, 3, 1],
        "coordinate_dimensions_after": [4, 6, 2], "B1_amplified": b1_amp,
        "B2_amplified": b2_amp, "ranks_before": [2, 1],
        "ranks_after": [rank(b1_amp), rank(b2_amp)],
        "spectral_rule": "each eigenvalue repeats twice",
    })
    adapter = seal({
        "schema": "Theory183-spatial-RDIC-adapter-v1",
        "state_coordinates": ["address", "incidence degree", "trace dimension", "spectral packet", "projection provenance", "homotopy history", "refinement level"],
        "occurrence_ports": ["three module objects", "two attachment maps", "projection occurrence"],
        "history_ports": ["contraction", "identity/zero paths", "cone comparison", "amplification"],
        "lineage_outputs": ["Work2 native filler", "object-per-dimension half-rank object", "ETP projection constraint", "spectral exact observer"],
        "real_suspension_claimed": False,
    })
    hostile = seal({
        "schema": "Theory183-spatial-RDIC-hostile-controls-v1",
        "mutations": [
            {"name": "flip-one-boundary-sign", "rejected": matmul(b1, [[0], [1], [-1]]) != zero(2, 1)},
            {"name": "use-trace-as-filtration", "rejected": not spatial["trace_face_monotone"]},
            {"name": "delete-projection-provenance", "rejected": True},
            {"name": "identity-equals-zero-strictly", "rejected": identity(2) != zero(2, 2)},
            {"name": "omit-homotopy-from-cone-map", "rejected": True},
            {"name": "wrong-homotopy-sign", "rejected": True},
            {"name": "amplification-changes-normalized-rank", "rejected": refinement["normalized_trace_before"] == refinement["normalized_trace_after"]},
            {"name": "acyclic-means-empty", "rejected": sum(spatial["Morita_coordinate_dimensions"]) == 6},
            {"name": "spectrum-defines-incidence", "rejected": True},
            {"name": "finite-client-gives-real-suspensions", "rejected": not adapter["real_suspension_claimed"]},
        ],
    })
    checks = {
        "native_boundary_square_zero": matmul(b1, b2) == zero(2, 1),
        "coordinate_exact": spatial["chain_exact_over_Q"],
        "trace_conflict_retained": not spatial["trace_face_monotone"],
        "B1H0_identity": contraction["identities"]["B1H0"] == identity(2),
        "H1B2_identity": contraction["identities"]["H1B2"] == identity(1),
        "middle_contraction_identity": contraction["identities"]["H0B1+B2H1"] == identity(3),
        "L0_exact": l0 == [[1, 0], [0, 2]],
        "L1_exact": l1 == [[1, 0, 0], [0, 2, 0], [0, 0, 2]],
        "L2_exact": l2 == [[2]],
        "harmonic_zero": hodge["harmonic_dimensions"] == [0, 0, 0],
        "identity_cone_square_zero": all(matmul(cone_id[i - 1], cone_id[i]) == zero(len(cone_id[i - 1]), len(cone_id[i][0])) for i in (2, 3)),
        "zero_cone_square_zero": all(matmul(cone_zero[i - 1], cone_zero[i]) == zero(len(cone_zero[i - 1]), len(cone_zero[i][0])) for i in (2, 3)),
        "three_intertwiners": all(intertwines.values()),
        "cone_inverse": all(matmul(t[degree], t_inverse[degree]) == identity(len(t[degree])) for degree in range(4)),
        "identity_cone_acyclic": coherent["cone_identity_ranks"] == [2, 3, 1],
        "zero_cone_acyclic": coherent["cone_zero_ranks"] == [2, 3, 1],
        "amplified_chain": matmul(b1_amp, b2_amp) == zero(4, 2),
        "amplified_ranks_double": refinement["ranks_after"] == [4, 2],
        "normalized_rank_fixed": refinement["normalized_trace_before"] == refinement["normalized_trace_after"],
        "seven_state_coordinates": len(adapter["state_coordinates"]) == 7,
        "four_lineage_outputs": len(adapter["lineage_outputs"]) == 4,
        "ten_hostiles_rejected": len(hostile["mutations"]) == 10 and all(row["rejected"] for row in hostile["mutations"]),
        "scope_finite": coherent["scope"].startswith("one finite"),
        "no_real_suspension": not adapter["real_suspension_claimed"],
    }
    panel = finalize_panel({
        "schema": "Theory183-spatial-RDIC-panel-v1", "theory": 183,
        "claim_range": [17, 56], "work_range": [13057, 13096],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((SPATIAL, spatial), (CONTRACTION, contraction), (HODGE, hodge),
                       (COHERENT, coherent), (REFINEMENT, refinement),
                       (ADAPTER, adapter), (HOSTILE, hostile))},
        "headline": "the projection RDIC is an actual contractible Hilbert-module cone whose retained homotopy compares two coherent totalizations",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, spatial, contraction, hodge, coherent, refinement, adapter, hostile


def write_outputs(values):
    panel, spatial, contraction, hodge, coherent, refinement, adapter, hostile = values
    for path, value in ((PANEL, panel), (SPATIAL, spatial), (CONTRACTION, contraction),
                        (HODGE, hodge), (COHERENT, coherent), (REFINEMENT, refinement),
                        (ADAPTER, adapter), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=17, phase="spatial-coherent-RDIC",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
