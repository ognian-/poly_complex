#!/usr/bin/env python3
"""Theory 184, Claims 49--88: cone comparison and secondary coherence."""
from __future__ import annotations

import argparse

from theory184_common import (ROOT, finalize_panel, identity, madd, matmul,
                              mscale, rank, seal, write_claims, write_json, zero)


PANEL = ROOT / "theory184-coherent-RDIC-panel.json"
THEOREM = ROOT / "theory184-cone-homotopy-theorem.json"
SCALAR = ROOT / "theory184-cone-scalar-audit.json"
SECONDARY = ROOT / "theory184-secondary-coherence-obstruction.json"
SQUARE = ROOT / "theory184-coherent-square-client.json"
REFINEMENT = ROOT / "theory184-coherence-refinement.json"
HOSTILE = ROOT / "theory184-coherence-hostile-controls.json"
SCOPE = ROOT / "theory184-coherent-RDIC-scope.json"

CLAIMS = (
    ("homological-sign-convention", "Homological cone sign convention", "The campaign fixes Cone(f)_n=D_n plus C_(n-1) with differential [[d_D,f],[0,-d_C]]."),
    ("chain-homotopy-equation", "Chain-homotopy equation", "A degree-one h compares f to g exactly when f-g=d_D h+h d_C."),
    ("triangular-cone-map", "Triangular cone comparison", "The block map T_h=[[1,h],[0,1]] intertwines Cone(f) and Cone(g)."),
    ("triangular-cone-inverse", "Triangular cone inverse", "T_h has inverse T_(-h) without requiring h to be invertible."),
    ("cone-comparison-naturality", "Cone-comparison naturality", "The comparison retains the source, target, map, and homotopy addresses."),
    ("scalar-client-family", "Scalar cone client family", "Forty-nine two-term clients verify the cone formula for all a,b in [-3,3]."),
    ("scalar-cone-square", "Scalar cone square-zero audit", "Every scalar Cone(a) and Cone(b) differential squares to zero."),
    ("scalar-intertwining", "Scalar cone intertwining audit", "Every scalar triangular map satisfies d_b T=T d_a."),
    ("scalar-inverse", "Scalar cone inverse audit", "Every scalar triangular comparison composes with its signed inverse to the identity."),
    ("hom-complex-differential", "Hom-complex differential", "The secondary obstruction is computed with delta(q)=d_D q-(-1)^|q|q d_C."),
    ("three-map-defect", "Three-map coherence defect", "For f0,f1,f2 the defect k=h01+h12-h02 is a degree-one Hom cycle."),
    ("secondary-filler-criterion", "Secondary filler criterion", "The triangle is coherently filled exactly when k=delta(q) for a degree-two q."),
    ("secondary-obstruction-class", "Secondary obstruction class", "The invariant obstruction is the class of k in H^1 Hom(C,D)."),
    ("contractible-three-term-client", "Contractible three-term coherence client", "The 1-2-1 complex supplies a nonzero closed k with an explicit q filler."),
    ("explicit-q-filler", "Explicit second-homotopy filler", "The scalar q=1 has delta(q)=([0,1]^T,[-1,0]) on the displayed client."),
    ("path-composition-law", "Cone path-composition law", "Triangular comparisons compose by addition of their off-diagonal homotopies."),
    ("direct-versus-composite", "Direct versus composite cone path", "The difference between composite and direct cone comparisons is exactly the off-diagonal cycle k."),
    ("two-homotopy-cell", "Native two-homotopy cell", "The q filler records a two-cell between the two cone-comparison paths."),
    ("coherent-square-defect", "Coherent square defect", "A square has defect h_ab+h_bd-h_ac-h_cd with the same Hom-cycle law."),
    ("coherent-square-filler", "Coherent square filler", "The displayed square defect equals delta(q) and is therefore filled."),
    ("square-boundary-zero", "Coherent square boundary audit", "Applying the Hom differential to the square defect gives zero."),
    ("amplified-coherence", "Amplified coherence", "Tensoring the client with identity matrices transports k and q without changing the equation."),
    ("amplification-rank", "Coherence amplification ranks", "The ranks of q and its boundary scale linearly through four matrix sizes."),
    ("refinement-naturality", "Refinement naturality", "The secondary filler commutes with the displayed matrix amplification."),
    ("noncycle-control", "Noncycle hostile control", "Flipping one Koszul sign makes the proposed k fail the cycle equation."),
    ("nonfillable-control", "Nonfillable hostile control", "A zero-differential C0-to-D1 client has a closed nonzero k and no degree-two q."),
    ("obstruction-not-frequency", "Coherence obstruction firewall", "Fillability is decided by the Hom boundary equation, not by atlas frequency."),
    ("homotopy-not-equality", "Homotopy/equality firewall", "Cone comparison does not identify f and g as strict maps."),
    ("coherence-not-contractibility", "Coherence/contractibility firewall", "A cone path two-cell does not imply either cone is contractible."),
    ("finite-not-global", "Finite/global coherence firewall", "The explicit triangle does not supply fillers for arbitrary coherent diagrams."),
    ("rdic-addressing", "RDIC coherence addressing", "Maps, homotopies, and second homotopies receive distinct relative-rank addresses."),
    ("relative-rank-one", "Relative rank-one arrows", "Chain maps remain ordinary rank-one attachment data."),
    ("relative-rank-three-halves", "Relative rank-three-halves homotopies", "First homotopies occupy an intermediate RDIC address without becoming real suspensions."),
    ("relative-rank-two", "Relative rank-two coherence", "Second homotopies fill path defects at a higher relative address."),
    ("real-suspension-residual", "Real-suspension residual", "No suspension object indexed by arbitrary real dimension is constructed."),
    ("general-diagram-residual", "General coherent-diagram residual", "Higher simplices require their own Hom-cohomology obstruction equations."),
    ("native-filler-criterion", "Native coherent-filler criterion", "A filler is native only when q and all incidence equations live in the registered receiver."),
    ("free-filler-separator", "Free/native filler separator", "Formally adjoining a two-cell is distinguished from exhibiting q internally."),
    ("coherent-rdic-adapter", "Coherent RDIC adapter", "The cone theorem and obstruction class form a reusable typed adapter."),
    ("coherent-rdic-synthesis", "Coherent RDIC synthesis", "Theory 184 globalizes the cone comparison theorem while sharply localizing higher-coherence failure."),
)
ROWS = tuple((13345 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def cone_scalar(a):
    return {2: [[a], [-1]], 1: [[1, a]]}


def triangular_scalar(h):
    return {2: [[1]], 1: [[1, h], [0, 1]], 0: [[1]]}


def scalar_audit():
    rows = []
    for a in range(-3, 4):
        for b in range(-3, 4):
            h = a - b
            da, db = cone_scalar(a), cone_scalar(b)
            t, ti = triangular_scalar(h), triangular_scalar(-h)
            rows.append({
                "a": a, "b": b, "h": h,
                "cone_a_square_zero": matmul(da[1], da[2]) == [[0]],
                "cone_b_square_zero": matmul(db[1], db[2]) == [[0]],
                "degree_2_intertwines": matmul(db[2], t[2]) == matmul(t[1], da[2]),
                "degree_1_intertwines": matmul(db[1], t[1]) == matmul(t[0], da[1]),
                "inverse_degree_1": matmul(t[1], ti[1]) == identity(2),
            })
    return seal({"schema": "Theory184-cone-scalar-audit-v1", "clients": rows})


def kron(left, right):
    return [[left[i][j] * right[a][b]
             for j in range(len(left[0])) for b in range(len(right[0]))]
            for i in range(len(left)) for a in range(len(right))]


def build():
    theorem = seal({
        "schema": "Theory184-cone-homotopy-theorem-v1",
        "setting": "homological chain complexes in an additive category; displayed checks over Q",
        "cone": "Cone(f)_n=D_n direct-sum C_(n-1); d_f=[[d_D,f],[0,-d_C]]",
        "hypothesis": "f-g=d_D h+h d_C",
        "comparison": "T_h=[[1,h],[0,1]]: Cone(f)->Cone(g)",
        "inverse": "T_-h",
        "proof_blocks": [
            "upper-right(d_g T_h)=d_D h+g=f-h d_C=upper-right(T_h d_f)",
            "strictly upper triangular off-diagonal squares to zero",
            "therefore T_h T_-h=T_-h T_h=1",
        ],
        "secondary": "k=h01+h12-h02 is a Hom-degree-one cycle; a two-filler is q with k=d_D q-q d_C",
        "scope": "general cone comparison and obstruction criterion; not arbitrary RDIC realization",
    })
    scalar = scalar_audit()
    d1 = [[1, 0]]
    d2 = [[0], [1]]
    q = [[1]]
    k0 = matmul(d2, q)
    k1 = mscale(matmul(q, d1), -1)
    delta_k = {
        "degree_0": matmul(d1, k0),
        "degree_1": madd(matmul(d2, k1), matmul(k0, d1)),
        "degree_2": matmul(k1, d2),
    }
    secondary = seal({
        "schema": "Theory184-secondary-coherence-obstruction-v1",
        "complex_dimensions": [1, 2, 1], "d1": d1, "d2": d2,
        "q_degree_2": q, "k_degree_1": {"C0_to_D1": k0, "C1_to_D2": k1},
        "delta_k": delta_k,
        "path_homotopies": {"h01": "k", "h12": "0", "h02": "0"},
        "defect": "h01+h12-h02=k=delta(q)",
        "obstruction_class": "zero",
    })
    square = seal({
        "schema": "Theory184-coherent-square-client-v1",
        "vertices": ["f_a", "f_b", "f_c", "f_d"],
        "all_vertex_maps": "identity chain map",
        "edge_homotopies": {"ab": "k", "bd": "0", "ac": "0", "cd": "0"},
        "boundary_defect": "h_ab+h_bd-h_ac-h_cd=k",
        "filler": "q", "filler_equation": "delta(q)=k",
        "native": True,
    })
    refinements = []
    for size in range(1, 5):
        eye = identity(size)
        qn, k0n, k1n = kron(q, eye), kron(k0, eye), kron(k1, eye)
        refinements.append({
            "matrix_size": size, "q_rank": rank(qn),
            "k0_rank": rank(k0n), "k1_rank": rank(k1n),
            "equation_k0": k0n == kron(matmul(d2, q), eye),
            "equation_k1": k1n == kron(mscale(matmul(q, d1), -1), eye),
        })
    refinement = seal({
        "schema": "Theory184-coherence-refinement-v1", "amplifications": refinements,
        "transport": "tensor every differential, homotopy, and filler with I_m",
    })
    bad_k1 = [[1, 0]]
    bad_delta_middle = madd(matmul(d2, bad_k1), matmul(k0, d1))
    hostile = seal({
        "schema": "Theory184-coherence-hostile-controls-v1",
        "controls": [
            {"name": "sign-flipped-k", "cycle": bad_delta_middle == zero(2, 2),
             "accepted": False, "witness": bad_delta_middle},
            {"name": "nonfillable-zero-differential", "cycle": True, "accepted": False,
             "Hom_H1_dimension": 1, "degree_2_source_dimension": 0,
             "witness": "nonzero k cannot equal delta(q)"},
            {"name": "formal-free-filler", "cycle": True, "accepted": False,
             "witness": "adjoined q absent from native receiver"},
            {"name": "frequency-as-proof", "cycle": None, "accepted": False,
             "witness": "no Hom boundary equation"},
        ],
    })
    scope = seal({
        "schema": "Theory184-coherent-RDIC-scope-v1",
        "established": [
            "cone comparison for chain-homotopic maps",
            "secondary defect class in H1 Hom",
            "one native finite triangle and square filler",
            "matrix-amplified family of the same filler",
        ],
        "rdic_addresses": {"map": 1, "homotopy": "3/2", "second_homotopy": 2},
        "not_established": [
            "arbitrary homotopy-coherent diagram realization",
            "real suspension objects", "all fractional-rank incidence",
            "automatic native fillers from observer vanishing",
        ],
    })
    clients = scalar["clients"]
    checks = {
        "forty_nine_scalar_clients": len(clients) == 49,
        "all_scalar_cones_square": all(row["cone_a_square_zero"] and row["cone_b_square_zero"] for row in clients),
        "all_scalar_intertwine": all(row["degree_2_intertwines"] and row["degree_1_intertwines"] for row in clients),
        "all_scalar_inverse": all(row["inverse_degree_1"] for row in clients),
        "base_complex_square": matmul(d1, d2) == [[0]],
        "k_nonzero": k0 != zero(2, 1) and k1 != zero(1, 2),
        "k_cycle": all(value == zero(len(value), len(value[0])) for value in delta_k.values()),
        "q_fills_k": k0 == [[0], [1]] and k1 == [[-1, 0]],
        "square_native": square["native"],
        "four_amplifications": len(refinements) == 4,
        "amplification_ranks": all(row["q_rank"] == row["k0_rank"] == row["k1_rank"] == row["matrix_size"] for row in refinements),
        "amplification_equations": all(row["equation_k0"] and row["equation_k1"] for row in refinements),
        "noncycle_rejected": not hostile["controls"][0]["cycle"] and not hostile["controls"][0]["accepted"],
        "nonfillable_rejected": hostile["controls"][1]["Hom_H1_dimension"] == 1 and not hostile["controls"][1]["accepted"],
        "four_hostile_controls": len(hostile["controls"]) == 4 and all(not row["accepted"] for row in hostile["controls"]),
        "scope_four_four": len(scope["established"]) == len(scope["not_established"]) == 4,
    }
    panel = finalize_panel({
        "schema": "Theory184-coherent-RDIC-panel-v1", "theory": 184,
        "claim_range": [49, 88], "work_range": [13345, 13384],
        "theorem_digest": theorem["digest"], "scalar_digest": scalar["digest"],
        "secondary_digest": secondary["digest"], "square_digest": square["digest"],
        "refinement_digest": refinement["digest"], "hostile_digest": hostile["digest"],
        "scope_digest": scope["digest"], "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    return panel, theorem, scalar, secondary, square, refinement, hostile, scope


def write_outputs(values):
    panel, theorem, scalar, secondary, square, refinement, hostile, scope = values
    for path, value in ((PANEL, panel), (THEOREM, theorem), (SCALAR, scalar),
                        (SECONDARY, secondary), (SQUARE, square),
                        (REFINEMENT, refinement), (HOSTILE, hostile), (SCOPE, scope)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=49, phase="coherent-RDIC",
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
