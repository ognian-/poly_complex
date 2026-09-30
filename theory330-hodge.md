# Theory330 — cut-local finite parts and actual changes of contraction

Baseline `02211a841a79365b8f6006e0e10470072aaa1857`; fresh blind packet frozen
in `07a356ec8a173eb42709420ecea5ea987723e4f3`. Conditioned receiver-local work.
`automatic_promotions=0`. No mirror, atlas, grammar, current configuration or
historical proof is changed by this lane. Exact polynomial companions,
written smooth arguments, corrected source lemmas and source-wide claims
retain separate authority. All standing broad benchmark gates remain open.

## 1. The actual primitive has an exact principal part

Keep Theory328/329's actual resolved Kummer family, cut, orientation and
product square roots, the negative-axis logarithm branch, and Eold attachments:

`x(s)=(a s^2+1)/(s^2+a)`, `x2=1/x`,
`z(s)=-i s(a^2-1)/(s^2+a)`, `y=(x-1)z`, `-1<=s<=1`,
`0<|a+1|<1/8`, `Im(a)>0`.

The meromorphic PF primitive is the inherited `r^2 B`, not a newly chosen
regulator lift. Theory329 derives its actual cut pullback. Simplifying that
rational identity gives the **entire** four-term expression

`omega_a = D^*(r^2 B) = i(c[-4] s^-4+c[-2] s^-2+c[0]+c[2] s^2) ds`,

where

`c[-4]=-3a/[2(a-1)(a+1)^2]`,
`c[-2]=(-2a^2+5a-2)/[2(a-1)(a+1)^2]`,
`c[0]=-c[-2]`, `c[2]=-c[-4]`.

This is not just a truncated asymptotic expansion. There is no `s^-1`
coefficient. Its polar part has the single-valued meromorphic primitive

`P_a(s)=i(-c[-4]/(3s^3)-c[-2]/s)`,
`dP_a=i(c[-4]s^-4+c[-2]s^-2)ds`.

The nonzero even leading pole still makes the **unsubtracted** ordinary
integral and symmetric Cauchy principal value divergent. A primitive along
this real cut is not a smooth ambient Gauss–Manin primitive on the surface.

## 2. A prescribed finite part, an actual cutoff correction, and its ambiguity

For the fixed s-coordinate and symmetric puncture define

`FP_s integral omega = lim_(eps->0+) [integral_[-1,-eps]cup[eps,1] omega
                         -i(2c[-4]/(3eps^3)+2c[-2]/eps)]`.

Literal integration of each of the four monomials proves this limit exists:

`FP_s integral omega/i=-2c[-4]/3-2c[-2]+2c[0]+2c[2]/3`
`                       =4(a-1)/(a+1)^2`.

The finite-epsilon error is exactly
`-i(2c[0]eps+(2/3)c[2]eps^3)`, not an unstated numerical remainder.
At `a=-1+i/16` the prescribed finite part is exactly `64+2048i`.
This is a boundary primitive expression, **not** an evaluated regulator or
its Picard–Fuchs forcing. Its pole at a=-1 persists; no center-uniform
bound, holomorphic F2-adjusted jet or nonvanishing theorem follows.

To realize a local correction, choose any smooth cutoff chi on [-1,1]
equal1 on a neighbourhood of0 and0 near both endpoints. Such a cutoff can
be built from the usual exp(-1/t) plateau. Then

`omega_a^chi=omega_a-d(chi P_a)`

extends smoothly through0: there it is just
`i(c[0]+c[2]s^2)ds`. The derivatives of chi are supported away from0,
where P is smooth. Integrating separately on the two punctured intervals
and using chi=0 at endpoints proves

`integral_-1^1 omega_a^chi=FP_s integral omega_a`.

Any two such cutoffs differ by the derivative of a smooth compactly supported
function away from0, so the corrected integral is independent of chi.
If instead one subtracts P over the *whole* interval, its regular remainder
integral must retain the endpoint correction `P(1)-P(-1)`; dropping it
produces a different value.

The matching of the two sides is a real guard. Replace the local primitive
on s<0 by `P+C_-` and on s>0 by `P+C_+`, with independently chosen constants.
The corrected one-form is still smooth near0, because chi is constant
there. Its integral is, however,

`FP_s integral omega + C_+ - C_-`.

An actual single common meromorphic germ forces the constants to match.
Separate punctured-side choices allow arbitrary complex ambiguity. Smooth
parameter-dependent constants similarly leave an arbitrary parameter-dependent
jump unless their matching is certified. Our rational companion makes an
entered constant jump explicit; it does not solve this normalization problem.
Nothing here certifies coordinate independence under a changed s-coordinate.

Still missing: an actual ambient patch/current, overlap and admissibility
checks, every moving-boundary differentiation term, the raw KLM-to-Asakura
Tate/sign/period-gauge identification, the F2 correction and effective estimates.
Closed-period annihilation by L3 remains inherited; it does not fill these holes.

## 3. Actual changes of radial contraction on one common receiver

Let M be a fixed open convex smooth domain in R^n containing three declared
points p,q,r and every simplex used. Let I integrate actual smooth forms on
all smooth singular simplices, with the ordered front/back AW cup. For each
p, let h_p be the actual straight-line radial contraction from p. It obeys

`d h_p+h_p d=id-epsilon_p`,

where epsilon_p evaluates functions at p and vanishes on positive-degree
forms. The polynomial companion computes h_p by translating to p, applying
the inherited origin formula, and translating back. This is an actual radial
integral, not a graph label or an assigned cochain scalar.

Define the bilinear product defect

`E(alpha,beta)=I(alpha wedge beta)-Ialpha cup Ibeta`.

It is a degree-zero chain map and `E(constant,beta)=0`. Hence the existing
first product homotopy `K_p(alpha,beta)=E(h_p alpha,beta)` satisfies
`partial K_p=E` for every p. We use the Hom differential

`partial F=delta F-(-1)^k[F(d alpha,beta)+(-1)^|alpha|F(alpha,d beta)]`

for a bilinear operation of degree k. This fixes every sign below, including
nonclosed inputs.

Put `D_pq=h_q-h_p`. Its unary Hom differential is
`partial D_pq=epsilon_p-epsilon_q`; it is **not** a closed unary homotopy.
Define the actual degree-minus-two comparison

`J_pq(alpha,beta)=-E(D_pq h_p alpha,beta)`.

The graded composition rule gives

`partial(-D_pq h_p)=D_pq-(epsilon_p-epsilon_q)h_p`.

The second term outputs constants and is killed by E. Consequently

`partial J_pq=K_q-K_p`.

There is a concrete nonzero witness on the standard triangle. For
`p=(0,0)`, `q=(1,0)`, `alpha=dx wedge dy`, `beta=dx`,
`h_q h_p alpha=y/2`. Literal edge integration gives

`J_pq(alpha,beta)(edge12)=1/4`,
`K_p(alpha,beta)(triangle)=-1/12`,
`K_q(alpha,beta)(triangle)=1/6`.

Thus dropping J leaves an actual nonzero basepoint-change defect.

## 4. A genuine next comparison, not an all-arity assertion

Let `A_pqr=J_pq+J_qr-J_pr`. Its Hom differential is0 by cancellation of
the K differences. Every h annihilates constant inputs, so
`A_pqr(epsilon_p alpha,beta)=0`. Define the degree-minus-three operation

`N_pqr(alpha,beta)=A_pqr(h_p alpha,beta)`.

Since A has even degree-minus-two, the graded composition rule gives

`partial N_pqr=A_pqr(id-epsilon_p)=J_pq+J_qr-J_pr`.

This is the complete next comparison equation on actual smooth singular
cochains in every dimension and degree. On a two-dimensional form carrier N
vanishes for degree reasons; three dimensions provide genuinely nonzero
native polynomial N witnesses and nonzero defects when N is omitted.
Explicitly, on the standard tetrahedron take `p=0,q=e1,r=e2`,
`alpha=dx wedge dy wedge dz`. Then `N(alpha,dz)` is minus1/12 on each
edge03,13,23, while `A(alpha,z)` is plus1/12 on precisely those edges.
Here `N(alpha,z)=0`, so its full Hom boundary uses the nonclosed input
`d(z)=dz`; discarding that term or N fails the actual next comparison.
The companion includes interval, triangle and tetrahedron integrals with
the exact affine pullback and factorial monomial formula. Finite checks
stress the written all-degree Hom argument; they do not prove it by sampling.

This concerns **changes of the first product homotopy**. N is not an arity-three
Stasheff operation for an all-arity de Rham A-infinity morphism. M is one
common receiver, not a cover assembled from unrelated local contractions.
Naturality is retained only for maps commuting with the declared radial
contractions (in particular appropriately pointed affine maps). Arbitrary
smooth naturality, compact-support preservation, overlap descent and higher
cover coherence, relative W/Tate realization and the categorical Kähler
arrow/nonlinear moment remain missing. Connectivity of a patch graph supplies
none of these maps or coherences.

## 5. Fresh exact-source challenge: a false direct sum and a repaired lemma

Read only the existing mirror of Genlik–Janda, **2609.36509v1**, *From 3-spin
to Negative r-spin: Limits of Cohomological Field Theories and Tautological
Relations*. TeX `2_nd_Paper.tex` SHA256
`3bf3d60e6b1d2f5e83a5bb77da4cf5703616b2c2f5a2e05f258c94e18d0c5df7`;
archive SHA256
`ad12fb53985d02597bc9814b81c9ad537b1417c1ebfe49d5e69e6c505cc5686a`.
Read spans100–310,665–725,1210–1235,3370–3597. No redownload or mirror edit.

The source's polar quotient at703 is algebraic; it is not a finite-part
current. Its graphwise limit statement at267–280 combines every stable-graph
factor before specialization, retaining stable `n>0`, restricted insertions,
the discriminant and formal Puiseux coefficient rings. The graphwise proof
has not been independently reconstructed by this lane. No theorem there is
transported to the marked Kummer cut or to arbitrary Hodge cycle production.

The linear-functional extension lemma at3582–3593 uses the claimed direct sum

`S=Q[epsilon,t,Delta^-1] direct-sum t^-1 Q[epsilon,t^-1,Delta^-1]`,
`S=Q[epsilon,t^+-1,Delta^-1]`.

It is false. The **actual** source discriminant at1223 is
`Delta=(-1)^(r(r-1)/2)[(-1)^(r-1)r^r t^(r-1)-(r-1)^(r-1)epsilon^r]`.
For r=2 it is `4t+epsilon^2`, and the nonzero element

`1/Delta=t^-1(1-epsilon^2/Delta)/4`

belongs to both alleged summands. For every r>=2, writing
`Delta=c t^(r-1)+d epsilon^r`, the nonzero overlap witness is
`t^(r-2)/Delta=t^-1(1-d epsilon^r/Delta)/c`.

Nevertheless, the lemma's **extension conclusion survives**, with a different
proof. Put `A=Q[epsilon,t,Delta^-1]`, `B=Q[epsilon,t^+-1]`,
`A0=Q[epsilon,t]`. The polynomial Delta is not divisible by t. The UFD
Q[epsilon,t] therefore gives `A intersection B=A0`: if
`f/Delta^k=g/t^N`, then `t^N f=Delta^k g`; coprimality implies
`Delta^k` divides f. For a Q-linear functional phi on A vanishing on A0,
define `phi'(a+b)=phi(a)` on A+B. The intersection calculation makes this
well-defined and zero on B. Extend from A+B to S as Q-vector spaces.
This proves exactly the extension needed by the source's relation passage,
but gives no canonical splitting or multiplicative polar projection. We
falsify the printed proof step, not the repaired lemma or the paper's overall
Chow conclusion. The wider source proof remains source-scoped and unaudited.

## 6. Public interface, bounds, evidence and remaining debt

`apoly/theory330_hodge.py` supplies `fixture('cut'|'comparison')`,
`receive_packet(dict)`, `certificate()` and an explicit `--output` evidence
generator. Inputs and nested outputs are copied; unknown fields or changed
receiver, order, branch, authority and global-output claims are rejected.
Cut inputs use bounded canonical rational-complex parameters in the actual
sector, epsilon in(0,1/4], and an explicit side-constant jump. Polynomial
comparison service bounds are dimension1..3, polynomial degree0..1 and
bounded rational basepoints. These are computational bounds, not limits on
the written smooth arguments. No automatic broad-gate discharge is emitted.

The focused tests independently reconstruct the Laurent antiderivative and
polar derivative, retain endpoint and side-constant hostiles, exercise actual
basepoint-change and triple equations in all receiver degrees, use nonclosed
forms, check a nonzero triangle J and tetrahedron N, reconstruct affine
Stokes and source overlap witnesses, and attack schema/resource/non-aliasing
guards. `theory330-hodge.json` is generated from the actual implementation.
Executed `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python
tests/test_theory330_hodge.py -v`: all13 focused tests passed. An independent
generic symbolic reconstruction, importing no campaign implementation, also
returned zero residuals for both the inherited rational cut pullback minus
the four-term expression and the finite-part simplification. It ran in the
actual Sage10.9 / SymPy1.14.0 installation, not the historical10.7 setup.

Scoped outputs: fixed-coordinate cut-local principal-part correction and
prescribed finite part with explicit independent-side ambiguity; genuine J/N
comparison operations on one common convex smooth receiver; exact source
counterexample and repaired functional-extension lemma. Remaining debts are
the ambient moving-boundary/regulator normalization, global support/filtration/
Tate-correct integration descent and native categorical realization. Nothing
here changes Hodge exhaustion, Lie rigidity, solid/perfectoid comparison or
the standing hard obligation statuses.
