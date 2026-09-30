# Theory331 — conditioned peer challenge of completion and Hodge

Baseline `0a9383c1ad20cd315671ee4c04470e5b1becb870`. This reviewer is a
**reused, conditioned/nonblind skeptic**, not a fresh blind sentinel or a
second independent exact-source reader. Root commissioned a read-only attack
on the requested scopes. No completion/Hodge owned file was edited by this
reviewer. Source-paper authority remains attributed; SHA256 pins were checked,
but this packet does not audit those papers' source-wide theorems.
`automatic_promotions=0`; all conclusions are advisory to main adjudication.

## Completion: topology, section lifting, invisible H1 and completed tensor

For the declared product topology the equality

`C(T,D^omega)=C(T,D)^omega`

is exact: continuity into a product is equivalent to coordinate continuity.
Under W's product-subspace topology, `C(T,W)` consists precisely of such
families having finite outer support **at each point**. The moving-layer
section shows it is not the direct sum of `X=C(T,D)`. Compactness does not
upgrade these pointwise supports to a uniform finite support.

The connecting-image guard is supplied, not assumed. The coordinatewise
negative-principal-part section `D->E` is continuous because every individual
K/A coordinate is discrete; it preserves inner zero coordinates. It lifts
every continuous T-section, so `C(T,E)->X` is surjective. Continuous
zero-preserving division sections similarly prove divisibility, and the DVR
Baer argument then proves injectivity of the **ordinary** section modules.

The pure-shift Roos map has finite sums in each outer coordinate. Its kernel
reconstruction uses only finite sums and continuous deletion of initial zero
coordinates, preserving pointwise finite support. It gives
`lim1(C(T,W),s)=X^omega/C(T,W)`. Surjectivity of the actual section quotient
makes the stationary connecting image exactly Delta(X), yielding the stated

`H1=X^omega/(C(T,W)+Delta(X))`.

For `p_r(n)=d` when `n<=r`, and `p_r(infinity)=0`, each p_r has finite
clopen support. Every point sees an eventually constant sequence and hence
zero old H1 class. Nevertheless a decomposition `p=w+Delta(c)` forces the
unique eventual diagonal `c(n)=d`, `c(infinity)=0`. A nonzero discrete
inner coordinate makes this discontinuous. Thus the section H1 class is
nonzero even though **every** point evaluation vanishes. No pointwise quotient
or naive `C(T,old H1)` identification is justified.

The initially compressed same-site derived-limit justification was an
explanatory gap, not a false mathematical claim. At the reviewer's request the
author added the tower-category bridge: objectwise exact stalk is left
adjoint to diagram i_*, so diagram i_* preserves injective resolutions;
it commutes ordinary lim and i_* is exact. Therefore

`Rlim_sheaves(i_*N)=i_*Rlim_modules(N)`.

The updated paragraph was inspected. There is no new hypothesis and no
all-sheaf exact-product claim. Both initial and clarified proof digests are
retained in the JSON history.

The finite-free comparison is also correct in its actual category.
`L=C(T,k) tensor_k A` embeds with image exactly the locally constant A-valued
sections. Compactness reduces such a section to finitely many clopen cells,
and evaluation on those cells proves injection. The adic section
`h(n)=x^n, h(infinity)=0` is not locally constant near infinity, proving
failure of surjectivity before completion.

L is A-free. Its derived reductions are therefore ordinary
`L/x^N L=C(T,A/x^N)`; finite-dimensional discrete coefficients give that
identification. Polynomial representatives give surjective section reduction
bonds. The inverse-limit topology on A identifies the limit with C(T,A), and
countable lim1 vanishes. Hence

`Rlim_N(L tensor_A^L A/(x^N))=C(T,A)[0]`.

No uncompleted tensor, unbounded complex or solid-tensor theorem is inferred.
The discrete-M_x hostile genuinely forbids **every** continuous lift, since
its forced negative principal parts cannot be eventually constant.

## Hodge: actual tube, scalar-exact obstruction and finite total signs

The local chart is native: w1 at the pole is nonzero, w2'(0) is nonzero, and
the Jacobian of `Psi(sigma,nu)=(x(sigma)+nu,w2(sigma))` is -w2'. The
simultaneous involution acts freely because its first elliptic point is not
two-torsion. This yields an actual regular Kummer chart after shrinking, but
does not provide an effective/uniform radius or a full-cut global tube.

Extending the smooth corrected cut form by real projection and a normal
cutoff gives a legitimate local smooth one-form/current. It is not asserted
to be beta-dQ. Adding u*ds preserves the cut restriction but changes ambient
curvature, so the noncanonicity and regulator debt are substantive.

For the actual meromorphic beta, its normal coefficient has a nonzero
sigma^-5 term. Its sigma derivative therefore has a nonzero sigma^-6 term.
The derivative `partial_nu beta_sigma` has pole order at most4: the x1/w1
branch factors are regular, and x1',x2' are O(sigma). Hence the coefficient
of d sigma wedge d nu in d beta has the stated nonzero leading pole. Since

`d(beta-dQ)=d beta`

on any punctured local branch where Q is smooth, no scalar exact correction
can make **this beta** smooth across the polar point. This does not forbid
a nonexact counterterm, another connection/right-hand side, a regularized
current, or merely extending the tangential cut data. The normal sigma^-1
coefficient is not a Poincare residue of a logarithmic closed form.

The common-center cover condition is strong enough for the claimed
restrictions: every radial path stays in each convex overlap. Its union is
star-shaped at those centers. With fixed global input complex
Omega(V) tensor Omega(V), restriction of the target singular cochains gives
literal Hom restriction; arbitrary Cech inputs are not being transferred.

For `D=delta_Cech+(-1)^p partial_Hom` and `F=(K,J,-N)`, the total
components are

`partial K=E`, `delta K-partial J=0`, `delta J-partial N=0`.

The mixed terms in D squared cancel because restriction commutes with the
Hom differential. There is no quadruple component for at most three members.
In the nonclosed beta=z witness, using +N instead of -N leaves 1/6 on the
three specified edges. Thus the signs survive an independent reconstruction,
with all nonclosed-input terms retained. Four cover members, arbitrary covers,
arbitrary Cech-de-Rham inputs and all-arity transfers remain outside scope.

## Checks, source pins and bounded verdict

The current Sage launcher reran the two focused suites with bytecode writing
disabled: completion11/11 and Hodge11/11 passed. These are computational
checks, not proofs of the countable or smooth conclusions above.

A separate generic SymPy1.14.0 reconstruction imported no campaign module.
Starting from the actual product beta, it returned zero for the normal
Laurent identity residual, zero for the order6 contribution of
partial_nu beta_sigma, and zero for the stated order6 curvature coefficient
residual. The complete reproducing probe is retained in the JSON.

The JSON pins every reviewed proof/code/test/companion and the Hodge source
packet. It also records hash-verified read-only mirror pins for
2609.28141v2, 2403.08472v3, 2609.37665v1 and math/0409116v1. Those source
claims are not promoted by agreement or by digest verification.

Bounded verdict: no mathematical error found in the requested native scopes;
the one derived-sheaf explanatory bridge was supplied. Stronger topology,
solid/perfectoid transport, global regulator normalization, broader cover
coherence and formal verification remain open. No standing hard gate is
discharged by this review, and root alone integrates authoritative changes.
