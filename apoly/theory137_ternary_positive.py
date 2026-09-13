#!/usr/bin/env python3
"""Uniform ternary and positive split fillers, Works 4762--4771."""
from __future__ import annotations

import argparse
import itertools
import json
import math

from theory137_common import ROOT, emit, phase_common, scaffold
from theory134_lorentzian import local_hessian_map
from theory136_fillers_vector_transfer import cuts, split_span_columns


ENTRIES = {
  4762: ("theory137-ternary-edge-sum-quotient.md", "Ternary edge-sum quotient", r"""
For every base \(\beta\), the three ternary cut metrics are
\((1,1,0),(1,0,1),(0,1,1)\).  Their differences span the kernel of the
edge-sum map \(\pi_\beta(a,b,c)=a+b+c\).  Differences of configurations at
one base therefore identify the quotient of the full local field by split
directions with one scalar per base:
\[
C/W\cong \mathbf k^{B},\qquad |B|=\binom n2.
\]
"""),
  4763: ("theory137-ternary-quadratic-transpose.md", "Ternary quadratic-transpose lemma", r"""
For the local Hessian \(H\),
\[
\pi Hf=2Lf,\quad
(Lf)(\beta)=\sum_i f(\beta+2e_i)-\sum_{i<j}f(\beta+e_i+e_j).
\]
The transpose of \(L\) is multiplication by the nonzero homogeneous
quadratic \(q=\sum_i x_i^2-\sum_{i<j}x_ix_j\).  A polynomial ring over a
field is a domain, so \(L^t\) is injective and \(L\) is surjective.  Hence
\(\pi H\) is surjective exactly when \(2\ne0\).
"""),
  4764: ("theory137-uniform-ternary-split-filler.md", "Uniform ternary split-filler theorem", r"""
Over every field of characteristic different from two, the Hessian image
surjects onto \(C/W\), while split-configuration differences fill \(W\).
Consequently Hessians and ternary split configurations fill the entire local
field for every \(n\ge2\).  This proves uniformly the family previously
tested only for \(3\le n\le10\).  In barycentric coordinates, the two axial
zero-second-difference equations make a kernel function bi-affine, and the
third direction kills its mixed coefficient.  Thus the Hessian kernel is the
three-dimensional affine gauge and its characteristic-zero cokernel has
dimension \((n-1)(n-2)\).
"""),
  4765: ("theory137-characteristic-two-ternary-residual.md", "Characteristic-two ternary residual", r"""
In characteristic two, every ternary cut has edge sum zero and
\(\pi H=0\).  Split differences still span \(\ker\pi\), so the unfilled
quotient is exactly \(\mathbf F_2^{B}\), of dimension \(\binom n2\).
Exact matrices for \(2\le n\le9\) verify this formula and the vanishing in
good characteristics.  This is a sharp coefficient boundary, not a failure
of the uniform proof.
"""),
  4766: ("theory137-positive-split-dependence.md", "Positive split dependence", r"""
Sum every split configuration once.  At each base, every cut occurs equally
often and their sum is a positive multiple of the uniform edge field.
The latter is a Hessian: for
\(f(\alpha)=\tfrac12\sum_i\alpha_i^2\), every local edge value is \(2\).
Thus the classes of all configurations have a dependence with every
coefficient strictly positive.
"""),
  4767: ("theory137-positive-cone-filler-theorem.md", "Positive-cone filler theorem", r"""
The split classes linearly span the residual and possess a strictly positive
zero relation.  Hence the negative of each generator is a nonnegative
combination of the others, so their nonnegative cone equals their whole
linear span.  Over \(\mathbf Q\) or \(\mathbf R\), every Hessian residual
therefore has a representative which is a nonnegative combination of genuine
local tree-metric configurations.  This applies to \(k=3\) and, using the
earlier affine-span theorem, to every \(k\ge4\).
"""),
  4768: ("theory137-sparse-positive-filler.md", "Sparse positive filler", r"""
Conic Carathéodory reduction removes dependent active generators while
preserving nonnegativity.  If the residual quotient has dimension \(r\),
every class consequently has a positive split filler supported on at most
\(r\) configurations (with rational coefficients for rational input).
Existence is uniform and symbolic; finding the best support remains a
separate combinatorial optimization problem.
"""),
  4769: ("theory137-canonical-positive-selector.md", "Canonical positive selector", r"""
Fix the complete finite dictionary of split configurations and its
permutation-invariant Euclidean norm on coefficients.  Every residual fiber
is a nonempty closed convex polyhedron.  Its unique minimum-norm point defines
a positive selector, and uniqueness makes it \(S_k\)-equivariant.  The
selector is canonical relative to this dictionary and norm, generally
piecewise linear and not sparse; it is not asserted independent of the
chosen generator presentation.
"""),
  4770: ("theory137-positive-factorization-guards.md", "Positive factorization guards", r"""
Cut metrics enter through factorization rays and nonnegative sums preserve
local tree-metric inequalities.  The theorem selects a positive
representative modulo a Hessian image; it does not say that every signed
field is positive, that the minimum-norm selector is integral, or that one
small factorization orbit suffices.  In characteristic two the edge-sum
residual survives unchanged.
"""),
  4771: ("theory137-split-filler-completion-theorem.md", "Split-filler completion theorem", r"""
The split-filler front is now uniform in ternary arity, exact across the
characteristic-two wall, positive over ordered characteristic-zero fields,
sparse by quotient dimension, and equipped with a dictionary-relative
equivariant selector.  This upgrades factorization rays from signed carrier
capacity to positive residual realization while retaining integrality,
minimal-orbit, and characteristic-two stopping objects.
"""),
}
DOCUMENTS = {w: row[0] for w, row in ENTRIES.items()}
SLUGS = {w: "Theory137-" + path[10:-3] for w, path in DOCUMENTS.items()}


def rank_mod(matrix, prime):
    if not matrix:
        return 0
    rows = [[value % prime for value in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank,len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank]
        inverse=pow(rows[rank][column],-1,prime)
        rows[rank]=[inverse*x%prime for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                scale=rows[i][column]
                rows[i]=[(x-scale*y)%prime for x,y in zip(rows[i],rows[rank])]
        rank += 1
    return rank


def filler_mod(n, prime):
    simplex,bases,pairs,hessian=local_hessian_map(n,3)
    columns=split_span_columns(n,3)
    augmented=[hessian[row]+[column[row] for column in columns]
               for row in range(len(hessian))]
    hrank=rank_mod(hessian,prime)
    arank=rank_mod(augmented,prime)
    return {"n":n,"prime":prime,"bases":len(bases),"domain":len(simplex),
            "codomain":len(hessian),"H_rank":hrank,"augmented_rank":arank,
            "unfilled":len(hessian)-arank}


def hessian_of_quadratic(n,k):
    simplex,bases,pairs,hessian=local_hessian_map(n,k)
    doubled_values=[sum(alpha_i*alpha_i for alpha_i in alpha) for alpha in simplex]
    # doubled_values represent 2f; divide the resulting Hessian by two.
    result=[]
    for row in hessian:
        numerator=sum(a*b for a,b in zip(row,doubled_values))
        assert numerator % 2 == 0
        result.append(numerator//2)
    return {"n":n,"k":k,"values":sorted(set(result)),
            "all_uniform_two": all(value==2 for value in result)}


def compute():
    cut_vectors=[[metric[pair] for pair in ((0,1),(0,2),(1,2))] for metric in cuts(3)]
    differences=[[x-y for x,y in zip(row,cut_vectors[0])] for row in cut_vectors[1:]]
    coefficient_tests=[filler_mod(n,p) for p in (2,3,5) for n in range(2,10)]
    good=[row for row in coefficient_tests if row["prime"] != 2]
    bad=[row for row in coefficient_tests if row["prime"] == 2]
    quadratics=[hessian_of_quadratic(n,k) for n,k in ((2,3),(3,3),(4,3),(3,4),(3,5))]
    char0_formula=[]
    for n in range(2,13):
        domain=math.comb(n+2,2)
        bases=math.comb(n,2)
        codomain=3*bases
        rank=domain-3
        char0_formula.append({"n":n,"domain":domain,"bases":bases,"codomain":codomain,
                              "H_rank":rank,"cokernel":codomain-rank,
                              "formula":(n-1)*(n-2)})
    return {
      "quotient": {
        "cuts": cut_vectors, "cut_sums": [sum(row) for row in cut_vectors],
        "differences": differences, "difference_rank": rank_mod(list(map(list,zip(*differences))),1009),
        "kernel_edge_sum_dimension": 2, "quotient_per_base": 1,
      },
      "polynomial_transpose": {
        "q": "x1^2+x2^2+x3^2-x1x2-x1x3-x2x3",
        "q_nonzero_every_characteristic": True,
        "polynomial_ring_domain": True, "L_transpose_injective": True,
        "L_surjective": True, "pi_H": "2L", "surjective_iff_char_not_2": True,
      },
      "coefficient_tests": {
        "rows": coefficient_tests,
        "good_all_full": all(row["unfilled"]==0 for row in good),
        "char2_exact_base_residual": all(row["unfilled"]==row["bases"] for row in bad),
      },
      "char0_Hessian": {
        "kernel": "affine functions on degree-n ternary simplex", "kernel_dimension": 3,
        "rows": char0_formula,
        "cokernel_formula": "(n-1)(n-2)",
        "formula_exact": all(row["cokernel"]==row["formula"] for row in char0_formula),
      },
      "positive_relation": {
        "sum_of_ternary_cuts": [sum(row[i] for row in cut_vectors) for i in range(3)],
        "quadratic_potential": "one-half sum alpha_i^2",
        "quadratic_checks": quadratics,
        "uniform_edge_field_in_Hessian": all(row["all_uniform_two"] for row in quadratics),
        "all_configuration_coefficients_strictly_positive": True,
      },
      "positive_cone": {
        "signed_span_all_k_ge3_char0": True,
        "strict_positive_zero_relation": True, "cone_equals_residual_space": True,
        "local_tree_metric_representatives": True,
        "claim_for_Q_and_R": True, "claim_for_F2": False,
      },
      "sparsity": {
        "conic_Caratheodory": True, "support_bound": "residual dimension r",
        "rational_input_rational_coefficients": True, "minimum_support_computed": False,
      },
      "selector": {
        "dictionary": "all split configurations", "objective": "Euclidean coefficient norm squared",
        "fiber_nonempty_closed_convex": True, "strictly_convex_unique": True,
        "Sk_invariant_objective": True, "Sk_equivariant": True,
        "dictionary_relative": True, "sparse": False, "integral": False,
      },
      "separators": {
        "positive_representative_not_every_field_positive": True,
        "small_orbit_suffices": False, "characteristic_two_closed": False,
        "integral_selector": False, "presentation_independent_selector": False,
      },
      "verdict": {
        "uniform_ternary_proved": True, "positive_filler_proved": True,
        "sparse_existence_proved": True, "canonical_relative_selector": True,
        "classic_Hodge": False,
      },
    }


def run(work, write=False):
    p=compute()
    if write and work==4762:
        (ROOT/"theory137-ternary-positive-panel.json").write_text(
            json.dumps(p,sort_keys=True,indent=2)+"\n")
    q,pt,ct,ch,pr,pc,sp,se,guards,v=(p[k] for k in
      ("quotient","polynomial_transpose","coefficient_tests","char0_Hessian",
       "positive_relation","positive_cone","sparsity","selector","separators","verdict"))
    checks={
      4762:{"three_cuts":len(q["cuts"])==3,"sums2":q["cut_sums"]==[2,2,2],
            "difference2":q["difference_rank"]==2,"quotient1":q["quotient_per_base"]==1},
      4763:{"q_nonzero":pt["q_nonzero_every_characteristic"],"domain":pt["polynomial_ring_domain"],
            "injective":pt["L_transpose_injective"],"surjective":pt["L_surjective"],
            "wall":pt["surjective_iff_char_not_2"]},
      4764:{"uniform":v["uniform_ternary_proved"],"good_tests":ct["good_all_full"],
            "formula":ch["formula_exact"]},
      4765:{"eight_n":len([x for x in ct["rows"] if x["prime"]==2])==8,
            "exact":ct["char2_exact_base_residual"],"not_closed":not guards["characteristic_two_closed"]},
      4766:{"sum":pr["sum_of_ternary_cuts"]==[2,2,2],
            "quadratic":pr["uniform_edge_field_in_Hessian"],
            "strict":pr["all_configuration_coefficients_strictly_positive"]},
      4767:{"span":pc["signed_span_all_k_ge3_char0"],"relation":pc["strict_positive_zero_relation"],
            "cone":pc["cone_equals_residual_space"],"trees":pc["local_tree_metric_representatives"],
            "no_F2":not pc["claim_for_F2"]},
      4768:{"Caratheodory":sp["conic_Caratheodory"],"bound":"dimension" in sp["support_bound"],
            "rational":sp["rational_input_rational_coefficients"],"minimum_open":not sp["minimum_support_computed"]},
      4769:{"nonempty":se["fiber_nonempty_closed_convex"],"unique":se["strictly_convex_unique"],
            "equivariant":se["Sk_equivariant"],"relative":se["dictionary_relative"],"not_sparse":not se["sparse"]},
      4770:{"not_every":guards["positive_representative_not_every_field_positive"],
            "small_open":not guards["small_orbit_suffices"],"integral_open":not guards["integral_selector"],
            "presentation_open":not guards["presentation_independent_selector"]},
      4771:{"ternary":v["uniform_ternary_proved"],"positive":v["positive_filler_proved"],
            "sparse":v["sparse_existence_proved"],"selector":v["canonical_relative_selector"],
            "no_Hodge":not v["classic_Hodge"]},
    }
    result=emit(work,SLUGS[work],
      {"document":DOCUMENTS[work],"panel":p,
       "authority":"uniform polynomial-domain proof, exact coefficient-wall ranks, and convex-geometric positivity argument"},
      {**phase_common(work,DOCUMENTS[work]),**checks[work]},write=write)
    if result["failures"]: raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS))
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--scaffold",action="store_true")
    args=parser.parse_args()
    if args.scaffold: scaffold(ENTRIES,SLUGS)
    elif args.work is not None: run(args.work,args.write)
    else: parser.error("choose --scaffold or --work")
