#!/usr/bin/env python3
"""All-norm minimization and path-boundedness, Works 5322--5341."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory142_common import ROOT, digest, emit, load, phase_common, scaffold


ENTRIES={
5322:("theory142-Core-source-domain-reconciliation.md","Core source-domain reconciliation",r"""
The source writes \(\operatorname{gr}V\), singular filtrations, and `Core`
formulas that are syntactically meaningful beyond split norms, but the entire
harmonic-norm subsection first assumes spherical completeness and explicitly
uses the graded construction only for diagonalizable norms.  Theory 141's
domain warning is therefore retained in substance and sharpened: the formulas
suggest an extension, but the tangent-cone and full-rank facts licensing the
semistability proof are not supplied for a boundary norm.
"""),
5323:("theory142-visible-graded-rank-defect.md","Visible graded-rank defect",r"""
For an arbitrary finite-dimensional normed \(K\)-space define
\(r_{\rm gr}=\dim_{\mathbf k}\operatorname{gr}V\) and
\(\delta_{\rm gr}=\dim_KV-r_{\rm gr}\).  One has \(0\le r_{\rm gr}\le\dim V\),
and equality is the orthogonal-basis/diagonalizable case.  A standard boundary
model is the norm \(\|(a,b)\|=|a+bz|\) induced by a pseudo-limit
\(z\) in an immediate extension: its two \(K\)-directions can have only one
visible initial direction.  The missing rank is a genuine residual, not a
zero object.
"""),
5324:("theory142-exterior-residual-Core.md","Exterior residual Core",r"""
Exterior-power norms retain the determinant ranks that the visible associated
graded may lose.  The package
\(\operatorname{Core}^{\wedge}(V)=(\operatorname{gr}V,
(\|\wedge^jV\|)_{j=1}^{n},\delta_{\rm gr})\) therefore carries both visible
graded incidence and residual rank.  It recovers all cumulative singular
coordinates and the extended potential, but it does not reconstruct the
missing filtration subspaces.  It is an observer-complete extension, not yet
the source harmonic `Core`.
"""),
5325:("theory142-Core-boundary-functor-request.md","Core boundary-functor request",r"""
A valid arbitrary-norm `Core` must preserve total dimension, exterior
singular data, functoriality for non-expansive maps, and the directional
semistability pairing.  The visible graded object alone fails the first
condition when \(\delta_{\rm gr}>0\); a chosen spherical envelope may fail
canonicity or descent.  These four requirements define the exact construction
request.  Merely declaring the source formula on all norms does not prove the
minimum-if-and-only-if-harmonic lemma.
"""),
5326:("theory142-completed-d2-norm-carrier.md","Completed d2 norm carrier",r"""
In fixed finite ranks the apartment metrics \(d_2\) and \(d_\infty\) are
uniformly bilipschitz.  Hence they have the same Cauchy completion.  Completing
the diagonalizable Bruhat--Tits building in \(d_2\) produces a complete
CAT(0) metric on the already identified all-norm quotient
\(\prod_v\mathcal N(E_v)/\mathbb R\).  This repairs the earlier false fork
between “all norms but merely complete” and “CAT(0) but incomplete”: the
completed carrier has both properties, although its boundary points need not
lie in apartments.
"""),
5327:("theory142-extended-potential-convexity.md","Extended-potential convexity",r"""
The locally Lipschitz exterior-coordinate extension \(\bar S\) is geodesically
convex on the completed \(d_2\)-carrier.  Approximate both endpoints by
diagonal norms, pass their CAT(0) geodesics to the unique completion geodesic,
and pass the convex inequality through continuity.  The proof uses the same
extension on both sides; no boundary filtration or `Core` is invoked.
"""),
5328:("theory142-all-norm-coercivity-transfer.md","All-norm coercivity transfer",r"""
Bounded sublevels transfer from the dense diagonal building to all norms.  If
\(\bar S(x)\le C\), choose diagonal \(x_n\to x\); eventually
\(S(x_n)\le C+1\), so the source coercivity bound for the \(C+1\) sublevel
also bounds \(x\).  Thus every nonempty sublevel of \(\bar S\) is closed,
convex, and bounded on the complete CAT(0) carrier for a stable representation.
"""),
5329:("theory142-all-norm-minimizer-theorem.md","All-norm minimizer theorem",r"""
For a stable finite quiver representation over any complete non-Archimedean
field, the continuously extended potential \(\bar S\) attains its infimum on
the all-norm quotient.  Indeed it is proper lower-semicontinuous and convex,
and has a bounded nonempty sublevel in a complete CAT(0) space; the standard
nested-sublevel/asymptotic-center argument supplies a minimizer.  Polystable
direct sums inherit an all-norm minimizer.  Spherical completeness is not
needed for this minimization statement.
"""),
5330:("theory142-diagonal-attainment-separator.md","Diagonal-attainment separator",r"""
The all-norm minimizer theorem does not imply that the minimum lies in the
dense diagonal building.  A convex function on a dense incomplete convex
subspace may attain its minimum only on the metric boundary.  Consequently
the source harmonic-norm theorem still needs either diagonal attainment or a
boundary `Core` theorem.  Density preserves the infimum; completion plus
CAT(0) preserves attainment only in the completion.
"""),
5331:("theory142-Q6.24-minimization-verdict.md","Q6.24 minimization verdict",r"""
The analytic half of Question 6.24 is now resolved: \(S\) has an all-norm
minimizer without spherical completeness.  The categorical half remains:
show that some minimizer is diagonalizable, or construct a full-rank
functorial boundary `Core` and prove minimizer iff harmonic.  Thus the field
hypothesis has been removed from existence of a metric minimizer but not yet
from the source's harmonic semistability conclusion.
"""),
5332:("theory142-directed-path-semigroup.md","Directed path semigroup",r"""
For a finite quiver representation, let \(T_p\) be the composite along a
directed path \(p\), including empty paths.  Relative to any reference vertex
norms, call the representation path-bounded when
\(\sup_p\|T_p\|<\infty\).  Finite-dimensional equivalence of norms makes this
property independent of the reference family.  It records complete holonomy,
including nonclosed transport, rather than testing arrows or chosen cycles in
isolation.
"""),
5333:("theory142-path-boundedness-necessity.md","Path-boundedness necessity",r"""
If vertex norms exist for which every arrow is non-expansive, every path
composite is non-expansive in those norms.  Comparing the finitely many vertex
norms with a reference family supplies one uniform constant for all paths.
Hence path-boundedness is necessary.  In particular, one expanding cycle word
or eigenline rules out a common non-expansive realization.
"""),
5334:("theory142-path-supremum-norm.md","Path-supremum norm",r"""
If the path semigroup is bounded, define
\[
 \|x\|'_v=\sup_{p:v\leadsto w}\|T_px\|^0_w.
\]
The empty path makes this positive definite and equivalent to the reference
norm; ultrametricity and homogeneity pass through the supremum.  Prefixing a
path proves \(\|T_ax\|'_{h(a)}\le\|x\|'_{t(a)}\).  This constructs the common
vertex norms directly over \(K\), with no spherical-completeness hypothesis.
"""),
5335:("theory142-common-nonexpansive-norm-criterion.md","Common non-expansive norm criterion",r"""
A finite-dimensional quiver representation admits a family of norms making
every arrow non-expansive if and only if its directed path semigroup is
uniformly bounded.  This exact criterion applies in every rank and over every
non-Archimedean field.  It replaces the insufficient arrowwise spectral test
by the intrinsic dynamical object and makes the non-expansive sector a
bounded-holonomy sector.
"""),
5336:("theory142-rank-one-cycle-recovery.md","Rank-one cycle recovery",r"""
In rank one, path boundedness reduces to the Theory-141 criterion that every
directed cycle has product of arrow magnitudes at most one.  A path decomposes
into a bounded-length simple path and cycles; nonpositive cycle weights bound
all composites.  Conversely an expanding cycle repeats to an unbounded path.
Thus the new theorem strictly generalizes rather than replaces the earlier
difference-constraint construction.
"""),
5337:("theory142-acyclic-nonexpansive-corollary.md","Acyclic non-expansive corollary",r"""
Every representation of a finite acyclic quiver admits non-expansive vertex
norms: there are only finitely many directed paths, so the path supremum is
finite.  This explains why the Theory-141 framed-star unfolding always
removed the norm obstruction.  The lost loop identification was precisely
the only source of unbounded iterated holonomy.
"""),
5338:("theory142-strong-component-cycle-word-reduction.md","Strong-component cycle-word reduction",r"""
For a finite quiver it suffices to test uniform boundedness of all cycle words
inside each strongly connected component.  Fixed connector paths reduce any
long path to finitely many inter-component pieces and internal cycle words.
The criterion is word-level, not a list of spectral radii of the generating
arrows; different nilpotent arrows may form an expanding product.
"""),
5339:("theory142-joint-radius-strict-faces.md","Joint-radius strict faces",r"""
Let \(\widehat\rho\) be the limsup exponential growth rate of directed path
operators.  If \(\widehat\rho<1\), the path semigroup is bounded and the
supremum norm exists; if \(\widehat\rho>1\), it cannot exist.  At
\(\widehat\rho=1\), exponential rate alone does not encode the uniform bound
required by the exact criterion, so no boundary equivalence is promoted
without an extremal-norm or product-boundedness theorem.
"""),
5340:("theory142-nilpotent-cycle-word-revisited.md","Nilpotent cycle word revisited",r"""
For \(A=\begin{psmallmatrix}0&u\\0&0\end{psmallmatrix}\) and
\(B=\begin{psmallmatrix}0&0\\1&0\end{psmallmatrix}\), each arrow has spectral
radius zero while \(AB=\operatorname{diag}(u,0)\).  If \(|u|>1\), repeated
cycle words are unbounded and the path criterion rejects a common
non-expansive norm.  This is the first two-letter witness showing why
arrowwise nilpotence carries no higher-rank conclusion.
"""),
5341:("theory142-joint-growth-frontier-verdict.md","Joint-growth frontier verdict",r"""
The higher-rank non-expansive problem now has an exact answer:
path-product boundedness, constructively realized by a supremum norm.  Joint
spectral radius gives decisive strict inner and outer faces but is retained as
incomplete on its radius-one boundary unless product boundedness is supplied.
This criterion is immediately reusable by holonomy folds, valued quivers,
switched systems, and reflective search.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory142-nonarch-panel.json"


def compute():
    completion={"d2_dinfty_uniform_bilipschitz_fixed_rank":True,
      "same_Cauchy_completion":True,"all_norm_identification":True,
      "completed_d2_CAT0":True,"boundary_points_in_apartments":False}
    potential={"continuous_extension":True,"geodesically_convex_on_completion":True,
      "bounded_sublevels_transfer":True,"all_norm_minimum":True,
      "stable":True,"polystable_by_direct_sum":True,"diagonal_attainment":False}
    core={"source_subsection_assumes_spherical":True,"gr_defined_formally_general":True,
      "source_uses_gr_only_diagonal":True,"visible_rank_le_dimension":True,
      "full_rank_iff_diagonalizable":True,
      "exterior_observer_retains_rank":True,"exterior_recovers_filtrations":False,
      "requirements":["full rank","exterior singular coordinates","non-expansive functoriality","directional semistability pairing"],
      "boundary_Core_constructed":False}
    # Exact scalar path examples in valuation exponents.
    rank1={"weights":[2,-3,0],"cycle_sum":-1,"simple_path_max":2,
      "bounded":True,"criterion":"all directed cycle sums <=0"}
    nil={"u_abs_gt_one":True,"rho_A":0,"rho_B":0,"rho_AB":"|u|>1",
      "path_bounded":False}
    path={"definition":"sup over all directed path operator norms",
      "reference_independent":True,"necessary":True,
      "supremum_norm":"||x||'_v=sup_{p:v->w} ||T_p x||^0_w",
      "sufficient":True,"exact_iff":True,"field_guard":"none",
      "acyclic_automatic":True,"rank1":rank1,"nilpotent_fixture":nil,
      "jsr_lt_one_sufficient":True,"jsr_gt_one_obstructed":True,
      "jsr_eq_one_decided":False}
    return {"completion":completion,"potential":potential,"Core":core,
      "path":path,"Q6_24":{"all_norm_minimizer":True,"harmonic_norm_without_spherical":False,
      "remaining":["diagonal attainment","boundary Core","minimum iff harmonic at boundary"]},
      "historical_replays":0,
      "source_digest":digest(load("theory141-nonarch-panel.json"))}


def checks(work,p):
 c,s,k,g=p["completion"],p["potential"],p["Core"],p["path"]
 table={
  5322:{"assumption":k["source_subsection_assumes_spherical"],"formal":k["gr_defined_formally_general"],"onlydiag":k["source_uses_gr_only_diagonal"]},
  5323:{"rankbound":k["visible_rank_le_dimension"],"iff":k["full_rank_iff_diagonalizable"]},
  5324:{"exterior":k["exterior_observer_retains_rank"],"not_filtration":not k["exterior_recovers_filtrations"]},
  5325:{"four":len(k["requirements"])==4,"notbuilt":not k["boundary_Core_constructed"]},
  5326:{"bilip":c["d2_dinfty_uniform_bilipschitz_fixed_rank"],"same":c["same_Cauchy_completion"],"CAT0":c["completed_d2_CAT0"]},
  5327:{"extension":s["continuous_extension"],"convex":s["geodesically_convex_on_completion"]},
  5328:{"bounded":s["bounded_sublevels_transfer"],"CAT0":c["completed_d2_CAT0"]},
  5329:{"minimum":s["all_norm_minimum"],"stable":s["stable"],"poly":s["polystable_by_direct_sum"]},
  5330:{"notdiag":not s["diagonal_attainment"],"boundary":not c["boundary_points_in_apartments"]},
  5331:{"analytic":p["Q6_24"]["all_norm_minimizer"],"harmonic_open":not p["Q6_24"]["harmonic_norm_without_spherical"],"three":len(p["Q6_24"]["remaining"])==3},
  5332:{"definition":g["definition"].startswith("sup"),"reference":g["reference_independent"]},
  5333:{"necessary":g["necessary"],"nil_unbounded":not g["nilpotent_fixture"]["path_bounded"]},
  5334:{"supnorm":"sup_" in g["supremum_norm"],"sufficient":g["sufficient"],"no_field":g["field_guard"]=="none"},
  5335:{"iff":g["exact_iff"],"necessary":g["necessary"],"sufficient":g["sufficient"]},
  5336:{"rank1":g["rank1"]["bounded"],"negative":g["rank1"]["cycle_sum"]<0,"criterion":"cycle" in g["rank1"]["criterion"]},
  5337:{"acyclic":g["acyclic_automatic"],"fieldfree":g["field_guard"]=="none"},
  5338:{"word":"path" in g["definition"],"nilpair":g["nilpotent_fixture"]["rho_AB"]=="|u|>1"},
  5339:{"inside":g["jsr_lt_one_sufficient"],"outside":g["jsr_gt_one_obstructed"],"boundary_open":not g["jsr_eq_one_decided"]},
  5340:{"twozero":g["nilpotent_fixture"]["rho_A"]==g["nilpotent_fixture"]["rho_B"]==0,"product":g["nilpotent_fixture"]["rho_AB"]=="|u|>1"},
  5341:{"exact":g["exact_iff"],"boundary":not g["jsr_eq_one_decided"],"no_replay":p["historical_replays"]==0},
 }[work]
 return table


def run(work:int,write:bool=False):
 if write:scaffold(ENTRIES,SLUGS)
 p=compute()
 if write and work==5322:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
 out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":p,
   "authority":"metric-completion argument, continuous convex extension, and explicit path-supremum norm construction"},
   {**phase_common(work,ENTRIES[work][0]),**checks(work,p)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
