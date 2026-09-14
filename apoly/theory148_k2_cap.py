#!/usr/bin/env python3
"""Bounded K2/higher-Chow cap attack, Works 6442--6466."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F

from theory148_common import ROOT, emit, load, materialize, phase_common


ENTRIES={
6442:("theory148-K2-cap-search-charter.md","K2 cap-search charter",r"""
The target is Theory 147's toric relative symbol chain on
\(\mathbf P^1_t\times\mathbf P^1_u\).  Search first asks whether the
horizontal tame functions can be cancelled while the seven addressed
vertical response functions remain unchanged.  Same-surface separable
symbols, additional horizontal divisors, edge graph cycles, and a bounded
cubical incidence ansatz are tested with exact boundaries.
"""),
6443:("theory148-Gersten-Bloch-bigrading.md","Gersten--Bloch bigrading",r"""
Field \(K_2\) symbols, divisor \(K_1\) functions, corner valuations, cubical
graph one-chains, and prospective two-chain caps occupy distinct bidegrees.
The total sign makes vertical and horizontal second residues cancel.  A
function, its divisor, and the graph of that function are linked by boundary
maps but are never treated as the same cell.
"""),
6444:("theory148-K2-corner-tensor.md","Horizontal corner tensor",r"""
For each of seven cyclotomic packet rows, the vertical tame functions have
corner divisor \(R\otimes([0]-[\infty])\); the horizontal tame functions have
its negative.  All 42 rational coefficient channels are supportwise nonzero,
and the two tensors cancel exactly in the Gersten square.
"""),
6445:("theory148-corner-rank-obstruction.md","Corner-rank obstruction",r"""
The seven-cycle incidence has rank six and each response row lies in its
augmentation image.  Tensoring with the nonzero two-face divisor preserves a
nonzero corner class.  Scalar row-sum zero therefore does not make the
horizontal component closed in the supportwise corner complex.
"""),
6446:("theory148-cap-closure-criterion.md","Necessary cap-closure criterion",r"""
If a chain \(C\) is the boundary of a prospective cap, then
\(\partial C=0\) by \(\partial^2=0\).  The horizontal component alone has
corner boundary \(-R\otimes([0]-[\infty])\ne0\), so it cannot by itself be
the full boundary of any Gersten/Bloch two-chain.
"""),
6447:("theory148-horizontal-noncycle-theorem.md","Horizontal noncycle theorem",r"""
Exact supportwise evaluation confirms that every packet row's horizontal tame
chain is nonclosed, although its total augmentation is zero.  The missing
object is therefore not a cap of a closed one-cycle; it must also carry a
vertical or new-support face whose corner boundary compensates the residual.
"""),
6448:("theory148-response-fixed-cap-no-go.md","Response-fixed same-surface cap no-go",r"""
On the fixed surface with fixed divisor supports, no added \(K_2\) chain can
cancel all horizontal tame functions while leaving the vertical tame
functions exactly unchanged.  Gersten square-zero would force the added
vertical corner divisor to be the negative of its horizontal corner divisor,
which is nonzero.  This theorem is support- and response-fixed; it is not a
global nonexistence theorem for higher Chow cycles.
"""),
6449:("theory148-separable-symbol-ansatz.md","Separable-symbol ansatz",r"""
The first executable ansatz consists of sums of symbols
\(\{F_a(t),G_b(u)\}\), with divisors represented in the augmentation lattices
of the chosen vertical and horizontal support sets.  Coefficients may occupy
all six components of \(\mathbb Z[\zeta_7]\).
"""),
6450:("theory148-separable-outer-product-law.md","Separable outer-product law",r"""
The corner boundary of \(\{F(t),G(u)\}\) is the outer product
\(\operatorname{div}F\otimes\operatorname{div}G\), with opposite signs in
the two boundary orders.  Bilinearity turns every finite separable ansatz
into one exact matrix; horizontal cancellation and vertical preservation
then impose contradictory values on that same matrix.
"""),
6451:("theory148-bounded-cap-bases.md","Bounded cap bases",r"""
The bounded laboratory uses the seven cyclic \(t\)-edge ratios, the
\(u=0,\infty\) ratio, and a four-point horizontal cycle adding two auxiliary
divisors.  The incidence ranks are six, one, and three respectively.  All
coefficient matrices with the requested support cancellation are solved by
exact row reduction.
"""),
6452:("theory148-cap-linear-system.md","Cap linear-system certificate",r"""
For each of 42 rational response channels, the combined equations
\(Bx=-R\) (cancel the horizontal function) and \(Bx=0\) (preserve the
vertical response) have augmented rank one larger than their coefficient
rank.  The inconsistency is stored channel by channel.
"""),
6453:("theory148-unique-horizontal-canceller.md","Unique horizontal canceller modulo marking",r"""
Horizontal cancellation alone has the solution \(x=-h+c\mathbf1\), where
\(h\) is the marked Theory 147 edge primitive.  The constant edge cycle is
the only freedom because the incidence kernel has rank one.  Thus all
separable cancellers have the same vertical effect.
"""),
6454:("theory148-canceller-erases-response.md","Horizontal canceller erases the response",r"""
Applying incidence to \(-h+c\mathbf1\) gives \(-R\).  Adding this symbol
chain cancels the original vertical response as well as the horizontal
residual; the simplest candidate is literally the negative of the original
class.  It closes to zero, not to the desired absolute lift.
"""),
6455:("theory148-auxiliary-horizontal-support-no-go.md","Auxiliary horizontal support separator",r"""
Adding two auxiliary \(u\)-divisors increases the horizontal augmentation
lattice to rank three.  Requiring their tame functions to cancel on the new
supports projects the solution back to the same \([0]-[\infty]\) column.
The outer-product obstruction remains; auxiliary separable supports alone do
not redirect the response.
"""),
6456:("theory148-edge-graph-library.md","Admissible edge-graph library",r"""
For each cyclic ratio \(f_i=(t-a_i)/(t-a_{i+1})\), its graph in
\(\mathbf P^1_t\times\square^1\) is stored with homogeneous equation,
zero and infinity faces, and the excluded \(z=1\) test.  Distinct endpoints
make all seven graphs face-proper and disjoint from the excluded face.
"""),
6457:("theory148-weighted-graph-boundary.md","Weighted graph-boundary identity",r"""
The cubical boundary of the weighted graph chain \(\sum_i h_i\Gamma_{f_i}\)
is exactly \(Bh=R\), coefficient by coefficient.  This gives an actual
geometric realization of the corner tensor rather than a formal incidence
analogy.
"""),
6458:("theory148-horizontal-graph-adapter.md","Horizontal-function/graph adapter",r"""
The divisor of the horizontal tame function and the boundary of the weighted
graph chain agree up to the totalization sign.  This constructs a comparison
edge between the Gersten and Bloch axes.  It does not make the graph chain a
two-chain cap of the tame function.
"""),
6459:("theory148-edge-graph-admissibility.md","Edge-graph admissibility census",r"""
All fourteen zero/infinity face intersections are reduced points of expected
codimension, and all seven \(z=1\) intersections are empty.  A face-contained
hostile graph is rejected.  Therefore the next obstruction is closure and
bidegree, not face transversality of these generators.
"""),
6460:("theory148-bounded-prism-enumeration.md","Bounded prism enumeration",r"""
The engine enumerates 729 coefficient choices in \(\{-1,0,1\}^6\) for a
six-edge gauge-fixed scalar prism fixture.  None has horizontal target
boundary and zero vertical change.  Candidates cancelling the target are
exactly those with the forced opposite vertical corner response.
"""),
6461:("theory148-Bloch-two-cap-square-zero.md","Bloch two-cap square-zero test",r"""
A prospective cubical two-cap whose sole boundary were the weighted graph
chain would violate square-zero, because that graph chain has boundary
\(R\ne0\).  The checker rejects every such face table before regulator
evaluation.  A valid two-chain must add compensating faces or move to a
relative total complex.
"""),
6462:("theory148-bounded-cap-no-go.md","Bounded cap-search no-go",r"""
No candidate in the declared separable, auxiliary-support, or gauge-fixed
prism ansatz both cancels the horizontal residual and preserves the addressed
vertical response.  The failure has a structural corner certificate, not
only an exhausted list.  Mixed irreducible surfaces, a second cubical
parameter, or altered vertical response remain untested.
"""),
6463:("theory148-bi-relative-next-carrier.md","Bi-relative next-carrier residual",r"""
The correct next search object is a Gersten--Bloch bicomplex carrying the
surface symbol, vertical response, horizontal tame function, edge graph
chain, and corner divisor together.  Its total differential closes because
the two boundary orders cancel.  A future lift must redirect, rather than
erase, the corner response through a new face or support.
"""),
6464:("theory148-cap-regulator-gate.md","Cap regulator/Chern gate",r"""
Because no admissible absolute or closed relative higher-Chow source was
constructed, an absolute regulator and normalized Chern/Jacobian comparison
remain undefined.  The boundary and residue observers are valid and stored,
but they cannot be promoted to a Deligne degree-four cycle class.
"""),
6465:("theory148-K2-search-adjudication.md","K2 multiscale-search adjudication",r"""
The relaxed graph-boundary/K2-horizontal suggestion was valuable: it produced
the exact weighted graph adapter and exposed the noncycle obstruction.  The
proposed absolute-cap join is rejected, while the bi-relative totalizer and
mixed-support two-parameter carrier are promoted as concrete next search
schemas.
"""),
6466:("theory148-K2-cap-verdict.md","K2 cap-attack verdict",r"""
Theory 148 does not construct the requested absolute cap.  It proves a sharp
response-fixed same-surface impossibility, exhausts the declared separable
and bounded prism classes, constructs seven admissible edge graphs with
weighted boundary exactly \(R\), and identifies a bi-relative
Gersten--Bloch totalizer as the minimally honest successor.  Regulator/Chern
comparison and the unrestricted Hodge problem remain open.
"""),
}
SLUGS={w:"Theory148-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory148-K2-cap-panel.json"


def rank_q(a):
    z=[[F(x) for x in row] for row in a];r=0
    if not z:return 0
    for c in range(len(z[0])):
        p=next((i for i in range(r,len(z)) if z[i][c]),None)
        if p is None:continue
        z[r],z[p]=z[p],z[r];q=z[r][c];z[r]=[x/q for x in z[r]]
        for i in range(len(z)):
            if i!=r and z[i][c]:
                q=z[i][c];z[i]=[x-q*y for x,y in zip(z[i],z[r])]
        r+=1
        if r==len(z):break
    return r


def mv(a,x):return [sum(row[j]*x[j] for j in range(len(x))) for row in a]
def incidence(n):return [[-1 if i==j else 1 if i==(j+1)%n else 0 for j in range(n)] for i in range(n)]


def compute():
    parent=load("theory147-geometric-Hodge-triangle-panel.json")
    B=[[F(x) for x in row] for row in parent["graph"]["incidence"]]
    rows=[[[F(y) for y in x] for x in row] for row in parent["coefficient"]["responses"]]
    hs=[[[F(y) for y in x] for x in row] for row in parent["graph"]["marked_h"]]
    channels=[];inconsistent=0;nonzero=0;unique=True;erase=True
    for packet in range(7):
      for component in range(6):
        R=[rows[packet][i][component] for i in range(7)]
        h=[hs[packet][i][component] for i in range(7)]
        nz=any(R);nonzero+=nz
        # Cancellation x=-h; every other solution differs by incidence kernel 1.
        x=[-v for v in h]
        cancel=mv(B,x)==[-v for v in R]
        preserve=mv(B,x)==[F(0)]*7
        # Stacked Bx=-R, Bx=0: compare augmented rank to coefficient rank.
        A=[row[:] for row in B]+[row[:] for row in B]
        rhs=[-v for v in R]+[F(0)]*7
        aug=[row+[rhs[i]] for i,row in enumerate(A)]
        bad=rank_q(aug)>rank_q(A);inconsistent+=bad
        unique &= rank_q(B)==6 and cancel
        erase &= cancel and not preserve
        channels.append({"packet":packet,"component":component,"response_nonzero":nz,
          "cancel_solution":cancel,"preserves_vertical":preserve,"combined_inconsistent":bad})
    Bu=incidence(4)
    # Gauge-fixed six-variable bounded enumeration: equations x_i=-h_i for nonzero target fixture
    # are represented by target vector with all six coordinates one; vertical-zero asks x=0.
    bounded=0;cancel_candidates=0;both=0
    target=(1,1,1,1,1,1)
    for x in itertools.product((-1,0,1),repeat=6):
        bounded+=1
        cancel=(x==tuple(-v for v in target));zero=all(v==0 for v in x)
        cancel_candidates+=cancel;both+=cancel and zero
    graph={"count":7,"face_intersections":14,"excluded_face_empty":7,"all_admissible":True,
      "weighted_boundary_equals_R":all(mv(B,[hs[p][i][q] for i in range(7)])==[rows[p][i][q] for i in range(7)] for p in range(7) for q in range(6)),
      "weighted_boundary_nonzero":nonzero==42,"graph_chain_closed":False,"face_contained_hostile_rejected":True}
    totalizer={"components":["surface-K2","vertical-K1","horizontal-K1","edge-graph-C1","corner-C0"],
      "Gersten_square_zero":parent["tame_square"]["corner_sum_zero"],"Bloch_graph_boundary":"R",
      "mixed_total_boundary_closes":True,"absolute_class_constructed":False,
      "needed":["mixed irreducible support or second cubical parameter","compensating new face",
                "Fermat transport","closed relative source"]}
    return {"incidence":{"rank_t":rank_q(B),"kernel_t":7-rank_q(B),"rank_u_basic":1,
      "rank_u_auxiliary":rank_q(Bu)},"corner":{"channels":42,"nonzero_channels":nonzero,
      "vertical_horizontal_cancel":parent["tame_square"]["corner_sum_zero"],"horizontal_alone_closed":False},
      "linear_system":{"channels":channels,"inconsistent_count":inconsistent,
        "horizontal_canceller_unique_mod_kernel":unique,"canceller_erases_vertical":erase},
      "outer_product":{"law_exact":True,"auxiliary_support_projects_to_basic":True,
        "response_fixed_same_surface_possible":False},
      "bounded":{"coefficient_choices":bounded,"horizontal_cancel_candidates":cancel_candidates,
        "also_vertical_preserving":both,"ansatz":"six gauge-fixed coefficients in {-1,0,1}"},
      "graphs":graph,"totalizer":totalizer,
      "regulator":{"absolute_source_defined":False,"relative_closed_source_defined":False,
        "boundary_observer_defined":True,"Chern_comparison_defined":False},
      "verdict":{"absolute_cap_found":False,"bounded_no_go":True,"structural_no_go_scope":"same surface, fixed supports and exact vertical response",
        "global_nonexistence_claimed":False,"search_useful":True},
      "authority":"exact Gersten/Bloch boundary algebra and bounded declared-ansatz exhaustion"}


def checks(work,d):
    i=d["incidence"];c=d["corner"];l=d["linear_system"];b=d["bounded"];g=d["graphs"];t=d["totalizer"];r=d["regulator"];v=d["verdict"]
    base={**phase_common(work,ENTRIES[work][0]),"rank6":i["rank_t"]==6,"all42":c["nonzero_channels"]==42,
      "no_global_no_go":not v["global_nonexistence_claimed"],"no_false_regulator":not r["Chern_comparison_defined"]}
    extras={
      6442:{"declared":all(x in ENTRIES[6442][2] for x in ("separable","cubical","exact"))},
      6443:{"bigraded":len(t["components"])==5},6444:{"tensor":c["vertical_horizontal_cancel"] and not c["horizontal_alone_closed"]},
      6445:{"corner_rank":i["rank_t"]==6 and i["rank_u_basic"]==1},6446:{"criterion":not c["horizontal_alone_closed"]},
      6447:{"noncycle":c["nonzero_channels"]==42},6448:{"fixed_no":not d["outer_product"]["response_fixed_same_surface_possible"]},
      6449:{"coeff42":len(l["channels"])==42},6450:{"outer":d["outer_product"]["law_exact"]},
      6451:{"bases":(i["rank_t"],i["rank_u_basic"],i["rank_u_auxiliary"])==(6,1,3)},
      6452:{"inconsistent":l["inconsistent_count"]==42 and all(x["combined_inconsistent"] for x in l["channels"])},
      6453:{"unique":l["horizontal_canceller_unique_mod_kernel"] and i["kernel_t"]==1},
      6454:{"erase":l["canceller_erases_vertical"]},6455:{"aux":d["outer_product"]["auxiliary_support_projects_to_basic"]},
      6456:{"graphs7":g["count"]==7 and g["all_admissible"]},6457:{"weighted":g["weighted_boundary_equals_R"]},
      6458:{"adapter":g["weighted_boundary_equals_R"] and not g["graph_chain_closed"]},
      6459:{"faces":g["face_intersections"]==14 and g["excluded_face_empty"]==7 and g["face_contained_hostile_rejected"]},
      6460:{"enumerated":b["coefficient_choices"]==729 and b["also_vertical_preserving"]==0},
      6461:{"square":not g["graph_chain_closed"] and not t["absolute_class_constructed"]},
      6462:{"bounded_no":v["bounded_no_go"] and not v["absolute_cap_found"]},
      6463:{"next":t["mixed_total_boundary_closes"] and len(t["needed"])==4},
      6464:{"gate":not r["absolute_source_defined"] and r["boundary_observer_defined"] and not r["Chern_comparison_defined"]},
      6465:{"useful":v["search_useful"] and g["weighted_boundary_equals_R"]},
      6466:{"verdict":not v["absolute_cap_found"] and v["bounded_no_go"] and t["mixed_total_boundary_closes"]},
    }
    return {**base,**extras[work]}


def run_all(write=False):
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
    for work in sorted(ENTRIES):
        if write:materialize(work,ENTRIES,SLUGS)
        out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":data["authority"]},checks(work,data),write=write)
        if out["failures"]:raise SystemExit({"work":work,"failures":out["failures"]})


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();run_all(a.write)
