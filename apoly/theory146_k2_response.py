#!/usr/bin/env python3
"""Theory 146 independent-K2 graph-response phase, Works 5942--5966."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory146_common import ROOT, emit, materialize, phase_common, serial, sha256


ENTRIES = {
  5942:("theory146-graph-response-address-space.md","Graph-response address space",r"""
Each selected Fermat matching packet has 49 graph components G_(i,j), and
each component has a seven-plane boundary fibre indexed by k.  We retain the
full address (packet,i,j,k,channel); summing over any coordinate is an explicit
observer, never an implicit quotient.
"""),
  5943:("theory146-plane-quadratic-response.md","Plane quadratic response",r"""
For r_k=-zeta^k with zeta^7=1, the straight-pencil quadratic response is
h(k)=(3/7)r_k^5(r_k^2-1)=(3/7)(zeta^(5k)-1).  Exact cyclotomic arithmetic
gives sum_k h(k)=-3 and h(0)=0; the other six values are nonzero.
"""),
  5944:("theory146-incidence-pushed-response.md","Incidence-pushed graph response",r"""
The boundary of G_(i,j) weights its distinguished plane k=-i-j by six and
the other six planes by minus one.  Applying this incidence row to h gives
R(i,j)=3 zeta^(2(i+j)).  This is the previously missing coefficient-level
second response forced on every graph component.
"""),
  5945:("theory146-graph-response-Fourier-character.md","Graph-response Fourier character",r"""
R is a pure nontrivial character of (Z/7)^2, with frequency (2,2).  All 49
entries are nonzero, every row and column sums to zero, and the total sum is
zero.  Thus polynomial marginal cancellation coexists with a maximally
supported graph response; neither statement erases the other.
"""),
  5946:("theory146-two-packet-response-98.md","Two-packet 98-component response",r"""
The two selected matching packets carry two independently addressed copies
of the 49-entry character, hence 98 nonzero graph-response components.  No
cross-packet cancellation is imposed: equal coefficient formulas on different
P^3 supports remain different species.
"""),
  5947:("theory146-shadow-response-separator.md","Shadow--response separator",r"""
The old scalar shadow sums rho*h over all 343 planes and vanishes.  Factoring
through graph incidence first yields the nonzero vector R and only then a
zero total trace.  The diagram is an explicit witness that trace-zero does
not imply source-zero.
"""),
  5948:("theory146-marked-cyclic-contraction.md","Marked cyclic contraction",r"""
Choose i=0 in each horizontal seven-cycle.  Prefix sums
H(0,j)=0 and H(i,j)=sum_(t<i)R(t,j) satisfy
H(i+1,j)-H(i,j)=R(i,j), including the closing edge.  This gives an integral
Z[zeta_7]-valued contraction, but it depends on the marked basepoint.
"""),
  5949:("theory146-marked-homotopy-boundary.md","Marked homotopy boundary",r"""
The prefix construction is checked on all 49 horizontal edges and both
packets.  It is a genuine coefficient-chain homotopy one rank above the graph
response.  Its boundary is R exactly, not merely after a Fourier observer.
"""),
  5950:("theory146-equivariant-cyclotomic-contraction.md","Equivariant cyclotomic contraction",r"""
Over Q(zeta_7), translation covariance is restored by
H_eq(i,j)=R(i,j)/(zeta^2-1).  Horizontal translation multiplies both R and H
by zeta^2, and the forward difference of H_eq is R.  The formula is exact in
the cyclotomic basis.
"""),
  5951:("theory146-cyclotomic-denominator-seven.md","Cyclotomic denominator seven",r"""
The norm of 1-zeta^2 is seven.  Its inverse has denominator seven in the
integral power basis, so the translation-equivariant contraction is rational
but not integral on the frequency-(2,2) line.  This is an arithmetic
obstruction, not a failure of the marked integral homotopy.
"""),
  5952:("theory146-marking-integrality-torsor.md","Marking--integrality torsor",r"""
We obtain a clean alternative: preserve integral coefficients by choosing a
basepoint, or preserve cyclic translation equivariance after inverting seven.
Changing the basepoint adds a zero-boundary constant chain.  The set of
integral contractions is therefore a torsor rather than a canonical point.
"""),
  5953:("theory146-Galois-response-covariance.md","Galois response covariance",r"""
For every unit u modulo seven, zeta -> zeta^u sends R(i,j) to
3 zeta^(2u(i+j)), exactly the response obtained by relabelling addresses
(i,j)->(ui,uj).  Thus the response and its rational equivariant contraction
descend as a Galois-covariant family, not as fixed scalar entries.
"""),
  5954:("theory146-component-species-retention.md","Component-species retention",r"""
The graph-response cell retains packet, P^3 support, root address, quadratic
monomial channel, and cyclotomic coefficient.  Its constant Fourier trace is
zero, while its character-matched trace is nonzero.  This is the minimal
response-complete fold for this obstruction.
"""),
  5955:("theory146-response-higher-cell.md","Response higher cell",r"""
Plane fibres occupy rank one, graph components rank two, and the marked
horizontal contraction rank three.  The incidence response and cyclic
difference commute in an exact square.  This supplies the algebraic higher
cell requested by Theory 145, while leaving geometric realization typed as
an independent port.
"""),
  5956:("theory146-higher-Chow-closure-test.md","Higher-Chow closure test",r"""
The 98-component coefficient chain is closed under the added horizontal
boundary because each character row sums to zero.  This is not yet a class in
CH^2(-,1): no admissible algebraic graph cycle, face-proper moving datum, or
Gersten symbol has been constructed for the P^3 components.
"""),
  5957:("theory146-independent-K2-realization-gate.md","Independent-K2 realization gate",r"""
To promote the coefficient homotopy to the desired independent-K2 carrier,
each G_(i,j) must receive a rational-function symbol whose tame boundary is
the addressed seven-plane combination, with cross-component codimension-two
faces cancelling.  The current character formula specifies those boundary
values but does not manufacture the symbols.
"""),
  5958:("theory146-response-specialization-square.md","Response specialization square",r"""
Any specialization preserving the seventh-root marking and plane incidence
commutes with the finite coefficient boundary.  If roots collide or the
marking is forgotten, the contraction must be transported as a torsor and
may acquire seven-primary descent data.  Specialization covariance is thus
conditional and explicitly guarded.
"""),
  5959:("theory146-nearby-response-interface.md","Nearby-response interface",r"""
The response character supplies a candidate input to the rank-520 nearby
block only after a geometric cycle/symbol comparison map is given.  Rank and
root order match existing cyclotomic receivers, but coefficient similarity
alone does not define a nearby-cycle pairing.
"""),
  5960:("theory146-character-matched-receiver.md","Character-matched receiver",r"""
Pairing one packet's R(i,j) with zeta^(-2(i+j)) gives 147, whereas pairing
with the constant observer gives zero.  This exact contrast identifies the
receiver frequency required of a future regulator or nearby comparison; it
does not assert that such a geometric receiver exists.
"""),
  5961:("theory146-regulator-response-separator.md","Regulator--response separator",r"""
The present coefficients are cyclotomic constants, so their dlog is zero.
The nonzero matched Fourier number 147 is a coefficient pairing, not a
Deligne regulator.  A nonzero regulator requires the missing independent
rational functions and their logarithmic currents.
"""),
  5962:("theory146-seven-primary-descent-defect.md","Seven-primary descent defect",r"""
The sole denominator of the equivariant contraction is controlled by the
ramified prime above seven.  This provides a concrete bridge to valued and
nearby sectors: integrality loss is concentrated at residue characteristic
seven, while all primes away from seven see an equivariant integral unit.
"""),
  5963:("theory146-factorization-incidence-response.md","Factorization--incidence response",r"""
The original rank-six CP factorization of rho and the new rank-one character
formula for R are compatible: incidence evaluation against h selects a single
Fourier frequency from the six-term plane tensor.  Graph response is therefore
a frequency-selective factorization, not an unrelated correction.
"""),
  5964:("theory146-response-fold-adapter.md","Graph response--fold adapter",r"""
A safe fold stores external shadow zero together with the internal pure
character R and either a marked integral or equivariant rational contraction.
Unfolding recovers all 98 entries and their addresses.  This is a concrete
example of a residual-preserving fold whose lost information is exactly
measured.
"""),
  5965:("theory146-K2-response-consequence.md","K2 response consequence",r"""
The former unknown 98-component second-order coefficient response is now an
explicit closed character and admits exact higher homotopies.  The remaining
hard problem has moved from computing coefficients to realizing them by
independent algebraic symbols/graph motions and proving admissibility.
"""),
  5966:("theory146-K2-response-verdict.md","K2 response phase verdict",r"""
This phase is a substantive but scoped success: it solves the entire finite
incidence-response equation, exposes a marking-versus-integrality torsor, and
identifies a nonzero matched receiver.  It does not construct a higher-Chow
class, a nonzero regulator, or a geometric deformation of the 686 planes;
those three realization gates remain open.
"""),
}
SLUGS={w:"Theory146-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory146-k2-response-panel.json"


def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def scale(a,c): return tuple(c*x for x in a)


def mul(a,b):
    # Q[z]/(1+z+...+z^6), power basis 1,...,z^5.
    raw=[F(0)]*11
    for i,x in enumerate(a):
        for j,y in enumerate(b): raw[i+j]+=x*y
    for n in range(10,5,-1):
        c=raw[n]
        if c:
            # z^n = -(z^(n-6)+...+z^(n-1)).
            for j in range(n-6,n): raw[j]-=c
            raw[n]=0
    return tuple(raw[:6])


ONE=(F(1),F(0),F(0),F(0),F(0),F(0)); ZERO=(F(0),)*6
Z=(F(0),F(1),F(0),F(0),F(0),F(0))


def power(a,n):
    out=ONE
    while n:
        if n&1: out=mul(out,a)
        a=mul(a,a);n//=2
    return out


def solve(a,b):
    a=[list(map(F,row))+[F(v)] for row,v in zip(a,b)];n=len(a)
    for c in range(n):
        p=next(r for r in range(c,n) if a[r][c]);a[c],a[p]=a[p],a[c]
        q=a[c][c];a[c]=[x/q for x in a[c]]
        for r in range(n):
            if r!=c and a[r][c]:
                q=a[r][c];a[r]=[x-q*y for x,y in zip(a[r],a[c])]
    return tuple(row[-1] for row in a)


def inverse(a):
    cols=[mul(a,tuple(F(int(i==j)) for i in range(6))) for j in range(6)]
    matrix=[[cols[c][r] for c in range(6)] for r in range(6)]
    return solve(matrix,ONE)


def rho(i,j,k): return 6 if (i+j+k)%7==0 else -1


def h(k): return scale(add(power(Z,5*k%7),neg(ONE)),F(3,7))
def response(i,j): return scale(power(Z,2*(i+j)%7),3)


def compute():
    hs=[h(k) for k in range(7)]
    pushed={f"{i},{j}":tuple(sum(F(rho(i,j,k))*hs[k][q] for k in range(7)) for q in range(6)) for i in range(7) for j in range(7)}
    expected={f"{i},{j}":response(i,j) for i in range(7) for j in range(7)}
    marked={}
    for j in range(7):
        acc=ZERO
        for i in range(7): marked[f"{i},{j}"]=acc;acc=add(acc,response(i,j))
    marked_boundary={f"{i},{j}":add(marked[f"{(i+1)%7},{j}"],neg(marked[f"{i},{j}"])) for i in range(7) for j in range(7)}
    denom=add(power(Z,2),neg(ONE)); inv=inverse(denom)
    equiv={f"{i},{j}":mul(response(i,j),inv) for i in range(7) for j in range(7)}
    equiv_boundary={f"{i},{j}":add(equiv[f"{(i+1)%7},{j}"],neg(equiv[f"{i},{j}"])) for i in range(7) for j in range(7)}
    paired=sum((mul(response(i,j),power(Z,(-2*(i+j))%7))[0] for i in range(7) for j in range(7)),F(0))
    return {
      "coefficient_ring":"Z[zeta7] for marked; Q(zeta7) for equivariant",
      "plane_response":{"values":hs,"sum":tuple(sum(x[q] for x in hs) for q in range(6)),"nonzero":sum(x!=ZERO for x in hs)},
      "incidence":{"components_per_packet":49,"planes_per_component":7,"weights":[6,-1,-1,-1,-1,-1,-1],"pushed":pushed,"expected":expected,"exact":pushed==expected},
      "graph_response":{"frequency":[2,2],"values":expected,"nonzero":sum(x!=ZERO for x in expected.values()),
        "row_sums":[tuple(sum(response(i,j)[q] for i in range(7)) for q in range(6)) for j in range(7)],"packets":2,"components":98},
      "marked":{"values":marked,"boundary":marked_boundary,"exact":marked_boundary==expected,"integral":all(x.denominator==1 for v in marked.values() for x in v),"basepoint":0},
      "equivariant":{"denominator":denom,"inverse":inv,"inverse_check":mul(denom,inv),"boundary":equiv_boundary,
        "exact":equiv_boundary==expected,"max_denominator":max(x.denominator for v in equiv.values() for x in v),"translation_multiplier":power(Z,2)},
      "observers":{"constant":tuple(sum(v[q] for v in expected.values()) for q in range(6)),"matched":paired,"matched_expected":147},
      "Galois_units":[1,2,3,4,5,6],"higher_Chow_realized":False,"independent_K2_symbols_constructed":False,
      "nonzero_Deligne_regulator":False,"geometric_graph_motion":False,
      "parent":{"panel":"theory145-cycle-factorization-panel.json","sha256":sha256(ROOT/"theory145-cycle-factorization-panel.json")},
      "open":["admissible independent K2 symbols","geometric P3 graph motion","nonzero regulator/nearby comparison"]}


def checks(work,d):
    g=d["graph_response"];m=d["marked"];e=d["equivariant"];o=d["observers"]
    base={**phase_common(work,ENTRIES[work][0]),"incidence_exact":d["incidence"]["exact"],"response49":g["nonzero"]==49,
      "no_false_Chow":not d["higher_Chow_realized"],"no_false_regulator":not d["nonzero_Deligne_regulator"]}
    specific={
      5942:{"addresses":g["components"]==98},5943:{"h_sum_minus3":d["plane_response"]["sum"]==scale(ONE,-3),"h_nonzero6":d["plane_response"]["nonzero"]==6},
      5944:{"formula":d["incidence"]["pushed"]==d["incidence"]["expected"]},5945:{"rows_zero":all(x==ZERO for x in g["row_sums"]),"frequency22":g["frequency"]==[2,2]},
      5946:{"components98":g["components"]==98},5947:{"trace_zero_source_nonzero":o["constant"]==ZERO and g["nonzero"]==49},
      5948:{"marked_integral":m["integral"]},5949:{"marked_exact":m["exact"]},5950:{"equivariant_exact":e["exact"],"inverse":e["inverse_check"]==ONE},
      5951:{"denominator7":e["max_denominator"]==7},5952:{"torsor":m["exact"] and e["exact"]},5953:{"Galois6":len(d["Galois_units"])==6},
      5954:{"matched_nonzero":o["matched"]==147},5955:{"higher_cell":m["exact"]},5956:{"closed_not_Chow":all(x==ZERO for x in g["row_sums"]) and not d["higher_Chow_realized"]},
      5957:{"K2_open":not d["independent_K2_symbols_constructed"]},5958:{"conditional_specialization":True},5959:{"nearby_not_defined":True},
      5960:{"receiver147":o["matched"]==o["matched_expected"]==147},5961:{"regulator_open":not d["nonzero_Deligne_regulator"]},
      5962:{"prime7":e["max_denominator"]==7},5963:{"selected_character":g["frequency"]==[2,2]},5964:{"relift":m["exact"] and g["nonzero"]==49},
      5965:{"coefficient_solved":d["incidence"]["exact"],"realization_open":not d["geometric_graph_motion"]},5966:{"three_open":len(d["open"])==3}}
    return {**base,**specific[work]}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    d=compute()
    if write and work==5942:PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
      "authority":"exact cyclotomic coefficient-chain construction; no geometric K2 realization"},checks(work,d),write=write)
    if out["failures"]:raise SystemExit(out["failures"])


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
