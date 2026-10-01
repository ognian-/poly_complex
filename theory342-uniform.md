# Theory342 — intrinsic finite diagram modules and coherent image sections

This is a native advisory proof/module/test packet, before corpus exposure.
Parent sequence-delivery baseline is
`1d3fb6acfc80014f4af381f503bdc185569cbb58`; prospective foundation is
`09c4989bb3c075622c1e3ad08bbbe2c1dbc76c7c`. Root read the twelve selected
declarations before releasing constructors. The fresh blind packet froze at
SHA-256 `0f69e729f8cc39e41fa2ac51e10713da41a38e42c9dfafcec72a81416f3bd2cb`.
This role is reused from the completed retrospective; it is not the fresh
blind sentinel, a new independent origin, or an extra vote. Root alone
adjudicates atlas/grammar authority; `automatic_promotions=0`.

Necessary unchanged parent inputs are `theory341-uniform.md`, SHA-256
`2d8d43fd149c8edc7c962eef3ea3d09afe4a77b6870fb8ee9ce843395e3d33c0`,
and `apoly/theory341_uniform.py`, SHA-256
`cac88e35e139f003078d6ed8454597babbfe8011aabc8d596cedce7567f7e6d7`.
Their addressed descent operator and exact row transformations are inputs to
the new extraction, not old evidence replayed as a trust ritual.

## 1. Receiver and two distinct questions

Fix a prime ell, B>=1, and `R=F_ell[[x]]/(x^B)`. On an arbitrary finite
addressed directed multigraph with N nodes and E edge occurrences, retain
actual alpha_e,beta_e,h_e in R, including loops, parallel edges and nonunits.
There is no unit hypothesis and no unsupplied next differential. Set

    D:R^N -> R^E,  (Du)_e=beta_e u_source-alpha_e u_target.

This is an R-linear map. The ordinary diagram has compatible chosen sections
for the entered defect h exactly when `[h]=0` in `coker D`; its gauges are
then an affine torsor for `ker D`. This is the necessary Theory341 theorem.
Here we retain the intrinsic R-module structures on kernel, image and
cokernel, not just their field dimensions.

A different question is whether one can choose all solutions coherently as
an R-linear function of every compatible defect: a section
`s:im D -> R^N` with `D s=Id`. A pointwise RREF solution, or one successful
defect, does not answer this second question. We construct such an s exactly
when it exists in this finite receiver, and otherwise give an obstruction
against every R-linear s. This is not canonical choice or naturality across
a category of changing diagrams.

## 2. Constructive Smith reduction over this specific ring

For a polynomial c in R define v(c) as its first nonzero exponent; put
v(0)=B. Every nonzero c is `x^a w` with w a unit. A unit has an explicit
finite inverse: if `w=sum w_j x^j`, set

    z_0=w_0^-1,
    z_n=-w_0^-1 sum_(j=1)^n w_j z_(n-j),  1<=n<B.

Coefficient convolution verifies wz=1 mod x^B. This uses the field inverse
of the nonzero constant coefficient, not division by x in R.

On the remaining submatrix choose a nonzero entry with minimal valuation a.
Swap its row and column into the next diagonal position and multiply its
row by the inverse of its unit factor. Its pivot is now literally x^a.
Every entry of the remaining matrix is divisible by x^a. If c is such an
entry, the finite coefficient shift

    q=sum_(j=0)^(B-a-1) c_(j+a) x^j

has `x^a q=c` exactly in R. Subtract q times the pivot row to clear the
column, then q times the pivot column to clear the row. These are invertible
elementary operations over R; their inverses change the subtraction sign.
Clearing rows first does not disturb the pivot row. Clearing its remaining
columns then does not disturb the zero entries below the pivot. Previously
finished diagonal entries remain unchanged throughout.

All entries in the next remaining block still have valuation at least a:
sums and products in the elimination cannot introduce a lower exponent.
Repeat until the remaining block is zero. Each nonzero pivot removes one
row and column, so the procedure terminates. The result is

    U D V = diag(x^a_1,...,x^a_r,0),
    0<=a_1<=...<=a_r<B,  U,V invertible over R.             (1)

The constructor retains U,V, both inverses and every elementary operation,
and checks (1) and both inverse products by exact truncated convolution.
No PID over an arbitrary coefficient ring, general Smith black box, field
rank approximation or infinite power-series computation is assumed. This
argument proves reduction for every finite matrix over the stated R.

## 3. Cyclic classification and explicit generators

Write `R_l=R/(x^l)` for 1<=l<=B. In the normalized coordinate of a pivot
x^a, its kernel is `x^(B-a)R`, isomorphic to R_a if a>0 and zero if a=0;
its image is `x^a R`, isomorphic to R_(B-a); its cokernel is R_a if a>0
and zero otherwise. The maps from these cyclic quotients are explicit
multiplication maps, so their asserted annihilators are exact. Unmatched
source or target coordinates contribute R_B. Hence

    ker D = sum_(a_j>0) R_(a_j) + R_B^(N-r),
    im D  = sum_j R_(B-a_j),
    coker D = sum_(a_j>0) R_(a_j) + R_B^(E-r).             (2)

These are isomorphisms induced by (1), not only equal dimensions. Actual
kernel generators are `V e_j x^(B-a_j)` and unmatched `V e_j`. Actual
cokernel representatives are `U^-1 e_j`, taken modulo im D, and unmatched
ones. Actual image generators are `U^-1 e_j x^a_j`. The constructor retains
each generator, its length, its ambient lift and its induced coordinates.
It verifies that all displayed x-chains form a field basis and that each
length's next x-power is zero.

Each R_l is indecomposable. Indeed `dim_F R_l/xR_l=1`. If it were a direct
sum of two nonzero modules, both summands would have nonzero quotient by x:
`M=xM` would imply `M=x^B M=0`. Their quotient dimensions would therefore
sum to at least two, a contradiction.

The multiset of lengths in (2) is intrinsic and complete for the displayed
module isomorphism type. For a sum of R_l, let r_j be the field rank of
multiplication by x^j, with r_0 its dimension and r_B=r_(B+1)=0. A summand
of length l contributes `max(l-j,0)`. Consequently

    number of length-l summands = r_(l-1)-2r_l+r_(l+1).    (3)

Thus every isomorphism preserves the recovered lengths. Conversely equal
length multisets identify the explicit cyclic direct sums in (2). This
establishes classification/extraction for these finite R-modules, not
classification over unspecified rings or of infinite support modules.

## 4. Independent induced x-action, with the quotient actually defined

Use the parent's coefficient matrix A of D over F_ell. Let X0,X1 be block
nilpotent multiplication by x on source and target. Actual polynomial
linearity gives `A X0=X1 A`, so im A is invariant under X1 and ker A under
X0. This invariance is necessary before forming the quotient action.

The parent's RREF gives an invertible field matrix T with

    T A=[nonzero reduced rows;0].

Let r=rank A and pi be the last EB-r rows of T. Then
`ker pi=im A`: inclusion follows from pi A=0, and equality follows from
their common dimension r. Lift quotient coordinates by
`eta=T^-1[0;Id]`, and put

    X_coker=pi X1 eta.                                   (4)

Because im A is X1-invariant, any two lifts differ by a vector whose X1
image still lies in im A. Thus (4) is well-defined and
`pi X1=X_coker pi`; `pi eta=Id`. T and eta need not be R-linear. We do not
erase the coefficient action after field elimination or mistake this
pointwise lift for a module section.

For the kernel, the parent's basis has identity values on the free RREF
coordinates. Apply X0 to each basis vector and read its free coordinates
to obtain X_kernel; check that the inclusion intertwines it with X0.
For the image use the actual pivot columns of A and T's first r rows as
their inverse coordinate map; again verify ambient intertwining. Each
induced action has Bth power zero. Formula (3) now extracts lengths from
these independently defined actions. The implementation compares them to
the Smith generators and lengths, rather than trusting either route alone.

The entered defect class is pi h. Its vanishing and the least j with
`X_coker^j pi h=0` are intrinsic, even though the displayed coordinates
depend on T. A nonzero class remains an obstruction, with the inherited
exact left-null functional and all local-edge solubility data retained.

## 5. Exact module-linear image-section criterion

There is an R-linear section on im D if and only if every nonzero pivot
in (1) has valuation zero. The zero map is included: its image is zero
and has the unique section.

For sufficiency, let J:R^E->R^N retain the first r coordinates and kill
the rest. When all a_j=0, the normalized map is diag(Id_r,0), and

    S=V J U,       D S D=D.                              (5)

Therefore S restricts to an R-linear section on im D. `I-SD` is a kernel
projection, while DS is an image projection; both are idempotent. Exact
ring-matrix products verify these identities. For compatible h the chosen
gauge `u(h)=-S h` satisfies h+D u(h)=0 and is R-linear in h. All gauges for
one h remain `u(h)+ker D`, including its full cyclic structure in (2).

For necessity, suppose one normalized pivot is x^a with 0<a<B. Its image
generator y=x^a e_j is nonzero and satisfies `x^(B-a)y=0`. Every preimage
z has jth coordinate satisfying `x^a z_j=x^a`, hence
`z_j=1 mod x^(B-a)` and

    [x^(B-a)](x^(B-a) z_j)=1, hence x^(B-a) z_j !=0.      (6)

The entire annihilator product need not equal the monomial: higher terms
may survive when a>B/2. For example B3,a2,z_j=1+x gives x*z_j=x+x^2.
Only the displayed nonzero leading coefficient is forced for every lift.

An R-linear section would send the zero relation of y to the zero relation
of its preimage, contradicting (6). Other coordinates or kernel additions
cannot change this coordinate. Transporting by U^-1 and V gives the actual
target generator, annihilator and normalized source coordinate functional
retained in the receipt. This excludes EVERY R-linear image section, not
only the selected algorithm or a bounded search.

When sections exist, their differences are precisely
`Hom_R(im D,ker D)`. Here im D is R^r, so there are
`ell^(r dim_F ker D)` sections on the image. The displayed S is one finite
choice, not a canonical section; its arbitrary extension off im D is not
counted in that formula. A field-linear RREF image selector always exists,
but when (6) holds its x-commutator on the actual image must be nonzero.
The implementation constructs and retains that commutator explicitly.

## 6. Actual equal-rank and pointwise-success separators

At B2/F3 retain two addressed nodes, each with its own loop, all defects0,
and all quotient actions alpha=1. With beta=(1,2),

    D_first=diag(0,1), coker D_first=R_2.

With beta=(1+x,1+x),

    D_second=diag(x,x), coker D_second=R_1+R_1.

Every alpha and beta is a unit in both diagrams. Both field matrices have
rank2, kernel dimension2 and cokernel dimension2, on the same addressed
graph. Their cokernel x-power ranks are (2,1,0) and (2,0,0), respectively.
They are nonisomorphic modules. The first has an actual image section;
the second has none. Unit arrow actions do not make their difference a
unit, nor do they establish coherent image choice.

At B3 the same graph gives diag(0,1) versus diag(x,x^2). Both field ranks
and kernel/cokernel dimensions are3, but the cokernels are R_3 and R_1+R_2.
Their x-power ranks (3,2,1,0) and (3,1,0,0) recover the distinction.

A nonunit edge with alpha=beta=x at B2 and defect h=x is soluble for that
specific defect. Its image is (x), but (6) forbids a module-linear image
section. The receipt retains the individual gauge, full kernel torsor,
annihilator obstruction and nonzero RREF x-commutator together.

Conversely RREF can fail to be module-linear even when a module section
exists. The actual edge/loop diagram with polynomial matrix
`[[x,1],[0,x]]` at B2/F3 has Smith diagonal `(1,0)` and free image R_2.
Its field selector lifts the image vectors `(x,0)` and `(1,x)` by different
source summands, violating x-linearity. Equation (5) nevertheless constructs
an actual module section. The certificate retains both selectors. Thus the
new criterion is not merely testing the old field selector's commutator.

These do not repair the full-tail problem. Theory341's identity-action
triangle with cycle x^B is zero in R_B but nonzero on the actual full
principal-part class x^(-B-1), mapping to x^-1 through the named escape
injection. Its cycle obstructs every ordinary full gauge. The inherited
symbolic receipt retains this proof/witness and explicitly does not execute
the chosen infinite Baer retraction or section. New finite classification,
or a finite section produced by (5), does not infer infinite descent.

## 7. Literal receiver, validation and authority

`PrincipalPartInvariantInput -> NativePrincipalPartInvariant`, with proposed
executor `principal-part-module-invariants`, has modes `intrinsic-cokernel`,
`module-section`, `same-rank-hostile`. Every mode constructs the addressed
operator, all three intrinsic modules, actual cyclic generators and image
section/obstruction. The hostile mode requires two supplied diagrams on the
same addressed graph, equal field fingerprints and different cokernel
lengths; it verifies the separator rather than accepting a claimed label.

The written proof allows every prime ell, B>=1 and finite multigraph.
Literal bounds remain prime ell<=31, 1<=B<=4, 1<=N<=5 and 0<=E<=8;
polynomials have exactly B literal coefficients in [0,ell-1]. Node/edge
IDs are distinct nonempty strings of length<=64. Exact field sets,
incidence endpoints, coefficient, realization, choice, authority, baseline
and freeze guards are checked. Bool/float lookalikes, unknown fields,
changed graphs in a hostile pair, false module-nonisomorphism claims and
continuous/solid/canonical promotion casts are rejected. Caller packets,
returned witnesses and later fixtures do not alias one another.

The author’s twelve focused tests passed under the actual absolute launcher
`/home/ogi-agent/.local/bin/glibc-local-run
/home/ogi-agent/.local/sage-10.9/bin/python`, with repository apoly on
PYTHONPATH. Independent polynomial convolution checks UDV on all16 inputs
for all256 two-by-two matrices over R2/F2 (4,096 evaluations). A separate
column-rank oracle checks ambient quotient x-power ranks. All256 named
two-parallel-edge cases retain direct polynomial solubility enumeration
(4,096 gauge probes), kernel x-action checks and exact solution counts.
Other tests retain positive finite sections/projections, pointwise success
without module section, both equal-rank examples, B1/primes through31,
empty/disconnected graphs, identity loops, strict guards, JSON round trips,
noncanonical authority, the repaired nonmodule-RREF split control, intrinsic
defect annihilator and the inherited full-tail witness. These are bounded
exact companions; §§2–5 are the unrestricted fixed-R proof.

Pre-publication skeptical review corrected equation(6)'s former overstatement
of the whole annihilator product; only its leading coefficient is forced.
Root added a thirteenth B3,a2 all-lifts regression retaining three distinct
nonzero products. The exact section criterion is unchanged. The final
campaign validator, not this earlier author inventory, records the current
executed test total and interpreter.

No Lean authority is claimed for this classifier. No arbitrary-ring Smith
theorem, canonical/functorial choice, continuous or solid realization,
infinite selected section, categorical category-relations package, algebraic
cycle producer or standing hard-gate discharge is supplied. The strongest
successor is covariance/relative comparison of these intrinsic modules and
sections in an explicitly restricted arrow category, or a genuine
topological/full-module receiver with its comparison maps and tail controls
constructed independently. This finite normal form does not freeze those
research frontiers.
