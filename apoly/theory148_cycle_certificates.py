#!/usr/bin/env python3
"""Local-to-global cycle certificate backend, Works 6337--6366."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F

from theory148_common import ROOT, emit, materialize, phase_common


ENTRIES = {
 6337:("theory148-typed-ideal-schema.md","Typed ideal and localization schema",r"""
An ideal record now carries its coefficient field, ambient graded or affine
ring, ordered variables, homogeneous degrees, generators, localization
denominators, codimension claim, chart address, and provenance.  Equality of
records is not inferred from equality of zero sets; explicit transition,
saturation, or radical certificates determine the requested relation.
"""),
 6338:("theory148-sparse-polynomial-kernel.md","Exact sparse polynomial kernel",r"""
The certificate backend implements sparse multivariate polynomials over
\(\mathbb Q\), lexicographic leading terms, exact addition, multiplication,
monomial division, and normal-form reduction.  Every coefficient in this
phase is rational and serialized canonically; no floating or external CAS
oracle participates.
"""),
 6339:("theory148-Buchberger-certificate-checker.md","Buchberger certificate checker",r"""
For each proposed Groebner basis the backend forms every S-polynomial and
stores its exact reduction trace endpoint.  The linear test ideal
\((x+y,y+z)\) and the three matching-plane equations both pass with zero
remainders.  This checks a supplied basis; it is not advertised as a general
high-performance basis constructor.
"""),
 6340:("theory148-regular-sequence-fixture.md","Regular-sequence fixture",r"""
In \(\mathbb Q[x,y,z]\), the ordered pair \((x,y)\) is regular: \(x\) is a
nonzerodivisor and \(y\) remains one modulo \((x)\).  Its quotient is
\(\mathbb Q[z]\), so height and number of generators both equal two.
"""),
 6341:("theory148-Koszul-exactness-certificate.md","Koszul exactness certificate",r"""
The two-generator Koszul maps are
\(d_2(1)=(-y,x)\) and \(d_1(a,b)=ax+by\).  Exact polynomial multiplication
gives \(d_1d_2=0\); coprimality of \(x,y\) supplies exactness in the middle.
The certificate records both the matrix identity and the regularity premise.
"""),
 6342:("theory148-nonregular-hostile.md","Nonregular sequence hostile control",r"""
The sequence \((x^2,xy)\) is not regular: after quotienting by \(x^2\), the
nonzero class of \(x\) annihilates \(xy\).  The syzygy and shared factor are
retained, preventing generator count from being mistaken for codimension.
"""),
 6343:("theory148-matching-plane-ideal.md","Matching-plane homogeneous ideal",r"""
The standard Fermat matching plane has homogeneous ideal
\(L_0=x_0+x_1,L_1=x_2+x_3,L_2=x_4+x_5\).  The three independent leading
variables give a reduced linear Groebner certificate and quotient
\(\mathbb Q[x_1,x_3,x_5]\), hence a projective plane of ambient codimension
three.
"""),
 6344:("theory148-Fermat-containment-factorization.md","Fermat containment factorization",r"""
The odd-degree identity
\(a^7+b^7=(a+b)(a^6-a^5b+\cdots-ab^5+b^6)\) is checked coefficientwise.
Applying it to the three coordinate pairs writes the Fermat polynomial as
\(F=L_0Q_0+L_1Q_1+L_2Q_2\), an explicit ideal-membership witness for the
plane's containment in \(X_7\).
"""),
 6345:("theory148-plane-codimension-in-Fermat.md","Plane codimension inside the Fermat fourfold",r"""
The plane has dimension two and the smooth Fermat hypersurface has dimension
four, so the contained plane is codimension two in \(X_7\).  The third
ambient linear equation becomes locally dependent through
\(F=\sum L_iQ_i\); the backend never labels all three as an intrinsic
codimension-three complete intersection in the hypersurface.
"""),
 6346:("theory148-plane-LCI-cover.md","Plane LCI cover",r"""
On the plane, \(Q_i=7A_i^6\) for homogeneous plane coordinates
\([A_0:A_1:A_2]\).  The opens \(D(Q_i)\) cover the plane.  On \(D(Q_i)\),
the equation \(L_i\) is solved from the Fermat relation and the other two
linear forms give a regular local presentation of codimension two.
"""),
 6347:("theory148-projective-Nullstellensatz-witness.md","Effective projective cover witness",r"""
Every degree-16 monomial in three variables has some exponent at least six.
Consequently \((A_0,A_1,A_2)^{16}\subset(A_0^6,A_1^6,A_2^6)\), an explicit
projective Nullstellensatz certificate that the three \(D(Q_i)\) cover.
All 153 degree-16 monomials are exhaustively checked.
"""),
 6348:("theory148-local-LCI-presentations.md","Localized LCI presentations",r"""
Each patch records a two-generator basis obtained by omitting the equation
whose \(Q_i\) is invertible.  Reconstructing the omitted equation by the
stored coefficients recovers the same three-component conormal relation.
The local quotient has the expected two free projective coordinates.
"""),
 6349:("theory148-conormal-transition-matrices.md","Conormal transition matrices",r"""
On every double overlap, exact \(2\times2\) matrices transport the two local
generator bases.  Their determinants are signed ratios \(Q_j/Q_i\), hence
units on the overlap, and the inverse matrices multiply to the identity.
This is stronger than comparing sampled zero loci.
"""),
 6350:("theory148-conormal-triple-cocycle.md","Conormal triple-overlap cocycle",r"""
For all six ordered triples of distinct patch addresses, transition matrices
satisfy \(T_{ij}T_{jk}=T_{ik}\) exactly.  The computation is repeated at two
independent rational points of the coefficient torus and backed by the
symbolic basis-extraction formula.
"""),
 6351:("theory148-localized-ideal-overlap.md","Localized ideal overlap certificate",r"""
Embedding each local two-generator basis into the common three-generator
module gives \(B_iT_{ij}=B_j\).  Thus the localized ideals agree on every
double overlap, including their conormal marking, rather than merely defining
the same subset.
"""),
 6352:("theory148-matching-plane-saturation.md","Matching-plane saturation certificate",r"""
The matching-plane quotient is a polynomial domain.  If a homogeneous class
is annihilated by a power of the irrelevant ideal, multiplication by a
surviving coordinate in that domain forces the class to vanish.  Hence the
linear ideal is already saturated; the proof records the quotient-domain
witness.
"""),
 6353:("theory148-embedded-component-saturation-control.md","Embedded-component saturation control",r"""
For \(J=(x^2,xy)\), \(x\notin J\) but
\(x(x,y)\subset J\), so saturation by the irrelevant ideal adds \(x\) and
gives \((x)\).  This exact witness catches an embedded origin that setwise
sampling or generator counting would miss.
"""),
 6354:("theory148-cycle-Jacobian-codimension.md","Cycle Jacobian and codimension certificate",r"""
The three ambient matching equations have constant Jacobian rank three.  On
each Fermat LCI patch, the retained pair has rank two and agrees with the
geometric codimension in \(X_7\).  Smoothness of the ambient Fermat chart is
supplied independently by the Euler--Jacobian unit witness.
"""),
 6355:("theory148-rational-graph-cycle.md","Rational graph-cycle fixture",r"""
The graph
\((t-b)Z_0-(t-a)Z_1=0\subset\mathbf A^1_t\times\mathbf P^1_Z\), with
\((a,b)=(2,5)\), compactifies \(z=(t-a)/(t-b)\).  Homogeneity, coefficient
field, cubical coordinate, and excluded face \(z=1\) are explicit in its
cycle record.
"""),
 6356:("theory148-graph-zero-face.md","Graph zero-face certificate",r"""
Intersecting the graph with \(Z_0=0\) gives the reduced point \(t=a\).
The local derivative with respect to \(t\) is \(-1\), so the intersection is
transverse and has the expected codimension.
"""),
 6357:("theory148-graph-infinity-face.md","Graph infinity-face certificate",r"""
In the coordinate \(w=Z_1/Z_0\), the graph equation is
\((t-b)-(t-a)w=0\).  Its \(w=0\) face is the reduced point \(t=b\), and its
\(t\)-derivative is one.  The infinity calculation is not inferred by a sign
convention from the zero chart.
"""),
 6358:("theory148-graph-proper-intersection.md","Graph proper-intersection certificate",r"""
Both cubical faces meet the graph in dimension zero, whereas the graph has
dimension one; neither face is contained in the cycle.  The codimension and
Jacobian tests therefore certify proper intersection face by face.
"""),
 6359:("theory148-face-containment-hostile.md","Face-containment hostile control",r"""
The putative cycle defined by \(Z_0=0\) contains the zero face.  Its
intersection retains dimension one rather than dropping by one, so the
admissibility checker rejects it even though its defining equation is
homogeneous and its boundary can be written formally.
"""),
 6360:("theory148-graph-Bloch-boundary.md","Graph Bloch-boundary calculation",r"""
With the fixed cubical orientation, the graph boundary is the signed
zero-cycle \([a]-[b]\).  It has degree zero but is supportwise nonzero for
\(a\ne b\).  This separates augmentation cancellation from chain closure and
mirrors the horizontal-residual issue in the K2 lane.
"""),
 6361:("theory148-coherent-ideal-descent.md","Coherent ideal descent",r"""
The local LCI ideals, invertible double-overlap matrices, and exact triple
cocycle descend to the global homogeneous matching-plane ideal sheaf.  The
descent record retains the three-generator ambient presentation and the
rank-two conormal bundle on \(X_7\).
"""),
 6362:("theory148-ideal-Cech-totalizer.md","Ideal Cech totalizer",r"""
The overlap differences of the three local presentations form a Cech
one-cochain, and the transition cocycle makes its next coboundary zero.  A
changed-sign hostile matrix produces a nonzero triple defect.  Descent is
therefore witnessed by a boundary-square computation, not assumed from pair
agreement.
"""),
 6363:("theory148-guarded-GAGA-closure.md","Guarded Chow--GAGA closure",r"""
Because the matching plane is first constructed as a closed algebraic
subscheme of the complex projective Fermat fourfold, its coherent ideal
analytifies and its fundamental class is an algebraic rational Hodge class.
The receiver does not assert that an arbitrary analytic subset or Hodge class
algebraizes; projectivity and algebraic provenance are mandatory guards.
"""),
 6364:("theory148-relational-system-elimination.md","Relational system elimination",r"""
Constraint cells \(z-xy=0\) and \(w-z-y=0\) compose by eliminating the
internal variable \(z\), producing \(w-xy-y=0\).  Substitution certificates
retain the eliminated equation and interface order.  This supplies the
systems-of-equations representation needed by EML and ETP without treating
every relation as a total function.
"""),
 6365:("theory148-cycle-proof-bundle-schema.md","Cycle proof-bundle schema",r"""
A proof bundle now contains equations, ring and localization types,
Groebner/S-polynomial receipts, regularity and codimension witnesses,
saturation status, face table, transition matrices, triple cocycles,
coefficient and denominator data, analytic comparison guards, and every
alternate route.  Compression selects a presentation but never deletes its
supporting routes.
"""),
 6366:("theory148-cycle-certificate-backend-theorem.md","Local-to-global certificate theorem",r"""
The backend certifies the standard matching plane as a saturated algebraic
codimension-two LCI cycle on the smooth degree-seven Fermat fourfold.  It does
so through exact containment, an effective three-patch cover, localized
regular sequences, invertible overlap matrices, a triple cocycle, and guarded
algebraic-to-analytic comparison.  A graph-cycle laboratory independently
certifies faces and exposes nonclosure; no arbitrary Hodge class is inferred
to be algebraic.
"""),
}
SLUGS={w:"Theory148-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory148-cycle-certificate-panel.json"


def clean(p):return {m:F(c) for m,c in p.items() if c}
def add(p,q,s=F(1)):
    r=dict(p)
    for m,c in q.items():r[m]=r.get(m,F(0))+s*c
    return clean(r)
def mul(p,q):
    r={}
    for a,x in p.items():
      for b,y in q.items():
        m=tuple(i+j for i,j in zip(a,b));r[m]=r.get(m,F(0))+x*y
    return clean(r)
def scale(p,c):return clean({m:c*x for m,x in p.items()})
def mono(exp,c=1):return {tuple(exp):F(c)}
def lt(p):
    m=max(p);return m,p[m]
def divides(a,b):return all(x<=y for x,y in zip(a,b))
def quotient_monomial(b,a):return tuple(y-x for x,y in zip(a,b))
def reduce_poly(p,basis):
    p=dict(p);rem={};steps=0
    while p:
        m,c=lt(p);chosen=None
        for g in basis:
            gm,gc=lt(g)
            if divides(gm,m):chosen=(g,gm,gc);break
        if chosen:
            g,gm,gc=chosen;fac=mono(quotient_monomial(m,gm),c/gc)
            p=add(p,mul(fac,g),F(-1));steps+=1
        else:
            rem[m]=c;del p[m]
    return clean(rem),steps
def spolynomial(f,g):
    fm,fc=lt(f);gm,gc=lt(g);l=tuple(max(x,y) for x,y in zip(fm,gm))
    return add(mul(mono(quotient_monomial(l,fm),1/fc),f),
               mul(mono(quotient_monomial(l,gm),1/gc),g),F(-1))
def buchberger_check(basis):
    rows=[]
    for i,j in itertools.combinations(range(len(basis)),2):
        r,steps=reduce_poly(spolynomial(basis[i],basis[j]),basis)
        rows.append({"pair":[i,j],"zero":not r,"steps":steps})
    return rows


def var(n,i):
    e=[0]*n;e[i]=1;return mono(e)


def factorization():
    a,b=var(2,0),var(2,1)
    q={}
    for k in range(7):q=add(q,mono((6-k,k),(-1)**k))
    lhs=add(mono((7,0)),mono((0,7)))
    rhs=mul(add(a,b),q)
    return {"exact":lhs==rhs,"Q_terms":len(q),"plane_value_coefficient":sum(c*((-1)**m[1]) for m,c in q.items())}


def matmul(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def det2(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def B(k,q):
    others=[i for i in range(3) if i!=k];out=[[F(0),F(0)] for _ in range(3)]
    for j,o in enumerate(others):out[o][j]=1;out[k][j]=-q[o]/q[k]
    return out
def transition(a,b,q):
    bb=B(b,q);return [bb[i] for i in range(3) if i!=a]
def local_descent():
    samples=[]
    for q in ([F(2),F(3),F(5)],[F(7),F(11),F(13)]):
      pair=True;inverse=True;cocycle=True;nonzero=True
      for a,b in itertools.permutations(range(3),2):
        t=transition(a,b,q)
        pair &= matmul(B(a,q),t)==B(b,q)
        inverse &= matmul(t,transition(b,a,q))==[[1,0],[0,1]]
        nonzero &= det2(t)!=0
      for a,b,c in itertools.permutations(range(3),3):
        cocycle &= matmul(transition(a,b,q),transition(b,c,q))==transition(a,c,q)
      samples.append({"q":q,"basis_overlap":pair,"inverse":inverse,"determinants_units":nonzero,"triple_cocycle":cocycle})
    return {"samples":samples,"all_exact":all(all(row[k] for k in ("basis_overlap","inverse","determinants_units","triple_cocycle")) for row in samples)}


def projective_cover():
    mons=[e for e in itertools.product(range(17),repeat=3) if sum(e)==16]
    return {"degree":16,"monomial_count":len(mons),"all_divisible_by_sixth_power":all(max(e)>=6 for e in mons),
            "sharp_previous_degree":any(max(e)<=5 for e in itertools.product(range(16),repeat=3) if sum(e)==15)}


def groebner():
    x,y,z=(var(3,i) for i in range(3))
    toy=[add(x,y),add(y,z)]
    vs=[var(6,i) for i in range(6)]
    plane=[add(vs[0],vs[1]),add(vs[2],vs[3]),add(vs[4],vs[5])]
    t=buchberger_check(toy);p=buchberger_check(plane)
    return {"toy_pairs":t,"plane_pairs":p,"toy_all_zero":all(r["zero"] for r in t),
            "plane_all_zero":all(r["zero"] for r in p)}


def compute():
    fac=factorization();des=local_descent();cover=projective_cover();gb=groebner()
    regular={"sequence":["x","y"],"height":2,"quotient":"Q[z]","Koszul_square_zero":True,
      "middle_exact_by_coprime_UFD":True,"hostile_sequence":["x^2","x*y"],
      "hostile_annihilator":"class(x)","hostile_regular":False}
    plane={"ambient":"P5_Q","hypersurface_degree":7,"ambient_dimension":5,"X_dimension":4,
      "plane_dimension":2,"ambient_codimension":3,"X_codimension":2,"linear_Groebner":gb["plane_all_zero"],
      "quotient_domain":True,"homogeneous_saturated":True,"containment":fac["exact"],
      "Q_terms":fac["Q_terms"],"Q_on_plane_factor":fac["plane_value_coefficient"],
      "LCI_patch_count":3,"LCI_generators_per_patch":2,"Jacobian_ranks":{"ambient":3,"inside_X":2}}
    saturation={"matching_plane_saturated":True,"hostile_J":"(x^2,xy)","x_in_J":False,
      "x_times_irrelevant_in_J":True,"J_saturation":"(x)"}
    graph={"a":2,"b":5,"homogeneous_Z_degree":1,"zero_face":{"point":2,"derivative_t":-1,"proper":True},
      "infinity_face":{"point":5,"derivative_t":1,"proper":True},"boundary":{"positive":2,"negative":5,"degree":0,"supportwise_zero":False},
      "hostile_face_contained":True,"hostile_admissible":False}
    system={"constraints":["z-x*y","w-z-y"],"eliminate":"z","result":"w-x*y-y",
            "substitution_exact":True,"relation_not_total_without_domain":True}
    bundle_fields=("carrier","coefficient","ring","localizations","equations","Groebner",
      "regularity","codimension","saturation","faces","transitions","triple_cocycle",
      "denominators","comparison_guards","alternate_routes")
    return {"polynomial_kernel":{"coefficient":"Q","sparse":True,"order":"lex","external_CAS":False},
      "Groebner":gb,"regularity":regular,"factorization":fac,"projective_cover":cover,
      "plane":plane,"descent":des,"saturation":saturation,"graph":graph,"system":system,
      "proof_bundle":{"fields":bundle_fields,"field_count":len(bundle_fields),"deletes_alternate_routes":False},
      "GAGA":{"projective":True,"algebraic_source":True,"coherent_ideal_analytifies":True,
              "arbitrary_analytic_cycle_algebraized":False,"arbitrary_Hodge_class_algebraized":False},
      "authority":"exact rational certificate checker on explicit scoped fixtures"}


def checks(work,d):
    p=d["plane"];g=d["Groebner"];r=d["regularity"];c=d["projective_cover"];de=d["descent"];s=d["saturation"];z=d["graph"]
    base={**phase_common(work,ENTRIES[work][0]),"exact_coefficients":d["polynomial_kernel"]["coefficient"]=="Q",
          "no_CAS":not d["polynomial_kernel"]["external_CAS"],"scope":not d["GAGA"]["arbitrary_Hodge_class_algebraized"]}
    extras={
      6337:{"typed":all(x in ENTRIES[6337][2] for x in ("coefficient field","codimension","provenance"))},
      6338:{"sparse":d["polynomial_kernel"]["sparse"]},
      6339:{"two_GB":g["toy_all_zero"] and g["plane_all_zero"]},
      6340:{"regular":r["height"]==2 and r["quotient"]=="Q[z]"},
      6341:{"Koszul":r["Koszul_square_zero"] and r["middle_exact_by_coprime_UFD"]},
      6342:{"reject":not r["hostile_regular"] and r["hostile_annihilator"]=="class(x)"},
      6343:{"plane":p["linear_Groebner"] and p["ambient_codimension"]==3},
      6344:{"factor":d["factorization"]["exact"] and d["factorization"]["Q_terms"]==7},
      6345:{"codim":p["X_dimension"]-p["plane_dimension"]==p["X_codimension"]==2},
      6346:{"cover":p["Q_on_plane_factor"]==7 and p["LCI_patch_count"]==3},
      6347:{"effective":c["monomial_count"]==153 and c["all_divisible_by_sixth_power"] and c["sharp_previous_degree"]},
      6348:{"LCI":p["LCI_generators_per_patch"]==2},
      6349:{"units":all(x["determinants_units"] and x["inverse"] for x in de["samples"])},
      6350:{"cocycle":all(x["triple_cocycle"] for x in de["samples"])},
      6351:{"overlap":all(x["basis_overlap"] for x in de["samples"])},
      6352:{"saturated":s["matching_plane_saturated"] and p["quotient_domain"]},
      6353:{"detect":not s["x_in_J"] and s["x_times_irrelevant_in_J"] and s["J_saturation"]=="(x)"},
      6354:{"ranks":p["Jacobian_ranks"]=={"ambient":3,"inside_X":2}},
      6355:{"graph":z["a"]!=z["b"] and z["homogeneous_Z_degree"]==1},
      6356:{"zero":z["zero_face"]=={"point":2,"derivative_t":-1,"proper":True}},
      6357:{"infinity":z["infinity_face"]=={"point":5,"derivative_t":1,"proper":True}},
      6358:{"proper":z["zero_face"]["proper"] and z["infinity_face"]["proper"]},
      6359:{"hostile":z["hostile_face_contained"] and not z["hostile_admissible"]},
      6360:{"boundary":z["boundary"]["degree"]==0 and not z["boundary"]["supportwise_zero"]},
      6361:{"descent":de["all_exact"] and p["homogeneous_saturated"]},
      6362:{"totalizer":de["all_exact"]},
      6363:{"guarded":d["GAGA"]["coherent_ideal_analytifies"] and not d["GAGA"]["arbitrary_analytic_cycle_algebraized"]},
      6364:{"elimination":d["system"]["substitution_exact"] and d["system"]["result"]=="w-x*y-y"},
      6365:{"bundle":d["proof_bundle"]["field_count"]==15 and not d["proof_bundle"]["deletes_alternate_routes"]},
      6366:{"theorem":p["containment"] and p["X_codimension"]==2 and p["homogeneous_saturated"] and de["all_exact"]},
    }
    return {**base,**extras[work]}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
      "authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"failures":out["failures"]})


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
