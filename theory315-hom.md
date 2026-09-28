# Theory315 — the full varying-linear comparison locus

Baseline `6ad629b9e1cdc4e23a3ef273299922ff79f950f2`; blind packet
`theory315-blind-lie-condensed.md` was frozen before this lane. Coefficients
are Q. The actual augmented noncommutative DGAs S,T, differential and shifted
Hom contraction are those of Theory313/314. `automatic_promotions = 0`.

## 1. Unary choices are now part of the moduli problem

Write D=-d on the reduced shifted carrier V, with |sx|=|x|-1. Both S and T
have 14 ordinary basis elements, reduced shifted dimension13, and reduced
cohomology dimension11. The differential is active: du=v. The source has
ub=v and the target also has aa=v. Neither is graded commutative.

Let delta be the full Hom differential and (P,I,H) its inherited contraction.
The linear term is now **any** degree-zero chain map, including singular and
non-quasi-isomorphic maps. It is not silently set to the identity or assumed
to preserve multiplication. Every such map has the complete parameterization

    f1 = I theta1 + delta lambda1,

where theta1 ranges over all 35 homogeneous cohomology-map coordinates and
lambda1 over all 38 degree-minus-one native unary coordinates. There are 51
raw degree-zero native unary coordinates. These are domain counts, not a
dimension claim about the eventual algebraic solution locus. Completeness
follows from delta H+H delta=1-IP: take theta1=P f1 and lambda1=H f1.
The constructor rejects a nonchain f1 rather than removing its defect.

All maps are augmented and extend strictly unital by f1(1)=1 and higher
components zero on unit inputs. This extension does not require f1 invertible.

## 2. Complete higher equations with the actual f1

Expanding B_T F=F B_S gives, for 2<=n<=5,

    delta f_n = R_n,
    R_n = f_(n-1) B2S - sum_(i+j=n, i,j>=1) b2T(f_i,f_j).       (1)

The source insertion B2S includes the sign (-1)^(sum of preceding shifted
degrees). Each f_i has shifted degree zero, so no further block-crossing
sign is inserted on the target side. In particular

    R2 = f1 b2S - b2T(f1,f1),
    R3 = f2 B2S - b2T(f1,f2) - b2T(f2,f1),
    R4 = f3 B2S - b2T(f1,f3) - b2T(f2,f2) - b2T(f3,f1).

Thus replacing the two f1 terms by identities would solve the wrong problem.
At every stage retain **all** choices

    f_n = H R_n + I theta_n + delta lambda_n,   subject to P R_n=0. (2)

The theta/lambda coordinate counts in arities2–5 are respectively
255/538, 1495/5232, 7707/42417, 36459/306900. No sparse support restriction
defines the domain; sparse examples below are exhibits only. Unary and lower
parameters occur polynomially in (1), including the quadratic f1 equation.
Once all earlier equations hold, B_S^2=B_T^2=0 implies delta R_n=0. The code
checks this closedness exactly before repair.

**Completeness theorem.** Equations (1)–(2), including the unary chart, describe
every bounded strictly unital comparison on this native pair through arity5.
Given a solved family, z_n=f_n-H R_n is closed, and theta_n=P z_n,
lambda_n=H z_n reconstruct it by the Hom identity. Conversely each parameter
choice satisfying the sequential projection equations solves the complete bar
equation. Induction proves both directions, and `parameters_of` implements
them. A failed projection is retained at its first arity; nonexistent higher
components are not manufactured. This theorem is not inferred from pilots.

The first projected equation is exactly the cohomology algebra-map condition
on P f1. Thus a chain isomorphism can fail before any higher choice is relevant.
For instance f1 doubles a and fixes every other reduced basis vector. It is
an invertible chain map, but on a,t their nonzero product at is not scaled:
P R2(a,t)=at. No theta2, exact gauge, or later component can repair this.
The receipt retains all coordinates of this obstruction, not only this one.

## 3. A nonidentity, non-strict, all-arity positive family

For arbitrary rational s,k define f1 on each cohomology basis letter h by
f1(h)=s^|h|h (ordinary degree), and set f1(u)=ku, f1(v)=kv. This is a chain
map for every s,k. Except special degenerate choices it is not a strict
DGA morphism S→T. The constructor finds its higher terms without being given
an identity-linear comparison:

    f_n(a,a,b,...,b) = (-1)^(n-1) s^n u,
    f_n(u,b,...,b)   = (-1)^(n-1) k(s-1)s^(n-2) u,  n>=2,       (3)

and all other reduced coordinates vanish. Formula (3) includes s=0; the
exponent n-2 is nonnegative, with s^0=1.

**Direct all-arity proof.** Cohomology products preserve ordinary degree,
so the cohomology terms of R2 cancel. The two remaining coordinates are
s^2 v on (a,a) and k(s-1)v on (u,b). Since D(u)=-v these give (3) at n=2.
For n>=3 no positive source binary product has output a,b or u, so every
source insertion in a supported higher component vanishes. Products of two
higher outputs vanish because u*u=0. A higher output u can multiply a
positive target input only on its right by b; its f1 coefficient is s and
b2T(u,b)=-v. Therefore each successive coefficient is multiplied by -s.
This proves every bar equation at every finite arity. There is no analytic
completion claim. The service exports only arities through5.

For s!=0 the induced map on cohomology is invertible; this is an A-infinity
quasi-isomorphism even when k=0, so f1 itself need not be a chain isomorphism.
For s=0 it kills positive cohomology but remains a valid strictly unital
comparison. Pilots (s,k)=(2,3),(-1/2,0),(0,5) check these distinct regimes.

This proof was obtained after the unrestricted unary residual constructor.
Formula (3) is a useful explicit subfamily, not a declaration that every
solution has such a basepoint or that the entire varying-f1 locus is linear.

## 4. Lower moduli are still essential away from the identity stratum

Compose the (2,3) family with the independently checked source automorphism
exp([b2S,eta]) from Theory314. The resulting nonidentity-linear family has
nontrivial theta2,theta3 and higher components. Recover every parameter with
(2). Keeping theta2 and the recovered exact gauges but setting theta3 and
above to zero fails first at arity4. Restoring the recovered lower choices
repairs the entire family through5. The JSON retains the actual projected
failure. A second test includes the active exact source gauge, not merely
cohomology components, and performs a full round trip.

This is a bad-section obstruction inside a soluble stratum, whereas the
cohomology-product obstruction above excludes the whole fibre over that f1.
Those meanings are deliberately distinct. Theory314's logarithmic linear
torsor description is retained for its identity-linear fibre only; no
global linearization over arbitrary unary algebra-map loci is claimed.

## 5. Verification and scope

`tests/test_theory315_hom.py` checks unary basis/gauge recovery, direct full
B_T F-F B_S expansions (independent of the residual assembly), the three
positive regimes, genuine first obstruction, lower-choice failures and
repairs, identity-stratum compatibility, exact rational coefficient guards,
nonchain maps and wrong arities. The native receipt is generated from checked
constructors, not entered as asserted success labels.

The theorem remains specific to the actual S,T pair and its supplied Hom
contraction. A changed native pair would require its own validated differential,
products and contraction. This is neither universal strictification nor a
filtered mixed-Hodge realization. The commutative filtered same-object
construction is separate, in `theory315-transfer.md`.
