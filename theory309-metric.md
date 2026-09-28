# Theory309 — integral chain reduction does not make spectral reduction integral

Advisory packet at baseline `fd7af636cec781b0cde058b4a7b7681dde48c351`.
The exact source, atlas308, and grammar308 digests are pinned in
`theory309-metric.json`. No corpus material was read for this lane.
`automatic_promotions=0`; no atlas or grammar change is made here.

## Outcome and scope

The actual Theory308 K7 CW spring admits a constructive unimodular chain
normal form. For an integer port `ell` and nonzero integer spring degree
`m`, twenty unit chain pairs cancel and the remaining upper relation is

    Z --(m sum(ell), 0)^t--> Z².

The lower-degree native complement is also retained. This is an explicit
integral chain contraction, not merely a Smith diagonal count. Original
attaching maps, native addresses, and full metrics remain recoverable.

But the exact 11-observed/10-hidden spectral splitting of the unit spring
does **not** admit an adapted integral unimodular basis: its orthogonal
projector has addressed entry `Pi[1,1]=19/48` (zero-based). A general
necessary-and-sufficient projector criterion proves this obstruction.
The integral chain normal form and the rational spectral splitting are
different constructions; neither silently replaces the other.

The balanced port has a further exact result. Filling its primitive top
cycle replaces only the zero eigenvalue by 20 under unit cell metrics,
preserves its degree-9 invariant hidden factor, and has external-minimal
dimension 12. After integral basis change its upper Hodge term is dense
and must include the transformed state metric on both sides.

No regular/polyhedral realization, cellular collapse, simple-homotopy
equivalence, operadic attachment, or homotopy classification is inferred
from a matrix, a Smith form, or equal Gram energies.

## 1. The integral orthogonal-splitting criterion

Let G be a positive-definite rational metric on Q^N, and let W be a
rational subspace. If U is a rational full-column basis of W, its
G-orthogonal projector is

    Pi = U (U^t G U)^(-1) U^t G.

The following conditions are equivalent:

1. There is F in GL_N(Z) whose first columns span W and whose remaining
   columns span W-perp-G over Q.
2. Pi has integer entries.
3. Z^N = (W intersect Z^N) direct_sum (W-perp-G intersect Z^N).

Proof. If F exists, `Pi=F diag(I,0) F^-1` is integral because both F and
F^-1 are integral. If Pi is integral, every integer x splits as
`Pi x + (I-Pi)x`, both summands are integer, and idempotence makes their
intersection zero. Their rational spans are W and its complement. Each
summand is a free abelian group; choose its integral basis. Concatenating
these bases gives an integral basis of Z^N, hence a unimodular F. This
also proves the equivalence with condition 3. No integral square root of
G and no orthonormalization is needed.

For a symmetric pencil K+zG and dual external loads E, take the rational
Krylov space

    W=span{G^-1 E, (G^-1 K)G^-1 E, ..., (G^-1 K)^(N-1)G^-1 E}.

Self-adjointness makes W and its G-orthogonal complement invariant.
Thus the criterion decides exactly whether THIS observed/hidden
decomposition has an integral unimodular adapted basis. It is not a
criterion for every conceivable chain contraction or nonorthogonal
realization of the same transfer.

### Actual unit-spring obstruction

Use the addressed Theory308 21-state unit-metric energy and external
loads `E=diag(B,1)`, where B is the native all-ones 20-vector. Exact
reconstruction gives dim(W)=11, dim(W-perp)=10, and

    Pi[1,1] = 19/48,       lcm(all entry denominators) = 48.

The code checks `Pi²=Pi`, `Pi^t=Pi`, `Pi K=K Pi`, and `Pi E=E` exactly.
The test suite independently forms the whole 21-step Krylov matrix Q,
computes a basis V of ker(Q^t), and reconstructs
`Pi=I-V(V^t V)^-1 V^t`; it obtains the same entire projector. The frozen
receipt pins its digest, addressed fractional witness, and dimensions.
The noninteger entry rules out a unimodular integral 11+10 orthogonal
spectral split. It does not rule out a rational split, which is already
proved, or an integral nonorthogonal chain normal form, constructed next.

Hostile positive control: with

    F=[[1,1],[0,1]], G=F^-t F^-1,
    K=F^-t diag(2,3) F^-1, E=F^-t e0,

the projector is `F diag(1,0) F^-1`, an integral non-symmetric matrix.
The service accepts this split: the criterion is G-self-adjointness, not
Euclidean symmetry or diagonality of G.

## 2. Constructive graph-incidence normal form

Let A be the signed edge-versus-vertex incidence matrix of a connected
graph with N vertices and R edges. Each row has one +1 and one -1;
parallel edges are allowed. Choose a root, list the other vertices, and
choose a spanning tree. Set

    F=[e_i for nonroot i, B],       B=(1,...,1)^t.

F is unimodular: adding its other columns with negative signs to its
last column leaves the root unit vector. Permute the tree rows first.
The first N-1 columns of the permuted A F have the block form `[T;M]`.
The tree's root-deleted incidence matrix T is unimodular: remove a
nonroot leaf and expand its unique incident column, inductively reducing
to the empty determinant 1. Its signs depend only on the declared row
orientations. Therefore

    W = [[T^-1,0],[-M T^-1,I]] times (row permutation)

is integer unimodular and

    W A F = [[I_(N-1),0],[0,0]].

The companion constructs both W and its integer inverse explicitly, and
checks the equality. This is reusable for any connected signed incidence
receiver; arbitrary square-zero matrices are outside this particular
spanning-tree constructor.

### Apply it to the addressed K7 spring

The pinned native carrier is `theory173-k7-incidence-carrier.json`, SHA256
`3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011`.
Its A=d4 has 120 rows and 20 columns. Every row is verified to be a
signed dual-graph edge, and the deterministic spanning-tree pass reaches
all twenty facets. No synthetic incidence surrogate is substituted.

The Theory308 integer extension is

    D = [ A          0  ]
        [ 0          1  ] p
        [ 0          1  ] q
        [ m ell     -m  ] r,
    d3'=[d3,0,0,0].

Choose C4 coordinates `[nonroot old facets, scalar y, B]`. This defines
an explicit unimodular 21-square matrix P. First apply the graph row
normalization in the old C3 block. Then subtract `m ell_i` times the
nineteen unit pivot rows from row r; replace q by q-p and r by r+m p.
Finally order the C3 rows as `[19 old pivots,p,r,q,101 remaining rows]`.
All these operations are integer elementary operations or permutations.
If Q is the inverse of their row-operation matrix, the result is

    Dbar = Q^-1 D P = [ I20       0 ]
                     [   0       t ]
                     [   0       0 ]
                     [   0       0 ] (101 lower-complement rows),
    t = m ell B = m sum(ell).

In these coordinates `d3bar=d3' Q` has zero first 22 columns. Its
remaining 101 columns are checked to be independent. Consequently the
integral kernel of d3bar consists EXACTLY of the first 22 integer
coordinates: if the other coordinates have zero image, independence
over Q already forces them to be zero. No rational saturation inference
is substituted for an integer lattice statement.

### Explicit chain contraction and extension class

In normal coordinates let h:C3->C4 send each of the first twenty unit
generators to its paired C4 generator and send every other generator to
zero. Let ip be the coordinate projection retaining all other generators
in both degrees, and the identity in lower degrees. Then

    I-ip = h Dbar  on C4,
    I-ip = Dbar h  on C3,

and the lower differential commutes with ip because it vanishes on the
cancelled generators. These are explicit integral chain-homotopy
identities. Transport with P and Q gives an integral contraction of the
original chain complex; it removes twenty contractible unit pairs.

The remaining map into the two cycle coordinates is `(t,0)^t`. Hence

    t != 0: H4=0, H3=Z plus Z/|t|;
    t == 0: H4=Z, H3=Z².

As usual Z/1 is omitted. Lower homology is unchanged. The extension
class from Theory308 is not lost: after cancelling the primitive scalar
attachment it is exactly `delta(B)=m sum(ell) [r]`. Reversing the spring
orientation changes its sign, not its torsion order. A top lift of B
exists precisely when t=0; for nonzero m this is exactly sum(ell)=0.
Neither nonzero multiples of B nor scalar corrections repair t!=0.

The bounded literal API `reduce_k7_integer_port(ell,m)` reconstructs this
certificate for a 1x20 integer port with entries of absolute value <=64
and a nonzero integer m of absolute value <=64. It rejects booleans,
floats, fractions, expression strings, malformed dimensions, and budget
overflow. These caps are service budgets, not theorem bounds. Its
output explicitly disclaims ordinary spectral truncation and regular
cell collapse. The lower-level constructor retains full P,Q,Q^-1,
metrics, and h for reconstruction.

The root-facing `integer_port_certificate(value)` uses the exact fields
`coefficient='Z'`, `receiver='addressed-K7-integral-core'`, `degree` an
integer 1..8, and `port` a flat list of twenty integers in -8..8. This
closed interface rejects strings, booleans, and extra fields as well.
For degree 2 and port `[1,0,...,0]` it returns core degree 2 and H3 equal
to `Z plus Z/2`, with exact reconstruction flags and explicit nonclaims.

## 3. Preserve metrics, not just the chain differential

Write the original cell metrics as H on C3 and G on C4. A basis change
`x=P u`, `c=Q v` sends them and the lower energy to

    Hbar=Q^t H Q, Gbar=P^t G P,
    Kbar=Dbar^t Hbar Dbar=P^t (D^t H D) P.

Loads are dual: `Ebar=P^t E`. Because P is unimodular, det(P)^2=1;
the full determinant, generalized characteristic polynomial, and every
regular external response are exactly unchanged. Neither transformed
metric is replaced by an identity. Original matrices can be recovered
using the integral inverses, and the original CW maps remain pinned in
the Theory308 construction rather than being redescribed as normal-form
cell attachments.

For the actual unit-metric receiver the C4 metric is

    Gbar = [[I19, 0, 1_19],
            [  0, 1,    0],
            [1^t, 0,   20]],       det(Gbar)=1.

This nonorthogonality is necessary, not a defect in the chosen tree.
Any unimodular integral basis containing the primitive vector `(B,0)`
and orthogonalizing it from all other columns would have Gram matrix
`diag(C,20)` with integer C. Its determinant would be `20 det C`, but
a unimodular change from the unit metric has Gram determinant 1. That
is impossible. This smaller obstruction also explains the upper-Hodge
covariance issue below.

### Exact dynamic compression of the integral core

Partition the transformed pencil, keeping only the last integral C4
coordinate b and eliminating its twenty unit-pair coordinates c:

    Q(z)=[[C(z),B(z)],[B(z)^t,A(z)]], Ebar=[Ec;Eb].

At parameters where C and the full pencil are both nonsingular, define

    S=A-B^t C^-1 B, F=Eb-B^t C^-1 Ec, R0=Ec^t C^-1 Ec.

Block Gaussian elimination gives

    Ebar^t Q^-1 Ebar = R0 + F^t S^-1 F,
    det Q = det C det S.

The same statements hold as rational-function identities; evaluation at
a singular eliminated block is still forbidden by this chart. In the
unit spring S is a scalar rational function with reduced numerator
degree 11 and denominator degree 10. R0 is nonzero and F depends on z.
Thus this is NOT an ordinary one-state pencil realization, and does not
contradict the already proved external minimum 11.

The receipt preserves all coefficients, det C, the full degree-21
characteristic polynomial, and exact probes z=1,3. At z=1 the response is

    [[36927077860,441176960],
     [441176960,490451159]] / 1912530437.

For this receiver the gcd of det C and det Q is exactly the inherited
degree-10 invariant hidden determinant factor (the characteristic factor
evaluated at -z, with its even-degree sign). This equality is checked
exactly, not inferred from degrees. The full eliminated determinant has
degree 20 and is NOT itself the hidden-spectrum factor. The old invariant
hidden sidecar is separately retained, even where its poles cancel from
external transfer. For an arbitrary partition Schur denominators and
their cancellations cannot be identified with invariant hidden modes.

## 4. Balanced filling and the full upper Hodge term

For sum(ell)=0 the residual t vanishes, so `(B,0)` is an integral cycle.
Theory308's separate relative-Hurewicz argument supplies an actual
spherical map with this cellular degree vector for its constructed CW
space. That existence proof is retained; matrix square-zero alone is
not used to manufacture an attaching map. Add that 5-cell with positive
rational C5 metric w. Its upper contribution to the degree-4 ENERGY is

    Kup = G b w^-1 b^t G,

where b is the degree-5 boundary in the original C4 basis. In normal
coordinates `bbar=P^-1 b=e_last`, so

    Kup_bar = Gbar bbar w^-1 bbar^t Gbar.

The two Gbar factors are mandatory. Adding merely `bbar bbar^t/w`
changes the receiver. The test at w=3/2 checks exact covariance; the
upper operator's trace is 40/3, not 2/3.

For unit C4 metric, the balanced lower energy K satisfies K b=0 and
`b^t b=20`. Therefore Q^21 splits orthogonally over Q as span(b) plus
b-perp; the filling changes the eigenvalue on span(b) from 0 to 20/w
and leaves the entire restriction to b-perp unchanged. In particular

    chi_filled(lambda)
      = (lambda-20/w) chi_unfilled(lambda) / lambda.

This is a rational orthogonal argument, not an integral orthogonal
decomposition. The integral determinant obstruction above still applies.
For E=diag(B,1) the filled response has zero cross entries,
`T11(z)=20/(z+20/w)`, and the scalar-y response is unchanged by filling.

For the actual balanced port `ell=e0^t-e1^t`, w=1, exact independent
observer reconstruction gives

    full dimension21; observed dimension12; hidden dimension9

both before and after filling. The identical hidden characteristic factor
is frozen in the receipt. The top boundary is primitive and injective;
it kills H4, leaves H3=Z², and introduces no H5. Consequently this is not
a homology-preserving replacement for the native K7 ball. It is a
specific filled extension with its own declared spectrum and topology.

## 5. Hostile controls and authority boundaries

Compare the degree-2 spring with unit weights and the degree-1 spring
with spring-cell metric weight 4. They have exactly the same K and G in
the original coordinates and exactly the same transformed Kbar,Gbar
(P does not depend on m). But their remaining integral degrees are 2
and 1, respectively, and H3 is `Z plus Z/2` versus Z. Their lower metrics
and chain boundary records cannot be identified. The constructive normal
form therefore retains the torsion distinction that energy cannot see.

The Theory308 realizations are nonregular CW structures: the extra
3-spheres have one cell whose entire boundary is collapsed to a vertex.
When |t|>1, the displayed one-column residual map also cannot itself be
an incidence matrix of a regular CW structure on those listed cells,
since regular codimension-one incidences are 0 or +/-1. Conversely,
unit entries do not certify a regular cellular free face. The dense
integral changes here prove an algebraic chain contraction, not a
sequence of geometric collapses of the original space. A distinct
subdivided regular realization with changed cells/metrics is neither
constructed nor excluded by this argument.

Other hostile checks cover disconnected or non-edge incidence rows,
orientation reversal, arbitrary port sum (including negative m), a
nonorthogonal positive metric with an integral projector, singular
eliminated blocks despite a regular full pencil, invalid literal data,
and the incorrect metric-free upper term. The independent projector
reconstruction and exact generic small-graph reconstruction avoid
relying on numerical eigenvalues or agreement of Smith counts alone.

Authority is written finite-dimensional/integral proof and exact rational
computation, not Lean kernel verification. Corpus, blind benchmark halo,
trajectory-policy, and campaign-level integration belong to the main
agent's separate recurrent lanes and are not represented as executed
by this packet. No search, source proximity, or code success automatically
promotes a claim.

Remaining frontier: portable lattice-aware spectral minimalization with
explicit gluing/discriminant data when Pi is fractional; regular native
cell realizations with declared metric and response equivalence; and
future ports/metric changes that reopen the inherited hidden block.
The present finite integral normal form does not close those questions.

Reproduction:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest -v apoly.test_theory309_metric

The receipt is generated by `apoly/theory309_metric.py` and compared
exactly in the test suite once frozen. All original source files remain
unchanged; this packet is append-only evidence for main-agent review.

The complete 16-test audited run passed in 11.830 seconds. A separate
Sage computation rebuilt D directly from the raw carrier, constructed
the whole Krylov matrix and its column-space Gram projector without
importing the production helpers, and recovered rank 11 and entry 19/48.
It also checked the integer Smith diagonal, P's unimodularity, and the
balanced characteristic-polynomial identity. Its first diagnostic
invocation used an unavailable Sage matrix `.copy()` method; replacing
that local copy operation by `matrix(ZZ,D)` produced the passing run.
No mathematical result was inferred from that failed invocation.
