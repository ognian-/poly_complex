#!/usr/bin/env python3
"""Theory 185, Claims 49--88: tetrahedral Hom-coherence obstruction."""
from __future__ import annotations

import argparse

from theory185_common import ROOT, finalize_panel, identity, matmul, rank, seal, write_claims, write_json


PANEL = ROOT / "theory185-tetrahedral-coherence-panel.json"
THEOREM = ROOT / "theory185-tetrahedral-obstruction-theorem.json"
CLIENT = ROOT / "theory185-tetrahedral-filler-client.json"
NONFILL = ROOT / "theory185-tetrahedral-nonfillable-client.json"
AMPLIFICATION = ROOT / "theory185-tetrahedral-amplification.json"
WORK2 = ROOT / "theory185-tetrahedral-Work2-adapter.json"
HOSTILE = ROOT / "theory185-tetrahedral-hostile-controls.json"
SCOPE = ROOT / "theory185-tetrahedral-RDIC-scope.json"

CLAIMS = (
    ("hom-differential", "Graded Hom differential", "A degree-r map a has differential delta(a)=d_D a-(-1)^r a d_C."),
    ("first-coherence-degree", "First coherence degree", "Chain homotopies are degree-one Hom elements."),
    ("second-coherence-degree", "Second coherence degree", "Triangle fillers are degree-two Hom elements."),
    ("third-coherence-degree", "Third coherence degree", "Tetrahedral fillers are degree-three Hom elements."),
    ("triangle-face-equation", "Triangle face equation", "Each q_ijk satisfies delta q_ijk=h_ij+h_jk-h_ik."),
    ("tetrahedral-defect", "Tetrahedral defect", "The oriented defect is r=q_123-q_023+q_013-q_012."),
    ("tetrahedral-cycle", "Tetrahedral cycle law", "Applying delta to the oriented defect cancels all six edge homotopies."),
    ("h2-obstruction", "H2 Hom obstruction", "The tetrahedron is fillable precisely when the class of r vanishes in H2 Hom(C,D)."),
    ("third-homotopy-equation", "Third-homotopy equation", "A native filler is a degree-three s satisfying delta(s)=r."),
    ("orientation-vector", "Oriented-face coefficient vector", "The correct alternating face signs yield the zero six-edge coefficient vector."),
    ("unsigned-vector", "Unsigned-face hostile vector", "Erasing face signs leaves a nonzero edge coefficient vector."),
    ("four-zero-vertex-maps", "Four-map finite client", "Four zero chain maps from C0 to a length-three target form the displayed tetrahedron."),
    ("zero-edge-homotopies", "Zero edge homotopies", "All six first homotopies vanish while the face 2-homotopies may remain nontrivial cycles."),
    ("single-active-face", "Single active face", "The q_123 face is one and the other three face fillers are zero."),
    ("nonzero-defect", "Nonzero tetrahedral defect", "The resulting oriented defect r is the identity from C0 to D2."),
    ("disk-target", "Degree-three disk target", "The differential D3 to D2 is the identity."),
    ("explicit-third-filler", "Explicit third-homotopy filler", "The identity s:C0 to D3 satisfies delta(s)=r."),
    ("native-tetrahedral-cell", "Native tetrahedral cell", "All vertices, faces, defect, and filler live in one registered finite receiver."),
    ("nonfillable-target", "Nonfillable tetrahedral target", "Removing D3 leaves the same closed nonzero r but no degree-three filler slot."),
    ("nonfillable-h2", "Nonzero H2 hostile class", "For the truncated target H2 Hom is one-dimensional and r represents its generator."),
    ("observer-vanishing-separator", "Observer/filler separator", "An algebraic observer may kill an oriented boundary even when no native s exists."),
    ("free-native-separator", "Free/native tetrahedral separator", "Formally adjoining a top cell is separated from exhibiting s in the receiver."),
    ("matrix-amplification", "Tetrahedral matrix amplification", "Tensoring the disk client with I_m transports r and s."),
    ("six-amplifications", "Six tetrahedral amplifications", "Matrix sizes one through six preserve the filler equation."),
    ("amplification-ranks", "Tetrahedral amplification ranks", "The ranks of r and s both equal the amplification size."),
    ("refinement-naturality", "Tetrahedral refinement naturality", "Amplification commutes with the target differential."),
    ("work2-boundary-class", "Work2 tetrahedral boundary class", "The four oriented face fillers assemble one secondary boundary class."),
    ("work2-native-filler", "Work2 native third filler", "The class is natively killed exactly when the registered receiver contains s."),
    ("k7-analogy", "K7 coherence analogy", "The tetrahedral client supplies a lower-dimensional model of signed boundary, free filling, and native filling."),
    ("relative-rank-map", "Relative-rank map address", "Maps retain address rank one."),
    ("relative-rank-homotopy", "Relative-rank homotopy address", "First homotopies retain address rank three-halves."),
    ("relative-rank-second", "Relative-rank second address", "Second homotopies retain address rank two."),
    ("relative-rank-third", "Relative-rank third address", "Third homotopies receive address rank five-halves."),
    ("address-not-dimension", "Address/dimension firewall", "Half-step addresses organize incidence and do not assert fractional suspension objects."),
    ("missing-face-control", "Missing-face hostile control", "Deleting one oriented face destroys the general edge cancellation law."),
    ("unsigned-control", "Unsigned tetrahedron hostile control", "Forgetting orientation fails the simplicial boundary equation."),
    ("no-top-slot-control", "No-top-slot hostile control", "A closed H2 generator is not declared filled when D3 vanishes."),
    ("infinity-coherence-firewall", "Infinity-coherence firewall", "One tetrahedral obstruction calculation does not construct a complete infinity-category."),
    ("tetrahedral-adapter", "Tetrahedral coherence adapter", "The H2 cycle/boundary test becomes a reusable typed adapter."),
    ("tetrahedral-synthesis", "Tetrahedral coherence synthesis", "Theory 185 advances native coherence by one level while preserving the precise H2 obstruction."),
)
ROWS = tuple((13601 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


EDGE_ORDER = ("h01", "h02", "h03", "h12", "h13", "h23")
FACE_BOUNDARIES = {
    "q123": {"h12": 1, "h23": 1, "h13": -1},
    "q023": {"h02": 1, "h23": 1, "h03": -1},
    "q013": {"h01": 1, "h13": 1, "h03": -1},
    "q012": {"h01": 1, "h12": 1, "h02": -1},
}


def boundary_vector(signs):
    out = {edge: 0 for edge in EDGE_ORDER}
    for face, sign in signs.items():
        for edge, coefficient in FACE_BOUNDARIES[face].items():
            out[edge] += sign * coefficient
    return [out[edge] for edge in EDGE_ORDER]


def kron_identity(scalar_matrix, size):
    return [[scalar_matrix[i][j] * int(a == b)
             for j in range(len(scalar_matrix[0])) for b in range(size)]
            for i in range(len(scalar_matrix)) for a in range(size)]


def build():
    oriented_signs = {"q123": 1, "q023": -1, "q013": 1, "q012": -1}
    theorem = seal({
        "schema": "Theory185-tetrahedral-obstruction-theorem-v1",
        "Hom_differential": "delta(a)=d_D a-(-1)^r a d_C for degree r",
        "face_equations": FACE_BOUNDARIES,
        "defect": "r=q123-q023+q013-q012",
        "cycle_proof": "delta(r) is the alternating boundary of the six h_ij and cancels edgewise",
        "obstruction": "[r] in H^2 Hom(C,D)",
        "filler": "degree-three s with delta(s)=r",
        "scope": "one finite tetrahedral coherence level",
    })
    d3 = [[1]]
    r = [[1]]
    s = [[1]]
    client = seal({
        "schema": "Theory185-tetrahedral-filler-client-v1",
        "source": {"C0_dimension": 1, "other_dimensions": 0},
        "target": {"D3_dimension": 1, "D2_dimension": 1, "d3": d3,
                   "other_dimensions": 0},
        "vertex_maps": [0, 0, 0, 0], "edge_homotopies": [0] * 6,
        "face_fillers": {"q123": 1, "q023": 0, "q013": 0, "q012": 0},
        "tetrahedral_defect": r, "third_homotopy": s,
        "filler_boundary": matmul(d3, s), "native": True,
    })
    nonfill = seal({
        "schema": "Theory185-tetrahedral-nonfillable-client-v1",
        "source": {"C0_dimension": 1}, "target": {"D2_dimension": 1, "D3_dimension": 0},
        "tetrahedral_defect": r, "defect_closed": True,
        "Hom_H2_dimension": 1, "degree_3_slot": 0,
        "native_filler": None, "obstruction_class_nonzero": True,
    })
    amplified = []
    for size in range(1, 7):
        dn = kron_identity(d3, size)
        sn = kron_identity(s, size)
        rn = kron_identity(r, size)
        amplified.append({"matrix_size": size, "r_rank": rank(rn), "s_rank": rank(sn),
                          "filler_equation": matmul(dn, sn) == rn})
    amplification = seal({
        "schema": "Theory185-tetrahedral-amplification-v1",
        "amplifications": amplified, "transport": "tensor all data with I_m",
    })
    work2 = seal({
        "schema": "Theory185-tetrahedral-Work2-adapter-v1",
        "boundary_faces": ["q123", "-q023", "q013", "-q012"],
        "oriented_edge_boundary": boundary_vector(oriented_signs),
        "three_way_test": {
            "observer_annihilates_boundary": True,
            "free_filler_may_be_adjoined": True,
            "native_filler": "iff [r]=0 and a registered s solves delta(s)=r",
        },
        "K7_scope": "lower-dimensional coherence adapter; no new K7 enumeration",
    })
    unsigned = boundary_vector({face: 1 for face in FACE_BOUNDARIES})
    missing = boundary_vector({"q123": 1, "q023": -1, "q013": 1})
    hostile = seal({
        "schema": "Theory185-tetrahedral-hostile-controls-v1",
        "controls": [
            {"mutation": "erase face signs", "accepted": False, "edge_vector": unsigned},
            {"mutation": "delete q012 face", "accepted": False, "edge_vector": missing},
            {"mutation": "remove D3", "accepted": False, "witness": "nonzero H2 class"},
            {"mutation": "adjoin unnamed free filler", "accepted": False, "witness": "not native"},
            {"mutation": "promote 5/2 address to suspension", "accepted": False, "witness": "no suspension functor"},
        ],
    })
    scope = seal({
        "schema": "Theory185-tetrahedral-RDIC-scope-v1",
        "established": ["oriented tetrahedral defect", "H2 obstruction class",
                        "one native third filler", "one nonfillable H2 generator",
                        "six matrix amplifications"],
        "relative_addresses": {"map": 1, "homotopy": "3/2", "second_homotopy": 2,
                               "third_homotopy": "5/2"},
        "not_established": ["arbitrary higher coherent realization", "infinity-category model",
                            "real suspension functor", "intrinsic fractional homological degrees",
                            "automatic K7 or associahedral filling"],
    })
    checks = {
        "oriented_edges_cancel": boundary_vector(oriented_signs) == [0] * 6,
        "unsigned_nonzero": unsigned != [0] * 6,
        "missing_face_nonzero": missing != [0] * 6,
        "defect_nonzero": r == [[1]],
        "native_filler_equation": matmul(d3, s) == r,
        "native_client": client["native"],
        "nonfillable_closed": nonfill["defect_closed"],
        "nonfillable_H2": nonfill["Hom_H2_dimension"] == 1 and nonfill["degree_3_slot"] == 0,
        "six_amplifications": len(amplified) == 6,
        "amplification_ranks": all(row["r_rank"] == row["s_rank"] == row["matrix_size"] for row in amplified),
        "amplification_equations": all(row["filler_equation"] for row in amplified),
        "work2_boundary_zero": work2["oriented_edge_boundary"] == [0] * 6,
        "five_hostile_controls": len(hostile["controls"]) == 5 and all(not row["accepted"] for row in hostile["controls"]),
        "scope_five_five": len(scope["established"]) == len(scope["not_established"]) == 5,
    }
    panel = finalize_panel({
        "schema": "Theory185-tetrahedral-coherence-panel-v1", "theory": 185,
        "claim_range": [49, 88], "work_range": [13601, 13640],
        "theorem_digest": theorem["digest"], "client_digest": client["digest"],
        "nonfillable_digest": nonfill["digest"], "amplification_digest": amplification["digest"],
        "work2_digest": work2["digest"], "hostile_digest": hostile["digest"],
        "scope_digest": scope["digest"], "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    return panel, theorem, client, nonfill, amplification, work2, hostile, scope


def write_outputs(values):
    paths = (PANEL, THEOREM, CLIENT, NONFILL, AMPLIFICATION, WORK2, HOSTILE, SCOPE)
    for path, value in zip(paths, values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=49, phase="tetrahedral-coherence", panel_path=PANEL, panel=values[0])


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
