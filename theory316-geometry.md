# Theory316 — three-face coherence on an actual relative carrier

Baseline `09d57415f6b1b75cc084197b85fd40bf785db37b`.
Advisory receiver-local proof and exact implementation; automatic promotions
remain zero. The blind paired-client packet was frozen before this work or
the source reading. Main integration decides authority.

## 1. Scope: a new finite chart, not the old ball

Let X be the full ordered 6-simplex on vertices 0<1<...<6 and let
R=Delta[0,1,2,3,4,5]. Set F0=Delta[3,4,5,6], F1=Delta[4,5,6],
F2=Delta[5,6]. For I contained in {0,1,2}, define

    C_I = C_*(intersection_(i in I) F_i; Z)
          / C_*(R intersection intersection_(i in I) F_i; Z),
    C_empty = C_*(X,R; Z).

These are actual relative simplicial modules with ordinary oriented
boundary. X has 127 nonempty simplices; each stratum is a full terminal
subcomplex. Canonical representatives delete simplices not containing6.
The absolute model R=empty is separately implemented.

The F_i are **nested**, not transverse codimension-two geometric divisors.
The cochains below are literal closed integral cochains, not an assertion of
normal-bundle Thom realization. The carrier is not the non-product 4-ball of
Theory315, and no same-object identification or subdivision map is supplied.
This limitation is mathematically consequential, not a naming convention.

Let e_uv be the indicator 1-cochain of the ordered edge(u,v), and set

    a0=d e03, a1=d e34, a2=d e45.

Every a_i is closed. If a_i evaluates nontrivially on a triangle, its last
vertex is at least 3+i, so every later vertex lies in F_i. This is the exact
terminal-support property used below. It is independently checkable from
the three displayed edges and does not require a hypothetical moving map.

## 2. The pair homotopies leave a closed triple defect

For closed degree-two cochains a_i,a_j retain Theory315's convention

    H_ij(0123)=a_i(013)a_j(123)-a_i(023)a_j(012),
    d H_ij = a_i cup a_j - a_j cup a_i.

The front cap has boundary convention

    partial(u cap c)=(-1)^degree(u)(u cap partial c-du cap c).

In particular h_ij=H_ij cap satisfies
`partial h_ij+h_ij partial=A_j A_i-A_i A_j`, with A_i=a_i cap.
Products of caps reverse cup order: `v_cap u_cap=(u cup v)_cap`.

The actual degree-five triple defect cochain is

    Q = a0 H12 - a1 H02 + a2 H01
        - H01 a2 + H02 a1 - H12 a0,                       (1)

where juxtaposition means the Alexander–Whitney cup product. It is closed.
Indeed the derivation rule, d a_i=0, and the pair identities turn dQ into

    a0(a1a2-a2a1)-a1(a0a2-a2a0)+a2(a0a1-a1a0)
      -(a0a1-a1a0)a2+(a0a2-a2a0)a1-(a1a2-a2a1)a0,

which cancels using associativity alone. No strict commutativity of cup
products is assumed. This identity is also checked as a Lean ring kernel.

Every summand of Q has terminal support in all three F_i: each of its
cochain factors forces membership in its own terminal face no later than
the last vertex. Thus Q caps into the literal triple intersection.

## 3. A native cone primitive, with relative support

On the full simplex use the explicit cochain cone contraction at vertex0:

    K(v0,...,v4)=Q(0,v0,...,v4) if 0 is not among the v_i,
                 0 otherwise.                            (2)

Then dK=Q. To verify this, expand dQ on(0,v0,...,v5): the term deleting0
is Q(v0,...,v5), and the remaining terms are minus dK(v0,...,v5).
If the simplex already contains0, the same identity follows directly:
only the face deleting0 can contribute to dK. This is an actual integral
primitive; there is no linear solver or denominator introduced.

K retains terminal triple support because the added vertex0 does not change
the last vertex. With k=K cap the boundary convention gives

    partial k-k partial = -Q_cap.                        (3)

All operations output suffixes of the input simplex. Hence they preserve
each existing fixed-face stratum and every simplicial relative subcomplex,
including the specified R. Adding0 occurs only while evaluating the
cochain; it does not add a vertex to an output chain. This distinction is
why relative descent is valid even though a chosen relative subcomplex need
not itself be closed under coning to0.

This primitive depends on the full-simplex contraction. On a general
ordered carrier with full terminal triple face F012, let C(F012) be its
simplicial complement. The precise cochain-level obstruction to a supported
primitive is `[Q] in H^5(X,C(F012);Z)`: a K in the relative cochain complex
exists exactly when this class vanishes. This is a statement about the
specified cochain-cap repair, not the nonexistence of every possible chain
homotopy. Here C(F012)=Delta[0,1,2,3,4] and the explicit contraction settles
that obstruction. No universal natural choice on triangulations is asserted.

## 4. Exact totalization signs and the surviving hostile

For a chain of simplicial degree n in C_I put p=|I| and total degree n+p.
Write the remaining directions as j0<...<j_(2-p). Define

    delta|C_I = (-1)^p partial,
    f_(I->I+{jr}) = (-1)^r A_jr,
    g_(I->I+{jr,js}) = (-1)^(p+r+s) h_(jr,js), r<s,
    k_(empty->{0,1,2}) = K cap, with all other k components zero.

Every operator has total degree-1, and

    D = delta+f+g-k,                 D^2=0.               (4)

Proof by fixed-face-count increase: delta^2=0 and delta f+f delta=0.
For a pair at positions r<s, f^2 has coefficient
`(-1)^(r+s-1)(A_js A_jr-A_jr A_js)`, canceled by delta g+g delta.
For the triple, f g+g f equals

    h12 A0-h02 A1+h01 A2-A2 h01+A1 h02-A0 h12 = Q_cap.

Since delta changes sign from p=0 to p=3, `delta k+k delta`
is `-partial k+k partial=Q_cap` by(3). The `-k` in(4) cancels this
defect. Every other composite increases the face count beyond3 and vanishes.
The argument works over any commutative coefficient ring with the supplied
closed cochains and supported primitive; the executable fixes Z and the
displayed finite chart. It descends term by term to the relative modules.

Necessity is witnessed by the actual ordered 5-simplex
s=[0,1,3,4,5,6]. It is not in R. The literal evaluations are

    Q(s)=-1,       K cap s=0,
    K cap partial s=-[6],
    (delta+f+g)^2(s)=-[6] in C_{012}.

Vertex6 is not in R, so the pair-only defect survives the quotient. Adding
the specified term yields zero. Reversing its sign yields `-2[6]`, providing
a sign-sensitive hostile over Z. The two nonzero Q values and two nonzero
K values are frozen in the JSON. This is a nonzero triple-overlap defect,
not a formal extra cell attached to an already strict cube.

## 5. Actual three-graph forward comparison, in its own native receiver

For each i supply distinct bounded integer endpoints a_i,b_i and the actual
graph W_i of `(x-a_i)/(x-b_i)` in `P1_x times (P1_z minus {1})`.
The inherited explicit homogeneous graph equation, inverse map, simple
zero/pole divisors and deleted point are reconstructed by the service.
In X_alg=(P1)^3, the external products of W_i and their two point faces
give 27 actual admissible graph/point generators. Their intersections are
coordinatewise, so every face is an actual proper-intersection face; this
does not invoke a moving theorem for arbitrary cycles.

Use the three actual relative octahedral graph spheres from Theory315.
The target is their tensor cellular relative Betti/face complex, relative
to the union of the factor deleted points times the remaining factors.
Its top chain has 8^3=512 product cells. A factor graph maps to its oriented
fundamental 2-cycle, and a factor endpoint maps to its displayed pole vertex
in the fixed-face component. This is an actual cellular tensor model of
the supplied product; no simplicial product triangulation is silently used.

For a word w in {W,A,B}^3 let I be its point-factor indices, numbered0,1,2.
Place w in degree6-|I|; this is an explicit unsigned regrading of the
source cubical generator complex, not conventional suspension. Multiply
the tensor Betti image by `sigma(I)=(-1)^(sum_(i in I)i)`.
The source face at remaining position r has sign(-1)^r. The target tensor
Koszul sign is(-1)^(number of earlier fixed factors), since W factors have
even degree2 and point-face factors odd degree1. For an axis i,
`r=i-number of earlier fixed factors` and
`sigma(I+{i})/sigma(I)=(-1)^i`, which proves the chain-map sign identity.
The ordinary boundary of each fundamental sphere is zero; zero-minus-pole
cap boundary is exactly the algebraic graph divisor. Thus the entire
27-generator product comparison commutes with boundary over Z.

This product Betti receiver is **not identified with the new simplex chart**.
The two constructions give a genuine triple-family forward comparison and
a genuine triple cap repair, but not a chain map between those two targets.
Producing compatible geometric Thom classes and a comparison carrying K is
the named adapter debt. No arbitrary PL-to-Chow producer is supplied.

## 6. Execution, origins and remaining obligations

`apoly/theory316_geometry.py` supplies `ThreeFaceComplex`, `receive_packet`,
and a literal `fixture()`. The service accepts only the named model, Z,
the named relative subcomplex, six integral endpoints and a named or
collected explicit chain. Booleans, floats, duplicate/repeated vertices,
incorrect simplex order, wrong coefficients/models, forged extra fields and
oversized coefficients are rejected. The mathematical chain operations are
Z-linear without an integer-size bound; the literal service limits input
coefficients to256 bits and at most254 rows.

The frozen exact checks cover105 closedness equations,63 pair identities,
one triple closedness identity, all7 primitive equations,168 absolute
stratum basis squares/support checks,88 relative basis squares,240 relative
preservation checks and27 graph-product generator comparisons. Eight unit
tests pass, including the nonzero omitted/wrong-sign triple correction,
integer combinations, literal hostile packets and receipt regeneration.

`EnvLean/Theory316Geometry.lean` compiled with
`lean-env.sh lake env lean EnvLean/Theory316Geometry.lean`. Both the triple
closedness polynomial and abstract corrected-square kernel report only
`propext`; no sorry/admit/custom axiom occurs. These kernels do not formalize
cone support, the finite carrier, or the algebraic comparison.

The exact Python validation used the absolute `glibc-local-run` wrapper and
`/home/ogi-agent/.local/sage-10.9/bin/python`, with absolute PYTHONPATH and
`TMPDIR=/home/ogi-agent/.cache/poly-complex-t316.qmLBq9`. Direct invocation
of the Python binary initially failed at the host loader, before running
mathematics; the documented wrapper invocation passed.

The triple-cap construction was derived before root reported the frozen
search contact to `theory118-three-branch-incidence.md`. That historical
coordinate-ideal model has strictly commuting quotient squares and an exact
incidence complex. It is useful comparative memory, not the producer of K:
our cup caps genuinely fail pair-only coherence. A receiver-preserving
adapter between the strict coordinate cube and these cap complexes remains
missing. The search contact is not credited with originating the new proof.

Remaining debt: geometric/same-object Thom realization, functorial
subdivision, a global cohomology identification, four-and-higher-face
coherence, and an algebraic return beyond supplied generators. None of the
standing categorical-Kaehler or other broad hard gates is discharged.
