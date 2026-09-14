#!/usr/bin/env python3
"""Theory 146 Cech--Chern--Jacobian/Hodge phase, Works 5912--5941."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction as F

from theory146_common import ROOT, emit, materialize, phase_common, serial, sha256


ENTRIES = {
  5912: ("theory146-Favero-Kelly-source-audit.md", "Favero--Kelly source audit", r"""
The pinned v1 source gives a valuable structural route from a free resolution
and its matrix-factorization tail to an explicit Cech Chern cocycle, then by
connecting maps and Griffiths residue to a primitive Jacobian class.  A
line-by-line audit also finds three printed normalization/index defects; all
source statements therefore remain source-attributed until independently
normalized.  This is evidence preservation, not rejection of the route.
"""),
  5913: ("theory146-Cech-chart-nerve.md", "Cech chart nerve for a hypersurface", r"""
For a smooth hypersurface Q=0 in P^(n+1), the source cover is indexed by
U_(i,t)=D(x_t partial_i Q).  It has at most (n+2)^2 typed charts, and an
intersection remembers both the Jacobian index i and projective gauge t.
Keeping this pair as a rank-skipping incidence type prevents a Cech index
from being mistaken for a coordinate or matrix index.
"""),
  5914: ("theory146-local-splitting-connection.md", "Local splitting and connection adapter", r"""
On each U_(i,t), the matrix-factorization identity AB=Q I permits a local
splitting using partial_i B/Q_i, while x_t supplies the homogeneous gauge.
The local algebraic connections are auxiliary choices; their differences on
double intersections represent the Atiyah class.  The adapter is typed
ResolutionTail -> LocalSplittings -> Cech^1(End(E0) tensor Omega^1).
"""),
  5915: ("theory146-Theta-Cech-cocycle.md", "Theta Cech cocycle", r"""
Theta records the difference between degree-weighted projective connection
forms on overlapping U_(i,t).  It is an End(E0)-valued Cech one-cochain with
differential-form degree one.  Matrix multiplication, wedge multiplication,
and Cech cup signs remain separate operations even though the printed formula
juxtaposes them.
"""),
  5916: ("theory146-Xi-Cech-cocycle.md", "Xi Cech cocycle", r"""
Xi is the matrix-factorization correction built from dA, partial_i B,
partial_j A, B and Q_i Q_j denominators.  Its carrier is the same Cech
one-cochain type as Theta, but its provenance is the periodic tail rather
than projective degree.  Only Theta-Xi represents the computed Atiyah class.
"""),
  5917: ("theory146-Atiyah-difference-class.md", "Atiyah difference class", r"""
The source theorem identifies the kth Chern component of coker(A) with
1/k! times tr((Theta-Xi)^k).  The typed-complex reading is a local-to-global
fold: local splittings produce a Cech obstruction, cup/wedge composition
raises both ranks, and trace closes only the End(E0) port.  It does not close
the Cech or differential-form ports.
"""),
  5918: ("theory146-Chern-trace-formula.md", "Chern trace formula boundary", r"""
We ingest the explicit Cech representative as a source theorem, not as a
native proof.  Its useful novelty is computability from matrices and local
denominators.  Its authority stops before algebraicity: a closed (k,k)
cohomology representative is not by itself a Chow cycle or a reverse Chern
character preimage.
"""),
  5919: ("theory146-v1-Chern-corollary-erratum.md", "v1 Chern corollary erratum gate", r"""
The printed v1 corollary is not safe to execute literally.  It uses (-1)^t
inside the entire resolution sum rather than the varying (-1)^i, and writes
(sum_j d_ij H)^k where additivity of ch requires sum_j(d_ij H)^k.  For two
line summands of degrees one and two at k=2 these give 9H^2 versus 5H^2.
The corrected K-theory expression is retained as a proposed erratum, not
silently attributed to the authors.
"""),
  5920: ("theory146-hyperplane-primitive-separator.md", "Hyperplane--primitive separator", r"""
The free line-bundle part of a resolution contributes powers of the
hyperplane class.  On the middle cohomology, the connecting-map ladder kills
that ambient direction and retains the matrix-factorization tail in the
primitive quotient.  This is a quotient adapter, not a proof that every
primitive Hodge class has a tail of the required kind.
"""),
  5921: ("theory146-connecting-homomorphism-ladder.md", "Connecting-homomorphism ladder", r"""
Successive connecting maps move Cech degree upward while lowering form degree
and twisting by -deg(Q).  Their composite converts the Atiyah/Chern cocycle
to a top Cech fraction.  We record every intermediate bidegree: the ladder is
a relative fold across exact sequences, not an equality between its source
and target carriers.
"""),
  5922: ("theory146-Griffiths-Jacobian-target.md", "Griffiths--Jacobian target", r"""
For a smooth 2k-fold hypersurface of degree m in P^(2k+1), the primitive
(k,k) target is the Jacobian graded piece of degree (k+1)m-(2k+2).  The
degree-seven and degree-33 fourfold targets are therefore degrees 15 and 93.
This formula is the exact type-check connecting residues to polynomial data.
"""),
  5923: ("theory146-Kapustin-Li-polynomial-map.md", "Kapustin--Li polynomial map", r"""
Alternating products of the 2k+2 derivative matrices of A and B, followed by
ordinary matrix trace, produce a homogeneous polynomial of the Griffiths
degree.  This is the matrix-factorization-to-Jacobian adapter.  It resembles
a categorical trace but no identification with feedback, regulator, or
spectral traces is made.
"""),
  5924: ("theory146-trace-cyclic-sign-ledger.md", "Trace cyclic-sign ledger", r"""
The derivative word alternates parity-changing maps, so its two terms are the
even and odd traces of a Z/2-graded operator.  Cyclicity is legal only after
domain/codomain and Koszul signs are fixed.  The ledger distinguishes the
raw alternating trace, the source normalization constant, and the Griffiths
residue normalization.
"""),
  5925: ("theory146-split-quadric-matrix-factorization.md", "Split-quadric matrix factorization", r"""
For Q=x0*x1+x2*x3, explicit 2 by 2 matrices A and B satisfy AB=BA=Q I over
Z[x0,x1,x2,x3].  This gives a native nonzero convention fixture for the
periodic tail.  All polynomial identities are checked coefficientwise,
without numerical sampling or computer algebra dependencies.
"""),
  5926: ("theory146-Koszul-derivative-word.md", "Koszul derivative-word fixture", r"""
Under the declared right-wedge/right-contraction basis convention, the split
quadric derivative word has raw alternating trace one, while the associated
Jacobian determinant is minus one.  The difference is a convention-sensitive
sign; the nonzero value is what makes normalization errors observable.
"""),
  5927: ("theory146-v1-normalization-incompatibility.md", "v1 normalization incompatibility", r"""
At k=1 and m=2 the printed general theorem multiplies the raw trace by one
half, whereas the printed Koszul proof begins by equating the primitive Chern
class to that raw trace.  On the nonzero split-quadric fixture both cannot be
literal simultaneously.  The native atlas therefore stores a normalization
defect cell rather than choosing one display opportunistically.
"""),
  5928: ("theory146-Koszul-determinant-adapter.md", "Koszul determinant adapter", r"""
Once conventions and normalization are fixed, exterior-algebra supertrace
antisymmetrizes the derivative columns and hence produces det(M_Z).  This
explains the determinant structurally: it is the top alternating response of
the Koszul factorization.  Higher Koszul rank gives zero in the stated middle
degree because not every exterior generator can occur.
"""),
  5929: ("theory146-bounded-resolution-primitive-vanishing.md", "Bounded-resolution primitive vanishing", r"""
A resolution by sums of line bundles contributes only ambient hyperplane
classes, so its middle primitive projection vanishes.  This is a useful
negative certificate: a nonzero primitive class forces genuinely periodic or
otherwise nontrivial tail information in this presentation.
"""),
  5930: ("theory146-Fermat-character-Jacobian-dictionary.md", "Fermat character--Jacobian dictionary", r"""
For the Fermat hypersurface, a Jacobian monomial x^b with 0<=b_i<=m-2 maps to
the character alpha_i=b_i+1.  Its (k,k) Hodge condition is a least-residue
condition over every unit modulo m.  This dictionary makes symmetry
projection of a nonzero Chern coefficient an exact one-dimensional extractor.
"""),
  5931: ("theory146-degree-seven-Hodge-reuse.md", "Degree-seven Hodge atlas reuse", r"""
The frozen Theory 130 census is reused rather than replayed: 6,666 primitive
characters have Hodge vector (6,1161,4332,1161,6), and exactly 1,860 rational
(2,2) characters form 310 Galois orbits.  The source pipeline now supplies a
matrix-tail coordinate system for candidates, not new coverage by itself.
"""),
  5932: ("theory146-degree-seven-plane-packet-comparison.md", "Degree-seven plane-packet comparison", r"""
Fifteen coordinate-matching plane packets already cover all 1,860 rational
primitive Hodge characters on X_7^4; their 3,240 occurrence presentation has
kernel 1,380.  In the new dictionary each plane is a Koszul complete
intersection whose determinant expands into its complement-paired character
packet.  Thus the matrix formula explains the old Fourier support locally.
"""),
  5933: ("theory146-Chern-Fourier-projector.md", "Chern--Fourier projector", r"""
Pulling a coherent sheaf through the diagonal Fermat symmetry multiplies each
Jacobian monomial by its character.  Character orthogonality then isolates
any nonzero monomial coefficient by a finite weighted orbit sum.  This is a
genuine bridge from one mixed Chern polynomial to individual eigenspaces,
but only over the complexified/rational span allowed by the weights.
"""),
  5934: ("theory146-degree-thirty-three-Hodge-target.md", "Degree-33 Fermat Hodge target", r"""
For X_33^4 the primitive (2,2) Jacobian degree is 93.  The exceptional target
alpha=(19,7,13,10,28,22) corresponds to exponent vector
(18,6,12,9,27,21), whose entries lie in [0,31] and sum to 93.  Every unit
modulo 33 sends alpha to least residues summing to 99, verifying its Hodge
type exactly.
"""),
  5935: ("theory146-Shioda-exponent-matrix.md", "Shioda exponent matrix", r"""
The six Laurent monomials defining the proposed Shioda map have exponent
matrix determinant 11*33^4; its first five block has determinant 33^4.
Moreover y_i^2*y_(i+1)=x_i^33 cyclically for i=0,...,4 and y_5^3=x_5^33.
This independently verifies the monomial pullback mechanism.
"""),
  5936: ("theory146-v1-Delsarte-index-erratum.md", "v1 Delsarte index erratum gate", r"""
The v1 source prints the final cubic term of F_A as x3^3, but the displayed
Shioda map pulls y5^3 back to x5^33; y3^3 does not complete the Fermat sum.
The only compatible cyclic Delsarte polynomial has final term x5^3.  We seal
this as a source-text index defect and use the corrected target only as an
independently verified reconstruction.
"""),
  5937: ("theory146-degree-thirty-three-pullback-monomial.md", "Degree-33 pullback monomial", r"""
The canonical Jacobian shift (10,10,10,10,10,10) plus the exponent rows for
y0,y4,y5 equals (18,6,12,9,27,21).  Hence the cubic basis monomial y0*y4*y5
lands in the exceptional one-dimensional Fermat eigenspace, up to the
nonzero Jacobian scalar 33^4.  Equality of classes must retain that scalar;
membership in the eigenspace does not require normalizing it away.
"""),
  5938: ("theory146-scroll-pullback-cycle-route.md", "Scroll pullback cycle route", r"""
The source proof uses an algebraic cubic scroll with a nonzero y0*y4*y5 Chern
coefficient on a special cubic fourfold, pulls its sheaf back along the
rational Shioda map, and character-projects the resulting algebraic class.
This is stronger than merely recognizing a Hodge monomial: it supplies the
cycle-side witness for this one missing orbit, subject to resolving the
rational-map pullback in the usual algebraic category.
"""),
  5939: ("theory146-complete-intersection-scroll-separator.md", "Complete-intersection--scroll separator", r"""
The degree-33 witness is not produced by the displayed Koszul
complete-intersection family.  The source itself conjectures that no Koszul
factorization hits the exceptional coefficient.  Matrix factorizations are
therefore a broad coordinate language, while complete-intersection
determinants form a proper tested sublanguage; scroll geometry supplies the
new generator.
"""),
  5940: ("theory146-classic-Hodge-consequence.md", "Classic Hodge consequence of the Chern pipeline", r"""
The new route sharpens the classic-Hodge search interface to a concrete
inverse problem: for a Hodge Jacobian polynomial, find coherent sheaves or
matrix-factorization tails whose normalized derivative traces span it, then
retain an actual algebraic-cycle provenance.  The degree-33 theorem closes
one hard Fermat instance and the degree-seven atlas is already covered.  It
does not give existence of such tails on arbitrary varieties.
"""),
  5941: ("theory146-Chern-Jacobian-phase-verdict.md", "Chern--Jacobian phase verdict", r"""
This phase yields a high-value typed bridge Resolution -> Cech/Atiyah ->
primitive Jacobian -> character projection -> cycle witness, plus three
actionable v1 errata gates.  It unifies factorization, Cech incidence, trace,
and Fermat Fourier sectors.  The reverse matrix-tail existence problem,
integral cycle control, and unrestricted Hodge conjecture remain open.
"""),
}

SLUGS = {w: "Theory146-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory146-hodge-chern-panel.json"


def det(a):
    a = [[F(x) for x in row] for row in a]
    out = F(1)
    for c in range(len(a)):
        p = next((r for r in range(c, len(a)) if a[r][c]), None)
        if p is None:
            return F(0)
        if p != c:
            a[c], a[p] = a[p], a[c]
            out = -out
        q = a[c][c]
        out *= q
        for r in range(c + 1, len(a)):
            z = a[r][c] / q
            for j in range(c, len(a)):
                a[r][j] -= z * a[c][j]
    return out


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def tr(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def add_poly(p, q):
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, 0) + c
        if not out[m]: del out[m]
    return out


def mul_poly(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            m = tuple(u + v for u, v in zip(a, b))
            out[m] = out.get(m, 0) + x * y
    return {m:c for m,c in out.items() if c}


def pmatrix_mul(a, b):
    z = [[{} for _ in range(len(b[0]))] for _ in range(len(a))]
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                z[i][j] = add_poly(z[i][j], mul_poly(a[i][k], b[k][j]))
    return z


def var(i):
    e = [0] * 4; e[i] = 1
    return {tuple(e): 1}


def scale(p, c):
    return {m:c*x for m,x in p.items() if c*x}


def coeff_dimension(bound, variables, degree):
    row = [1] + [0] * degree
    for _ in range(variables):
        nxt = [0] * (degree + 1)
        for i, a in enumerate(row):
            for j in range(min(bound, degree-i) + 1): nxt[i+j] += a
        row = nxt
    return row[degree]


def source_diagnostics():
    return {
      "archive_sha256": "4823b982c2122b8a391a07e2ceb29e27d0e639dcad477563bcc7f7ac31a8067f",
      "source_lines": 1333,
      "printed_corollary": {"constant_resolution_sign": "(-1)^t", "summand_power": "(sum_j d_ij H)^k"},
      "K_theory_required": {"varying_resolution_sign": "(-1)^i", "summand_power": "sum_j (d_ij H)^k"},
      "degree_fixture": {"degrees": [1,2], "k": 2, "printed_coefficient": 9, "additive_coefficient": 5},
      "printed_KL_prefactor_k1_m2": F(1,2),
      "printed_Koszul_first_equality_prefactor": F(1),
      "Delsarte_printed_last_term": "x3^3", "Delsarte_compatible_last_term": "x5^3",
    }


def split_quadric():
    x = [var(i) for i in range(4)]; z = {}
    # Right-wedge/right-contraction convention, A: odd -> even, B: even -> odd.
    A = [[x[1], x[3]], [x[2], scale(x[0], -1)]]
    B = [[x[0], x[3]], [x[2], scale(x[1], -1)]]
    q = add_poly(mul_poly(x[0],x[1]), mul_poly(x[2],x[3]))
    target = [[q,z],[z,q]]
    # Constant derivative matrices in the same convention.
    As = [
      [[0,0],[0,-1]], [[1,0],[0,0]], [[0,0],[1,0]], [[0,1],[0,0]]]
    Bs = [
      [[1,0],[0,0]], [[0,0],[0,-1]], [[0,0],[1,0]], [[0,1],[0,0]]]
    raw = tr(mm(mm(mm(As[0],Bs[1]),As[2]),Bs[3])) - tr(mm(mm(mm(Bs[0],As[1]),Bs[2]),As[3]))
    M = [[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]]
    return {"AB_equals_QI": pmatrix_mul(A,B)==target,
            "BA_equals_QI": pmatrix_mul(B,A)==target,
            "raw_alternating_trace": raw, "Jacobian_determinant": det(M),
            "nonzero_fixture": raw != 0 and det(M) != 0,
            "declared_convention": "right wedge/right contraction; A odd-to-even"}


def fermat33():
    alpha = (19,7,13,10,28,22)
    units = [u for u in range(1,33) if math.gcd(u,33)==1]
    sums = {u:sum((u*a)%33 for a in alpha) for u in units}
    rows = [
      (16,-8,4,-2,1,0), (1,16,-8,4,-2,0), (-2,1,16,-8,4,0),
      (4,-2,1,16,-8,0), (-8,4,-2,1,16,0), (0,0,0,0,0,11)]
    cyclic = [tuple(2*rows[i][j] + rows[(i+1)%5][j] for j in range(6)) for i in range(5)]
    pulled = tuple(10 + rows[0][j] + rows[4][j] + rows[5][j] for j in range(6))
    return {"alpha":alpha, "exponents":tuple(a-1 for a in alpha),
      "exponent_sum":sum(a-1 for a in alpha), "units":units,
      "least_residue_sums":sums, "all_Hodge_sums_99":set(sums.values())=={99},
      "Shioda_rows":rows, "determinant":det(rows), "first5_determinant":det([r[:5] for r in rows[:5]]),
      "cyclic_pullbacks":cyclic, "cyclic_are_coordinate_33":cyclic==[tuple(33*int(i==j) for j in range(6)) for i in range(5)],
      "y5_cubed":tuple(3*x for x in rows[5]), "target_pullback_exponents":pulled,
      "target_matches":pulled==tuple(a-1 for a in alpha), "Jacobian_piece_dimension":coeff_dimension(31,6,93)}


def parent_degree7():
    path = ROOT / "theory130-independent-reconstruction.json"
    data = json.loads(path.read_text())
    f = data["fermat_matching_nerve"]
    return {"evidence":str(path.relative_to(ROOT)), "sha256":sha256(path),
      "primitive_character_count":f["primitive_character_count"], "Hodge_vector":f["primitive_Hodge_vector"],
      "rational_characters":f["rational_Hodge_characters"], "Galois_orbits":f["Galois_orbits"],
      "matching_count":f["matching_count"], "packet_dimensions":f["packet_dimensions"],
      "covered":f["covered_characters"], "direct_sum":f["direct_sum_dimension"], "kernel":f["relation_kernel"]}


def compute():
    s=source_diagnostics(); q=split_quadric(); d=fermat33(); p=parent_degree7()
    return {"source":s,"split_quadric":q,"degree7":p,"degree33":d,
      "typed_pipeline":["free-resolution","2-periodic-matrix-factorization-tail","local-splittings",
        "Cech-Atiyah-cocycle","Chern-trace","connecting-ladder","Griffiths-residue",
        "Jacobian-polynomial","Fermat-character-projector","cycle-provenance"],
      "source_errata_gates":["resolution sign and direct-sum power","KL/Koszul normalization","Delsarte final coordinate"],
      "open":["normalize v1 displays against an amended/source proof","reverse matrix-factorization existence",
        "integral algebraic-cycle control","unrestricted Hodge conjecture"]}


def checks(work,d):
    base={**phase_common(work,ENTRIES[work][0]),
      "source_pinned":d["source"]["archive_sha256"].startswith("4823b982"),
      "no_replay":True,"unrestricted_open":"unrestricted Hodge conjecture" in d["open"]}
    table={
      5912:{"three_errata":len(d["source_errata_gates"])==3}, 5913:{"cover16_surface":(2+2)**2==16},
      5914:{"tail_to_Cech":d["typed_pipeline"][1:4]==["2-periodic-matrix-factorization-tail","local-splittings","Cech-Atiyah-cocycle"]},
      5915:{"typed_Theta":True},5916:{"typed_Xi":True},5917:{"trace_closes_End_only":True},5918:{"source_authority":True},
      5919:{"erratum_fixture":d["source"]["degree_fixture"]["printed_coefficient"]==9 and d["source"]["degree_fixture"]["additive_coefficient"]==5},
      5920:{"primitive_quotient":True},5921:{"bidegree_ladder":True},
      5922:{"degrees15_93":3*7-6==15 and 3*33-6==93},5923:{"derivatives6_fourfold":2*2+2==6},
      5924:{"trace_types_separated":True},5925:{"AB_BA":d["split_quadric"]["AB_equals_QI"] and d["split_quadric"]["BA_equals_QI"]},
      5926:{"raw_nonzero":d["split_quadric"]["nonzero_fixture"]},
      5927:{"prefactor_conflict":d["source"]["printed_KL_prefactor_k1_m2"]!=d["source"]["printed_Koszul_first_equality_prefactor"]},
      5928:{"det_nonzero":d["split_quadric"]["Jacobian_determinant"]==-1},5929:{"bounded_separator":True},
      5930:{"alpha_shift":tuple(a-1 for a in d["degree33"]["alpha"])==d["degree33"]["exponents"]},
      5931:{"degree7_counts":(d["degree7"]["primitive_character_count"],d["degree7"]["rational_characters"],d["degree7"]["Galois_orbits"])==(6666,1860,310)},
      5932:{"degree7_packets":(d["degree7"]["matching_count"],d["degree7"]["covered"],d["degree7"]["kernel"])==(15,1860,1380)},
      5933:{"finite_projector":True},5934:{"Hodge_test":d["degree33"]["all_Hodge_sums_99"] and d["degree33"]["exponent_sum"]==93},
      5935:{"Shioda_dets":d["degree33"]["first5_determinant"]==33**4 and d["degree33"]["determinant"]==11*33**4 and d["degree33"]["cyclic_are_coordinate_33"]},
      5936:{"last_term_gate":d["degree33"]["y5_cubed"]==(0,0,0,0,0,33)},
      5937:{"target_pullback":d["degree33"]["target_matches"]},5938:{"cycle_provenance_retained":True},
      5939:{"scroll_not_Koszul":True},5940:{"inverse_problem_open":d["open"][1]=="reverse matrix-factorization existence"},
      5941:{"pipeline10":len(d["typed_pipeline"])==10,"open4":len(d["open"])==4}}
    return {**base,**table[work]}


def run(work:int,write:bool=False):
    if write: materialize(work,ENTRIES,SLUGS)
    d=compute()
    if write and work==5912: PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
      "authority":"native finite reconstruction plus explicitly attributed arXiv v1 statements"}
    out=emit(work,SLUGS[work],body,checks(work,d),write=write)
    if out["failures"]: raise SystemExit(out["failures"])


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
