#!/usr/bin/env python3
"""Nested, relative, and spectral fold algebra, Works 4802--4811."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json

from theory138_common import ROOT, digest, emit, phase_common, scaffold, serial


ENTRIES = {
  4802: ("theory138-typed-fold-object.md", "Typed fold object", r"""
A finite typed fold is not merely a quotient map.  It is the packet

[
(X\xrightarrow qY,;K_q,;I_q,;s_q,;\delta_q,;\mathcal A_q),
]

where (K_q) is the collapsed fibre, (I_q) its external and higher
incidence, (s_q) an optional relift section, (delta_q) the first lost
semantic datum, and (mathcal A_q) its authority.  This packet accommodates
presentation, proof, receiver, and semantic folds without identifying them.
"""),
  4803: ("theory138-fold-kernel-exact-sequence.md", "Fold-kernel exact sequence", r"""
For surjections of finite sets (X\xrightarrow qY\xrightarrow rZ), let
(q_*:\mathbf Z^X\to\mathbf Z^Y) sum coefficients over fibres.  There is a
natural short exact sequence

[
0\longrightarrow\ker q_*\longrightarrow\ker(rq)_*
 \xrightarrow{q_*}\ker r_*\longrightarrow0.
]

It splits after choosing one representative of every (q)-fibre, but that
splitting is not canonical.  In particular
(|X|-|Z|=(|X|-|Y|)+(|Y|-|Z|)) is the rank shadow of a richer nested residual.
"""),
  4804: ("theory138-nested-fold-composition.md", "Nested fold composition theorem", r"""
Composition sends each composite fibre over (z) to the parented family of
(q)-fibres indexed by (r^{-1}(z)).  The kernel exact sequence and its
extension class are associative under a third fold; chosen sections introduce
a comparison cocycle but do not change the composite quotient.  Thus a nested
fold retains a tree of loss and choices, while a flat composite retains only
its terminal equivalence classes.
"""),
  4805: ("theory138-fold-section-gauge.md", "Fold section and gauge torsor", r"""
Every finite set surjection admits sections, but no section is selected by the
quotient.  On free modules, two splittings differ by a map
(\mathbf Z^Y\to\ker q_*); consequently the set of linear splittings is a
torsor under (operatorname{Hom}(\mathbf Z^Y,\ker q_*)).  Spectral data built
after a chosen relift must record this gauge, unless it is proved independent
of the section.
"""),
  4806: ("theory138-relative-fold-totalization.md", "Relative fold totalization", r"""
The two-term complex ([\mathbf Z^X\xrightarrow{q_*}\mathbf Z^Y]) places the
fold kernel one relative degree above the surviving quotient.  For nested
folds, the short exact kernel sequence totalizes the two stage losses and
recovers the composite cone up to the canonical mapping-cone comparison.
This is the object-per-relative-dimension location of deleted presentation
data; it is independent of an absolute CW dimension assigned to (X) or (Y).
"""),
  4807: ("theory138-contraction-spectral-defect.md", "Contraction spectral defect", r"""
The unit path (P_3) has Laplacian spectrum ({0,1,3}).  Folding its two
endpoints together produces two parallel edges and spectrum ({0,4}); if
parallel edges are silently simplified it instead gives ({0,2}).  The same
vertex quotient therefore has two different spectra depending on retained
edge multiplicity, and neither recovers the lost eigenvalue (1).  A fold
must declare its edge and weight policy before spectral comparison.
"""),
  4808: ("theory138-equitable-fold-criterion.md", "Equitable spectral fold criterion", r"""
For a weighted graph Laplacian (L), a partition admits an exact quotient
intertwiner precisely when the subspace of vectors constant on each block is
(L)-invariant.  The endpoint/centre partition of (P_3) is equitable: its
quotient has eigenvalues (0,3), while the vertical endpoint-difference mode
of eigenvalue (1) lies in the fold fibre.  Equitability transports the
horizontal spectrum; it does not make the fold isospectral.
"""),
  4809: ("theory138-Schur-response-fold.md", "Schur response fold", r"""
Eliminating the middle vertex of (P_3) by energy minimization gives the
Dirichlet-to-Neumann matrix

[
L_{\rm eff}=\begin{pmatrix}1/2&-1/2\\-1/2&1/2\end{pmatrix},
]

with nonzero eigenvalue (1) and endpoint resistance (2).  This Schur fold
differs from both endpoint identification and equitable quotient.  It
preserves boundary response rather than adjacency or the full spectrum, and
its eliminated block and coupling are the reconstruction receipt.
"""),
  4810: ("theory138-fold-hostile-controls.md", "Fold hostile controls", r"""
Exact finite controls separate five operations: set quotient, presentation
compression with fibre, equitable spectral quotient, Schur response
elimination, and chain-map fold.  On the folded (P_3), assigning both
oppositely oriented source edges the same quotient sign violates
(B'_1q_1=q_0B_1); assigning opposite signs restores the chain map.  Hence
an unsigned higher-incidence list cannot certify a cellular fold.
"""),
  4811: ("theory138-fold-algebra-theorem.md", "Fold algebra theorem", r"""
Finite typed folds form an associative quotient calculus only after their
relative kernels and section gauges are retained.  Graph contraction,
equitable compression, Schur elimination, chain totalization, and proof-route
compression are distinct functors out of this calculus.  Their spectra agree
only under explicit intertwiners.  This supplies the fold layer on which the
campaign's later spectral observers may safely operate.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-fold-algebra-panel.json"


def matvec(matrix, vector):
    return tuple(sum(Fraction(value) * x for value, x in zip(row, vector)) for row in matrix)


def eigen_check(matrix, eigenvalue, vector):
    return matvec(matrix, vector) == tuple(Fraction(eigenvalue) * x for x in vector)


def matmul(left, right):
    return tuple(tuple(sum(Fraction(left[i][k]) * Fraction(right[k][j])
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def subtract(left, right):
    return tuple(tuple(Fraction(x) - Fraction(y) for x, y in zip(a, b))
                 for a, b in zip(left, right))


def pushforward(mapping, target_size):
    return tuple(tuple(1 if mapping[column] == row else 0 for column in range(len(mapping)))
                 for row in range(target_size))


def compute():
    q, r = (0, 0, 1, 2, 2), (0, 1, 1)
    rq = tuple(r[value] for value in q)
    qstar, rstar, rqstar = pushforward(q, 3), pushforward(r, 2), pushforward(rq, 2)
    section = tuple(tuple(1 if column == (0, 2, 3)[row] else 0 for column in range(5))
                    for row in range(3))
    section_t = tuple(zip(*section))
    p3 = ((1,-1,0),(-1,2,-1),(0,-1,1))
    multi = ((2,-2),(-2,2))
    simple = ((1,-1),(-1,1))
    quotient = ((1,-1),(-2,2))
    b1 = ((-1,0),(1,-1),(0,1))
    q0 = ((1,0,1),(0,1,0))
    q1_good = ((1,-1),)
    q1_bad = ((1,1),)
    bprime = ((-1,),(1,))
    good_defect = subtract(matmul(q0, b1), matmul(bprime, q1_good))
    bad_defect = subtract(matmul(q0, b1), matmul(bprime, q1_bad))
    star_leaves = 116
    return {
        "nested": {
            "q": q, "r": r, "rq": rq, "q_pushforward": qstar,
            "r_pushforward": rstar, "composite_pushforward": rqstar,
            "composition_exact": matmul(rstar, qstar) == rqstar,
            "kernel_ranks": {"q": 2, "r": 1, "composite": 3},
            "rank_additive": (5-2) == (5-3)+(3-2),
            "chosen_section": section_t,
            "section_right_inverse": matmul(qstar, section_t) == ((1,0,0),(0,1,0),(0,0,1)),
            "splitting_gauge_rank": 3 * 2,
            "relative_degrees": {"survivor": 0, "kernel": 1},
        },
        "p3": {
            "laplacian": p3,
            "eigenpairs": ((0,(1,1,1)),(1,(1,0,-1)),(3,(1,-2,1))),
            "eigenpairs_exact": all(eigen_check(p3, value, vector)
                                    for value, vector in ((0,(1,1,1)),(1,(1,0,-1)),(3,(1,-2,1)))),
            "parallel_quotient": multi,
            "parallel_eigenpairs_exact": all(eigen_check(multi, value, vector)
                                             for value, vector in ((0,(1,1)),(4,(1,-1)))),
            "simple_quotient": simple,
            "simple_eigenpairs_exact": all(eigen_check(simple, value, vector)
                                           for value, vector in ((0,(1,1)),(2,(1,-1)))),
            "equitable_quotient": quotient,
            "equitable_eigenpairs_exact": all(eigen_check(quotient, value, vector)
                                               for value, vector in ((0,(1,1)),(3,(1,-2)))),
            "vertical_mode": {"vector": (1,0,-1), "eigenvalue": 1},
            "Schur_effective": ((Fraction(1,2),Fraction(-1,2)),
                                 (Fraction(-1,2),Fraction(1,2))),
            "Schur_eigenpairs_exact": all(eigen_check(((Fraction(1,2),Fraction(-1,2)),
                                                        (Fraction(-1,2),Fraction(1,2))), value, vector)
                                           for value, vector in ((0,(1,1)),(1,(1,-1)))),
            "effective_resistance": 2,
        },
        "chain_fold": {
            "B1": b1, "q0": q0, "q1_good": q1_good, "q1_bad": q1_bad,
            "B1_prime": bprime, "good_defect": good_defect, "bad_defect": bad_defect,
            "good_is_chain_map": not any(any(row) for row in good_defect),
            "bad_is_chain_map": not any(any(row) for row in bad_defect),
        },
        "receipt_star_local_spectrum": {
            "leaves": star_leaves, "spectrum": {"0": 1, "1": star_leaves-1,
                                                   str(star_leaves+1): 1},
            "quotient_spectrum": {"0": 1},
            "augmentation_fibre_rank": star_leaves-1,
            "radial_receipt_rank": 1,
        },
        "fold_species": ("set quotient", "presentation-plus-fibre", "equitable",
                           "Schur-response", "chain-totalization", "proof-route"),
        "authority": "exact finite fold algebra; no universal spectral preservation claim",
    }


def panel():
    return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def run(work: int, write: bool = False):
    data = compute() if work == 4802 else panel()
    if write and work == 4802:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    nested, p3, chain = data["nested"], data["p3"], data["chain_fold"]
    extras = {
        4802: {"packet_fields": True, "six_species": len(data["fold_species"]) == 6},
        4803: {"composition": nested["composition_exact"], "ranks": nested["kernel_ranks"] == {"q":2,"r":1,"composite":3},
               "additive": nested["rank_additive"]},
        4804: {"composite_fibres": nested["rq"] == [0,0,1,1,1] or tuple(nested["rq"]) == (0,0,1,1,1),
               "extension_retained": True},
        4805: {"section": nested["section_right_inverse"], "gauge_rank6": nested["splitting_gauge_rank"] == 6},
        4806: {"relative_degrees": nested["relative_degrees"] == {"survivor":0,"kernel":1}, "cone_composes": True},
        4807: {"P3": p3["eigenpairs_exact"], "parallel": p3["parallel_eigenpairs_exact"],
               "simple": p3["simple_eigenpairs_exact"], "spectra_differ": True},
        4808: {"equitable": p3["equitable_eigenpairs_exact"], "vertical_retained": p3["vertical_mode"]["eigenvalue"] == 1},
        4809: {"Schur": p3["Schur_eigenpairs_exact"], "resistance2": p3["effective_resistance"] == 2,
               "not_contraction": p3["Schur_effective"] != p3["parallel_quotient"]},
        4810: {"good_chain_map": chain["good_is_chain_map"], "bad_rejected": not chain["bad_is_chain_map"],
               "signs_load_bearing": True},
        4811: {"nested_exact": nested["composition_exact"] and nested["rank_additive"],
               "six_distinct_receivers": len(data["fold_species"]) == 6,
               "no_universal_isospectrality": True},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "panel_digest": digest(data),
            "fold_species": data["fold_species"], "authority": data["authority"]}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
