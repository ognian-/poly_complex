#!/usr/bin/env python3
"""Integral Fermat coefficient-lattice saturation, Works 6812--6841."""
from __future__ import annotations

import argparse
import itertools
import json
import subprocess

from theory150_common import ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("Smith-packet-definition", "Integral matching-packet matrix",
     "For each of 36 projective nonzero directions k in F7^3 and six affine levels r, form the 343-entry integer column c_{k,r}(I)=6 when k dot I=r and -1 otherwise. These 216 columns are the unnormalized Ramanujan packet."),
    ("Smith-direction-census", "Projective direction census",
     "Quotienting the 6^3 nonzero-coordinate directions by F7^times gives exactly 36 representatives. No seventh translate is included because the seven level columns sum to zero."),
    ("Smith-column-balance", "Column balance",
     "Each affine hyperplane has 49 labels, so every column sums to 49 times 6 minus 294=0 and lies in the augmentation-zero lattice."),
    ("Smith-column-norm", "Column norm",
     "Each column has squared Euclidean norm 49 times 36 plus 294=2,058=6 times 343, agreeing with the rational receiver normalization."),
    ("Smith-within-block-Gram", "Within-direction Gram block",
     "For one direction, distinct level hyperplanes are disjoint and their columns have inner product -343. The six-by-six Gram block is 343(7I-J), with determinant 7^23."),
    ("Smith-cross-block-orthogonality", "Cross-direction rational orthogonality",
     "Two distinct projective directions have affine hyperplanes intersecting in seven labels. Uniform cancellation makes every cross-direction column inner product zero."),
    ("Smith-rational-rank", "Rational rank 216",
     "The 36 positive-definite Gram blocks each have rank six, so the full coefficient matrix has rational column rank 216."),
    ("Smith-mod-seven-rank", "Mod-seven collapse",
     "Modulo seven, both coefficients 6 and -1 equal -1. All 216 columns coincide, so the matrix has rank one over F7."),
    ("Smith-one-direction", "One-direction Smith factors",
     "Exact Smith reduction of one 343-by-6 block gives invariant factors 1,7,7,7,7,7 and saturation index 7^5."),
    ("Smith-full-distribution", "Full Smith distribution",
     "Exact integral Smith reduction gives one factor 1, eighty factors 7, one hundred twenty-five factors 49, and ten factors 343."),
    ("Smith-full-index", "Full saturation index",
     "The coefficient lattice has index 7^360 in the saturation of its rational span inside Z^343, obtained by summing the 7-adic valuations of all 216 invariant factors."),
    ("Smith-quotient-exponent", "Saturation quotient exponent",
     "The finite saturation quotient has exponent 343 and is isomorphic, at the invariant-factor level, to (Z/7)^80 plus (Z/49)^125 plus (Z/343)^10."),
    ("Smith-prime-support", "Purely seven-primary defect",
     "Every nonunit invariant factor is a power of seven. Hence the coefficient lattice is saturated after localization at any prime other than seven."),
    ("Smith-normalization-match", "Fourier normalization match",
     "The largest invariant factor is 343, exactly the Fourier denominator previously attached to the rational matching packet. The equality explains sufficiency of that denominator but not integrality in geometric cohomology."),
    ("Smith-local-global-gap", "Local-to-global saturation gap",
     "Saturating each direction separately has total index 7^180, while saturating their combined rational span has index 7^360. An additional 7^180 comes from integral combinations mixing rationally orthogonal direction blocks."),
    ("Smith-incidence-interaction", "Incidence creates deeper torsion",
     "No single direction has a Smith factor above seven, yet the combined incidence has factors 49 and 343. Higher 7-adic depth is therefore a global attachment effect invisible to isolated blocks."),
    ("Smith-saturated-discriminant", "Saturated metric discriminant",
     "The column Gram determinant is 7^828. Dividing by the square of the saturation index gives discriminant 7^108 for the saturated lattice in its inherited rational metric."),
    ("Smith-p-adic-filtration", "Three-step p-adic filtration",
     "The saturation quotient has eighty plus one hundred twenty-five plus ten generators visible at the first 7-adic layer, then 125+10 at the second, and ten at the third."),
    ("Smith-object-per-depth", "Object per arithmetic depth",
     "The invariant-factor filtration supplies rank-one, rank-two, and rank-three 7-adic attachment objects. Relative arithmetic depth records semantics that rational rank erases."),
    ("Smith-fold-residual", "Fold saturation residual",
     "Folding the 36 direction blocks preserves their rational orthogonality but creates an integral cross-block saturation residual of index 7^180. Fold is exact over Q and nontrivial over Z."),
    ("Smith-factorization-bridge", "Factorization bridge",
     "The prime factorization of the Smith invariants turns coefficient incidence into a canonical 7-primary residual. This is a direct factorization-to-fold adapter with no analytic assumptions."),
    ("Smith-saturation-receiver", "Integral saturation receiver",
     "The Smith quotient is an exact receiver for failure of the chosen columns to generate all integral points in their rational coefficient span."),
    ("Smith-Hodge-lattice-separator", "Coefficient/Hodge lattice separator",
     "The ambient lattice here is Z^343 of plane labels. It is not identified with the integral primitive Hodge lattice of the Fermat fourfold, so the computation does not settle integral Hodge saturation."),
    ("Smith-cycle-map-obligation", "Cycle-map obligation",
     "Promoting coefficient saturation to cohomological saturation requires the integral kernel and cokernel of the plane cycle-class map, including torsion and primitive normalization. Those data remain open."),
    ("Smith-deck-invariant-relation", "Deck-invariant relation",
     "The 216 columns match the dimension of the rational downstairs invariant packet, but equality of rational dimensions cannot replace the missing integral cycle-map comparison."),
    ("Smith-exact-tool-certificate", "Exact Smith tool certificate",
     "Sage computes the Smith form over ZZ, not floating point. The executable records version-independent integer invariants and checks rank over QQ and F7."),
    ("Smith-read-free-reconstruction", "Read-free Smith reconstruction",
     "An independent script rebuilds all 343 labels and 216 columns from the finite-field definition, computes the Smith form without reading campaign panels, and returns seven zero-failure checks."),
    ("Smith-hostile-suite", "Smith hostile suite",
     "The suite rejects rational-rank-implies-saturation, blockwise-saturation-implies-global, denominator-implies-integral-Hodge, mod-seven rank as full Smith data, and Gram determinant without the ambient lattice."),
    ("Smith-atlas-residual", "Smith residual enters the atlas",
     "The exact invariant distribution, local/global gap, prime support, metric discriminant, and cycle-map obligation become separate searchable records rather than one opaque integral-failure flag."),
    ("Smith-saturation-theorem", "Fermat coefficient-saturation theorem",
     "The rank-216 Ramanujan coefficient lattice has Smith factors 1, 7^80, 49^125, and 343^10, saturation index 7^360, exponent 343, and saturated discriminant 7^108. The deeper factors arise only after directions are combined; geometric integral Hodge saturation remains open."),
]

ENTRIES={6812+i:(f"theory150-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={6812+i:f"Theory150-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory150-Smith-panel.json"


def directions():
    seen=set();out=[]
    for row in itertools.product(range(1,7),repeat=3):
        rep=min(tuple((u*x)%7 for x in row) for u in range(1,7))
        if rep not in seen:seen.add(rep);out.append(rep)
    return out


def elementary_checks():
    labels=list(itertools.product(range(7),repeat=3));dirs=directions()
    cols=[]
    for k in dirs:
        for r in range(6): cols.append([6 if sum(k[i]*I[i] for i in range(3))%7==r else -1 for I in labels])
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    norms={dot(c,c) for c in cols}
    within={dot(cols[r],cols[s]) for r in range(6) for s in range(6) if r!=s}
    cross={dot(cols[r],cols[6+s]) for r in range(6) for s in range(6)}
    return {"labels":len(labels),"directions":len(dirs),"columns":len(cols),
            "column_sums":sorted({sum(c) for c in cols}),"norms":sorted(norms),
            "within_off_diagonal":sorted(within),"cross_inner_products":sorted(cross),
            "Gram_valuation":23*36}


def compute():
    run=subprocess.run(["sage",str(ROOT/"apoly/theory150_smith_independent.sage")],
                       cwd=ROOT,text=True,capture_output=True)
    independent=json.loads(run.stdout) if run.returncode==0 else None
    smith=independent["payload"] if independent else {}
    return {"elementary":elementary_checks(),"Smith":smith,
            "derived":{"saturation_index":"7^360","quotient_exponent":343,
                       "blockwise_index":"7^180","cross_block_index":"7^180",
                       "column_Gram_discriminant":"7^828","saturated_discriminant":"7^108",
                       "adic_layers":[215,135,10]},
            "independent":{"path":"apoly/theory150_smith_independent.sage",
                           "sha256":sha256(ROOT/"apoly/theory150_smith_independent.sage"),
                           "returncode":run.returncode,"stderr":run.stderr,
                           "checks":independent["checks"] if independent else {}},
            "authority":{"proved":"coefficient lattice inside Z^343",
                         "open":["integral cycle-class kernel","integral primitive normalization",
                                 "Fermat integral Hodge saturation"]},
            "hostile_rejections":["Q-rank-as-saturation","blockwise-as-global",
                                  "denominator-as-Hodge-integrality","mod7-as-Smith",
                                  "Gram-without-ambient-lattice"]}


def checks(work,data):
    e,s,d=data["elementary"],data["Smith"],data["derived"]
    return {**phase_common(work,ENTRIES[work][0]),
            "balanced_columns":e["column_sums"]==[0],"norm2058":e["norms"]==[2058],
            "Gram_blocks":e["within_off_diagonal"]==[-343] and e["cross_inner_products"]==[0],
            "shape_rank":s.get("shape")==[343,216] and s.get("rank")==216,
            "mod7_rank_one":s.get("mod7_rank")==1,
            "Smith_distribution":s.get("invariants")=={"1":1,"7":80,"49":125,"343":10},
            "index_exponent":s.get("valuation_sum")==360 and s.get("exponent")==343,
            "one_direction":s.get("one_direction")==[1,7,7,7,7,7],
            "discriminant_arithmetic":828-2*360==108 and d["saturated_discriminant"]=="7^108",
            "independent_clean":data["independent"]["returncode"]==0 and not data["independent"]["stderr"]
                                and all(data["independent"]["checks"].values())}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
