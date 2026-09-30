# Theory328 — independent ambient membrane and native-anchor review

Fresh cross-assigned skeptical review by the orthogonal geometric lane.
Baseline `be948d40a09af157bb23d0d8cbea1f9b420e8962`.
Advisory receiver-local assessment, not theorem promotion or agreement counted
as authority. `automatic_promotions=0`. Only this review file is written.

## Inputs, pins and method

Initial proof/code pins inspected:

| Input | SHA256 |
|---|---|
| theory328-hodge.md | `b0edaf0d918801e354431aa4f125656e25d71ef04bad49ba16572ee865107c45` |
| apoly/theory328_hodge.py | `a456f76ae9dfd79f5ddae9b53d70c54c77094e0870a36a84251b5c8c81edede7` |
| apoly/test_theory328_hodge.py | `384fe9dfe7ec584d992e0ea8355d156086175d73408118fd2f544617058c2f62` |
| theory328-hodge-source-review.json | `ef4e16f2556a254daf9d0be957b6cf1f99b22774513216b89184fb4452b56334` |

Read all new written mathematics and code/tests. Read necessary inherited
Theory327 fixed-cut topology and finite suffix operator, Theory325 product
quotient normalization and coalgebra SDR proof/review, and the actual native
log-wedge formulas. These were necessary proof inputs, not a full historical
trust replay. After the campaign blind freeze, inspected the exact primary
mirror passages: Asakura1402.0074v2 main.tex570–780, and KLM math/0409116v1
AJKLM.tex790–850,1040–1156. Their hashes are respectively
`eeb7e95f6cdaa0230c909eab867eb89027e01a94a67bf7652cd6277412c8be4a`
and `b1abf974da5472e55c0b83549280e93d03730b4e1c31c03e1e771ee74cc8634e`.
No source mirror, reviewed code, atlas, grammar or runtime was changed.

Independent calculations used Sage rational functions without importing the
new module for the generic product relation and ruled-strip wedge sign.
Separate native probes composed the inherited projection, finite R and
inclusion directly, without importing the new implementation. Bounds and
exact results are below; none of these samples proves a global analytic or
all-arity theorem merely by its count.

## 1. Actual Abel lift, lattice endpoint and quotient normalization

The product relation is exact for algebraically independent a,s:
`z^2=(x-a)(ax-1)` and `y^2=x^2 F_a(x)F_a(1/x)` gave zero residuals.
No entered square root or fitted scalar was used by this reconstruction.
On the upper half-sector, denominators and x-zero cannot occur on the real
s-interval. F_a(x) has no open-interval zero; its endpoint factors are simple
in1-s^2. A chosen square root may therefore be fixed holomorphically on a
local simply connected parameter region and evenly in s. The actual definition
w2=y/(x*w1), rather than an independent sign choice for a second square root,
fixes the quotient cut and its parity. At s=0, w2 has a simple zero and x2'
has a simple zero, so their quotient extends. The theta reparametrization
removes endpoint square roots. The two endpoint tangent directions are
retained as the prescribed Eold attachments, not merged as a single point
on the resolution.

The first Abel differential is odd, giving zero first period. The second
is the actual closed elliptic path differential. The lattice endpoint
u2(1)=lambda2 is indispensable for the strip: its end edges really are
constant after lattice quotient. A scalar contraction of arbitrary torus
coordinates would fail because r*lambda need not be a lattice vector.
This is a real guard, not an analogy to a vector-space homotopy.

The missing short lemma identified during review concerns nonzero lambda2.
Writing u=s^2 gives `x2=(u+a)/(a*u+1)` with derivative
`(1-a^2)/(a*u+1)^2`, confirmed independently. This is a simple arc between
distinct branch points a and1, avoiding0,infinity. Its two-sheeted elliptic
lift is a nonseparating simple closed curve: after removal of that lift,
the remaining branch monodromy still connects both sheets. Hence it is a
primitive nonzero homology class. The elliptic Abel period embedding then
gives lambda2!=0, without a numerical period evaluation. This justifies
finite torsion hits on the comparison loop. Alternatively a collapsed
lambda2=0 comparison edge would have required a separate case.

The Kummer normalization has coefficient1, not1/2: x=x1,
t=x1*x2,y=x1*w1*w2 give
`dx wedge dt/y=(dx1/w1) wedge (dx2/w2)` by direct cancellation.
A parameterized strip is pushed forward as a chain; no quotient-degree
division is inserted in that pushforward integral.

## 2. Strip orientation, actual boundary, caps and effectivity boundary

With orientation ds wedge dr, the r=0 edge is the original elliptic path
and r=1 is the negative comparison loop. Direct wedge calculation gives

```text
integral_0^1 H^*(du1 wedge du2)
 =(1/2)[u1 du2-u2 du1+lambda2 d(c*u1)].
```

The generic formal polynomial residual was zero. Since u1 vanishes at
both ends, integration by parts gives precisely `+integral u1 du2`.
The opposite rectangle orientation would negate it. Thus the sign of I
in the membrane and the later minus sign from KLM are distinct and correct.

The comparison loop really backtracks on the rational branch curve:
P is two-torsion and lambda2 is a lattice vector, so l(1-t)=l(t).
The min(t,1-t) cap is consequently a native continuous cap on its strict
transform, with fixed projective tangent [0:1] at torsion passages.

The quotient strip cannot simply be lifted through Kummer fixed points.
Its relative-boundary interior perturbation and excision are essential.
Collapsing the two constant end edges to marked vertices leaves finitely
many boundary hits (with the nonzero-period lemma above). Generic interior
avoidance uses real codimension4 versus dimension2. The resolution is an
isomorphism on the remaining surface. In each O_P1(-2) neighborhood, radial
collars retract linking paths onto the zero-section; sphere caps close the
remaining loops. Adjusting the exceptional path by the *prescribed* Eold
function-cut arc makes the resulting boundary the exact one-chain gamma,
not merely a representative of its winding or homology class.

An interior perturbation must be a homotopy relative to this boundary. Since
the product holomorphic two-form is closed, its strip integral is then
unchanged; it is not valid to perturb without this homotopy qualification
and silently retain the raw integral. The collars' contributions are handled
by shrinking excision, not falsely declared zero for every finite collar.
Rational/exceptional caps themselves pull back the holomorphic two-form to
zero. Smooth lifted forms and the analytic endpoint square-root charts give
local integrability and shrinking collar contribution. In a local resolution
chart the holomorphic form is a smooth multiple of du wedge dv; the fibre
radius shrinks while the finitely patched projective link directions have
bounded piecewise-analytic variation. This supports the stated limiting
chain/current realization and integral class, with period ambiguity retained.

The construction leaves W_a and therefore does not weaken its integral
winding obstruction. It is a geometric ambient-chain recipe, depending on
actual Abel integrals and declared sphere-chart choices. The service does
not emit the cap coordinates, subdivisions, triangulated chain or elliptic
quadratures. Those effectivity debts must remain attached to the output;
the written geometric construction is neither absent nor a computational
chain compiler merely because its companion validates rational identities.

## 3. Raw KLM functional is not the regularized normal function

In the n=1 KLM example, dimension m=2 and codimension p=2 leave a prefactor
tau^-1; the membrane term is -tau*integral_Gamma Omega. Curve-log terms
vanish on this holomorphic two-form by dimension. Thus the raw functional
is exactly `-m I(a)` in the displayed homological Tate/branch convention,
modulo periods. This is consistent with the source's explicit logarithm
branch sign discussion. The factor1 from the quotient pullback above is not
changed by calling the target a Kummer surface.

Asakura km12 only supplies a logarithmic residue plus an F2-adjustable
holomorphic remainder in a quotient. It does not identify this raw membrane
representative with an explicitly evaluated regularized representative.
The actual integral-period gauge, raw-to-Asakura sign/Tate identification,
and subtraction of the specified log term remain open. Differentiation on
compact local subsectors is justified by the branch-fixed smooth path
parametrizations; it supplies no center-uniform remainder bound, globally
patched Gauss–Manin primitive, forcing coefficient or named-parameter
nonvanishing certificate. These distinctions are mathematically necessary.

## 4. Native all-arity transfer retains the anchor

The inherited SDR is an actual Laurent coalgebra SDR, not just a unary
projection; its perturbation series is finite on every input length.
For degree-zero Ibar,Pbar and degree-one R, the following exact arguments
independently reconstruct the new claims:

```text
b_C(I R P)+(I R P)b_C=I(b_B R+R b_B)P=0,
(I R P)^2=I R(P I)R P=I R^2 P=0,
Delta(I R P)=(I P tensor I R P)Delta.
```

The graded tensor sign in the final identity is exactly the shifted-prefix
Koszul sign. It gives J-relative data, not an identity-prefix operation.
On `(sf0[1],sc0)`, the actual composed Rhat and its coproduct are zero,
whereas the identity-prefix expression retains the nonzero tensor with
Rhat(sc0)=-s*b[-1]. The implementation and independently composed probe
agree on this cheapest explicit hostile. A new acyclic coherent correction
would be needed to remove J; a renamed receiver cannot do so.

On compact-support K, p intertwines actual wedge by dlog z with the finite
unary action. Consequently `Rhat_1=ip*r_K` there. With h=-sH, the graded
commutator calculation
`b(h r_K)-(h r_K)b=(id-ip)r_K` uses both
`b h+h b=id-ip` and `b r_K+r_K b=0`. It therefore proves the native unary
homotopy with the stated sign. This is not a full higher module-algebra
identification on K, nor a singular-Betti enhancement.

Tate comparison requires both v and the supplied log input ell to receive
tau^-1 scaling. Scaling v alone does not make the log action commute.
This precise inherited finite guard must be stated, and the all-arity
native coalgebra construction must not be advertised as an unconstructed
Tate-scaled singular-cochain map. F compatibility and old-W obstruction
remain in their advertised scopes.

Independent composed probes checked22 words of lengths4–7 at new gauges
3/7 and-2/5, including actual Laurent exponents10001 and-10003 and repeated
boundary words with nonzero higher cores. Every chain anticommutator,
square and anchored coproduct check passed. The new focused suite separately
passed all7 tests. These are bounded companions to the complete composition
proof, not an all-arity sampling argument.

The two strict-producer separators are exact. On [0,1], integral(t dt)=1/2
but strict AW integration gives0 (or1 with the opposite vertex convention).
On connected noncompact C*, a compact-support smooth idempotent function
is zero; the c_i*e=c_i relations then kill the degree-one images of any
strict multiplicative B-to-forms map. Neither result obstructs coherent
A-infinity/E-infinity comparison or the ordinary de Rham chain theorem.

## Review disposition and requested refinements

No blocking correction to the stated local algebraic/geometric construction
or its raw normalization was identified. Three explicit proof/guard
refinements were requested from the lane owner: nonzero primitive lambda2
and collapse of constant rectangle end edges before finite-hit excision;
relative-boundary homotopy preservation of the closed-form integral; and
both v/ell Tate scaling. These are refinements of the same construction,
not additional independent mathematical families or permission to increase
authority automatically. Final amendment pins and acceptance follow below.

Keep unchanged: fixed-W obstruction; absent emitted cap/chain coordinates;
Asakura regularized normalization and effective bounds; global de Rham
primitive; identity-prefix correction; full singular-Betti multiplicative
comparison; native categorical arrow; and all broad benchmark gates.

## Amendment inspection and final disposition

The owner installed all requested clarifications in theory328-hodge.md,
final SHA256
`b7662cfa534b0f930ecaa90f4beea929c321a6074cff448d94b78c825eb3d34d`.
I inspected the exact additions: the primitive/nonseparating c2 argument,
constant end-edge collapse, the boundary-relative homotopy preserving the
closed-form integral, and both v/ell tau^-1 scaling. They address the
identified proof-presentation and guard issues without changing the question
or weakening the retained effectivity/normalization debts. Code, tests and
source-review pins above are unchanged. No historical evidence is rewritten
by this review.

Accepted as the stated **geometric ambient membrane recipe and raw functional**
plus **native J-anchored all-arity construction and exact scoped separators**.
There is no unresolved blocking correction at those scopes. This review does
not upgrade the geometric recipe into emitted finite chain data or the raw
functional into effective Asakura regular data. No broad benchmark gate,
full singular enhancement or authoritative atlas/grammar claim is promoted.
