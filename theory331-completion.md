# Theory331 — continuous sections of the native completion interfaces

Baseline `0a9383c1ad20cd315671ee4c04470e5b1becb870`, the closed Theory330.
This is a reused, conditioned completion specialist, not a fresh blind
reader. The root froze the separate fresh all-four blind packet before
authorizing the source contrasts in section7. This packet supplies written
native proofs and bounded exact companions for main adjudication;
`automatic_promotions=0`. No prior completion theorem or receipt is rewritten.

## 1. Supplied parameter, topology, coefficients and site

Fix a finite discrete field `k=F_ell`, `S=k[x]`, `A=k[[x]]`, and `K=k((x))`.
The algebraic modules, inclusions and coefficient restriction `S->A, x->x`
are precisely Theory330's:

```text
M = direct-sum_j S e_j,                 U = direct-sum_j A e_j,
M_x = direct-sum_j k[x,x^-1] e_j,       E = U_x = direct-sum_j K e_j,
R = {(f_j) in product_j A : v_x(f_j) -> infinity},
R_x = R[1/x],                         D = E/U = direct-sum_j K/A,
W = direct-sum_r D,                    I = E direct-sum W.
```

Supply `T=N union {infinity}` with isolated finite points and neighborhoods
`{infinity} union {n>=N}` at infinity. It is compact Hausdorff and profinite:
the finite clopen partitions into `0,...,N-1` and the remaining tail have
inverse limit T. This actual parameter is not an inferred perfectoid space.

A has its x-adic coefficient-product topology. K has its **Tate valuation
topology**, with neighborhoods `x^N A` at0, for integer N. Every one of
`M,U,M_x,E,R,R_x` is supplied the subspace topology in the coordinate
product `product_j K`. In particular R is supplied a weaker topology than
its uniform x-adic completion topology. This is a new declared receiver,
not a claim that the two topologies coincide. Each K/A is discrete because
A is open. Supply D the subspace topology in `product_j(K/A)_discrete`,
W the subspace topology in `product_r D`, and I the finite product topology.

Let `C(T,N)` mean ordinary continuous maps with pointwise operations;
the resulting section module is treated as an **abstract** coefficient
module, not as an object of a derived category of topological modules.
No topology on C(T,N) is used in the Roos construction. The topologies above
make addition and fixed scalar multiplication continuous, so these section
modules and all asserted module maps are well defined. M and M_x remain
S-modules, not A-modules. The restriction of coefficients on R,R_x is
essential: an A-series acting on a polynomial need not be polynomial.

Retain the same base `B=C/(Z+iZ)` and the same inclusion `i:{0}->B`.
The new objects are literally `i_* C(T,N)` on this site. T is an external
coefficient parameter, not an unannounced change of base to `B cross T`.
Constant sections and evaluations are actual maps to and from the old
point-supported coefficients. Exact product-preserving i_* identifies all
stated Roos and fracture complexes with their stalk complexes. Since stalk
pullback is exact, i_* also preserves injectivity for the ordinary constant
coefficient sheaf category. Coefficient localization at x is still not the
geometric puncture `B minus {0}`, which erases these sheaves.

## 2. Continuous polynomial fracture with an actual lift

For f in K let `P_-(f)` be its finite negative Laurent principal part. The
negative Laurent polynomial subspace in K is discrete: its intersection
with the open subgroup A is0. P_- is continuous, since it is constant on
each coset f+A. It is k-linear, not S-linear: `P_-(x*x^-1)=0`, while
`x P_-(x^-1)=1`.

An f in R_x has valuations tending to infinity and a common finite
denominator. Only finitely many coordinates have negative valuation;
each has a finite negative principal part. Thus `P_-(f)` belongs to M_x.
Coordinatewise P_- defines a continuous map `R_x->M_x` for the supplied
product-subspace topologies. The remainder `f-P_-(f)` belongs to R and
depends continuously on f. Hence the actual continuous k-linear lift

`f |-> (f-P_-(f), -P_-(f))`

splits the S-linear difference map `(r,m)|->r-m` as a map of topological
k-vector spaces, though not as an S-linear map. This supplies a lift of
**every** continuous T-section, without a continuous-selection assumption.
Theory330's algebraic intersection `R intersect M_x=M` still applies. Its
topology here is the intersection subspace topology from the same product;
therefore a section into the intersection is continuous into M exactly
when its ambient coordinate map is continuous. We obtain exactness of
ordinary S-modules

`0 -> C(T,M) -> C(T,R) direct-sum C(T,M_x) -> C(T,R_x) ->0`.

Consequently the supplied fibre complex in degrees0,1 has H0=C(T,M) and
H1=0, and gives a homotopy pullback in D(S). Applying i_* binds it to the
unchanged B site. This theorem holds for the declared topologies (indeed
the continuous lift works for any parameter space); it is not a general
claim that C(T,-) preserves arbitrary surjections. The older A-fracture
with branch E instead of M_x reconstructs C(T,U), by the same intersection
and principal-part argument. It does not reconstruct C(T,M).

The target topology is a real hypothesis. If M_x is instead discrete, the
section `h(n)=x^-1 e_n, h(infinity)=0` is continuous in R_x, but its
principal-part lift is not continuous into discrete M_x. In fact no
continuous lift exists: a continuous discrete-valued m is constant near
infinity, while any decomposition h=r-m with r in R forces
`P_-(m(n))=-x^-1 e_n` for every finite n. Those principal parts cannot be
eventually constant. Thus replacing the M_x topology destroys surjectivity
on sections, not just this choice of lift.

## 3. A continuous stationary tower, still in ordinary A-modules

The quotient `pi:E->D` is continuous and surjective. Its coordinatewise
negative-principal-part section `lambda:D->E` is continuous: each inner
coordinate K/A is discrete, each coordinate lift is continuous into K, and
the image has finite inner support. This also shows that the declared
D topology is the quotient topology: continuous pi plus a continuous
section implies that any set with open pi-preimage is open. Lambda is
k-linear and zero preserving; it is not asserted A-linear.

Put `mathcal E=C(T,E)`, `X=C(T,D)`, `mathcal W=C(T,W)`, and
`mathcal I=C(T,I)=mathcal E direct-sum mathcal W`. In particular
`pi_T:mathcal E->X` is **surjective**, with the actual lift lambda composed
with a section. Its kernel is C(T,U) with the supplied subspace topology.

These section modules really are injective ordinary A-modules. For any
nonzero a in A, division by a is a continuous map E->E. For D a continuous
zero-preserving division section is

`d |-> pi(a^-1 lambda(d))`.

It preserves each inner zero coordinate. Applying this coordinatewise to
W preserves finite outer support at each point and is continuous in the
product-subspace topology. Composing a continuous T-section with these
maps proves divisibility of mathcal E, X, mathcal W and mathcal I. Since A
is a DVR, Baer's criterion proves injectivity: every ideal (a) has an
extension of a map to a divisible module by choosing an a-preimage of the
value on a. This is not a claim about arbitrary rings or about injectivity
in a topological module category.

Theory330's A-linear maps

```text
sigma(e,(w_0,w_1,...)) = (e,(pi(e),w_0,w_1,...)),
tau(e,(w_0,w_1,...))   = (e,(w_1,w_2,...))
```

are continuous and satisfy tau sigma=id. They induce actual split-monic
bonds on mathcal I. Pointwise the intersection of all sigma-images is
U cross0; a continuous section into that intersection is exactly a section
of U. Unique compatible preimages then give

`lim(mathcal I <-sigma- mathcal I <-sigma- ...) = C(T,U)`.

The outer-support distinction cannot be erased. Regard mathcal W as the
submodule of X^omega whose coordinatewise continuous functions have finite
outer support **at each t**, not necessarily uniformly over T. A map to
the product is continuous exactly when every coordinate is continuous;
if its image lies in W, it is continuous into the subspace W. Thus this
description is exact. For any nonzero d in D the section w(n) with d in
outer coordinate n and w(infinity)=0 is continuous in W. It has unbounded
outer support globally. In particular `mathcal W != direct-sum_r X`.

## 4. Derived limit and a pointwise-invisible degree1 class

All limits in this section are derived in **ordinary A-modules** (or the
same-site coefficient sheaves). They are not R C(T,-), derived topological
limits, or solid limits. The countable Roos complex is

`product_n N_n --delta--> product_n N_n`,
`delta(v)_n=v_n-p_n(v_(n+1))`, in degrees0,1.

The same-site statement does not assume exact products for arbitrary
sheaves on B. On tower categories, objectwise exact stalk pullback is left
adjoint to diagram i_*; consequently diagram i_* preserves injective
resolutions. It commutes with ordinary limits, and i_* is exact. Applying
these facts to an injective tower resolution gives
`Rlim_sheaves(i_* N)=i_* Rlim_modules(N)`. Thus the following ordinary
module Roos calculation computes this specified point-supported derived
limit, without an all-sheaf AB4* assertion.

Here is an intrinsic justification of its derived authority. Products of
ordinary modules are exact, so these complexes give a cohomological delta
functor on towers with H0=lim. Embed any tower V in the tower
`P_n=product_(0<=j<=n) V_j` with projection bonds, by all its transition
images and its final coordinate v. This is a componentwise monomorphism.
The Roos differential for P is surjective: solve recursively using the
surjective bonds. Hence H1 is effaced by this embedding; higher Roos
cohomology is0. The effaceable delta-functor criterion identifies these
groups with R^q lim. In particular stage injectivity alone does not imply
the Roos differential is surjective.

Let s prepend0 on mathcal W, and `P=X^omega` (product). Define

`L: product_n mathcal W -> P`, `L(v)=sum_(n>=0) s^n v_n`.

Each output coordinate is a finite sum of elements of X; it is an ordinary
A-linear map, not a presumed convergent topological sum. It is surjective:
given p in P choose v_n(t) supported at outer0 with value p_n(t).
Telescoping gives `L(delta(w))=w_0 in mathcal W`. Conversely, if
`L(v) in mathcal W`, then

`w_n=s^-n(L(v)-sum_(0<=r<n) s^r v_r)`

belongs to mathcal W. The difference is a finite sum of continuous W-maps,
its first n coordinates vanish, and deleting them is continuous and keeps
pointwise finite support. It satisfies `w_n=v_n+s w_(n+1)`. Thus

`lim(mathcal W,s)=0`, `lim^1(mathcal W,s)=P/mathcal W`.

Now apply the short exact sequence of actual towers

`0 -> (mathcal W,s) -> (mathcal I,sigma) -> (mathcal E,id) ->0`.

The constant mathcal E tower has ordinary limit mathcal E and lim1=0 by
recursive difference solving. Its connecting homomorphism, computed from
the constant lifts `(e,0)`, is represented by `-Delta(pi_T(e))` in
P/mathcal W. **Because pi_T is surjective**, its image is exactly the
diagonal Delta(X), modulo mathcal W. A nonzero constant diagonal is not
pointwise finitely supported, so `Delta(X) intersect mathcal W=0`.
The resulting exact derived-limit calculation is

```text
H0 Rlim(mathcal I,sigma) = C(T,U),
H1 Rlim(mathcal I,sigma) = X^omega/(mathcal W+Delta(X)),
Hq Rlim(mathcal I,sigma) = 0 for q>=2.
```

No canonical splitting of the derived object is inferred from its
cohomology. Nonzero H1 follows already from the constant-in-T alternating
sequence `(d,0,d,0,...)`, by evaluation at any t and the Theory330
eventually-constant obstruction.

There is a stronger **continuous-selection obstruction**. Fix
`d=[x^-1 e_0]!=0 in D` and define the outer-indexed continuous functions

`p_r(t)=d if t is finite and t<=r; p_r(infinity)=0`.

Each has finite clopen support, so `p=(p_r)` lies in X^omega. At every
finite t the outer sequence is eventually d, while at infinity it is0.
Its image in the old quotient `D^omega/(W+Delta(D))` is therefore0 at
**every** parameter point. Nevertheless its section quotient class is
nonzero. If `p=w+Delta(c)` with w in mathcal W, pointwise finite outer
support forces the unique eventual value c(t)=d at each finite t, and
c(infinity)=0. This forced c is not continuous into D: its nonzero inner
coordinate0 takes a discrete value different from its value at infinity
in every tail neighborhood. This contradiction proves p is not in
`mathcal W+Delta(X)`. Replacing r by r+a for any fixed a>=0 gives the same
symbolic obstruction. Every finite outer truncation vanishes in the
quotient; no prefix computation proves this infinite statement.

Thus the family of point evaluations on H1 is not conservative. In
particular one must not identify this group with C(T,old H1) by evaluating
representatives. Even topologizing old H1 naively does not fix the issue:
W is dense in D^omega for the product topology (finite outer prefixes
extend by0), hence the quotient by W+Delta(D) is indiscrete. Our quotient
is an ordinary algebraic quotient; no Hausdorff/topological-derived
replacement is asserted. The exact sequence and quotient proof rely on
the declared topologies, especially the continuous principal-part lift.

## 5. A native finite-free completed-basechange comparison

Supply the actual rank-one finite-free k-module k. There is a natural map

`L=C(T,k) tensor_k A -> C(T,A)`.

Its image is exactly the locally constant A-valued functions. Any finite
sum of tensors is constant on the finite clopen refinement of its k-valued
coefficient functions. Conversely a locally constant map on compact T has
finite image and is a finite sum of clopen indicators times its A-values.
This description also proves injectivity: any tensor has an expression
using the indicators of a finite disjoint clopen partition, and evaluation
on each nonempty cell shows its coefficient is0 if its section is0.

It is not surjective. The supplied `h(n)=x^n, h(infinity)=0` is continuous
for the x-adic topology of A, but is not locally constant near infinity.
More generally `h(n)=x^(a*n+b)` with a>=1,b>=0 has the same property.
This separator compares actual native section and tensor operations; it
does not arise from merely renaming a formal completion map.

The completed comparison is positive, with an exact derived control.
Because `A=lim_N A/(x^N)` with the inverse-limit topology, coordinatewise
continuity gives

`C(T,A)=lim_N C(T,A/(x^N))`.

As finite-dimensional k-spaces, `A/(x^N)` has basis `1,...,x^(N-1)`.
Taking its coefficient functions proves
`L/x^N L = C(T,k) tensor_k A/(x^N) = C(T,A/(x^N))`.
The section reduction bonds are surjective: lift an A/(x^N)-valued
locally constant section by its finite polynomial representatives at order
N+1. These choices are continuous. Hence their countable Roos lim1 is0.
L is a free A-module, since C(T,k) has a k-vector-space basis. Its derived
tensor reductions are therefore ordinary L/x^N L in degree0. We have
proved the actual ordinary derived x-completion comparison

`Rlim_N(L tensor_A^L A/(x^N)) = C(T,A)[0]`.

This has H0=C(T,A) and H1=0. The h witness has compatible reductions
which vanish on the tail `n>=N`; it appears in completion but not in L.
For `h(n)=x^(a*n+b)` the exact threshold is
`max(0,ceil((N-b)/a))`. Finite rank r extends by finite direct sums, one
mathematical family rather than r independent discoveries. No theorem
about unbounded complexes, arbitrary sheaves, completed solid tensor or
a perfectoid receiver is inferred. This supplies a native bounded input
for such future comparisons, not a discharge of T179's remaining gates.

## 6. Hostile controls and bounded service authority

The compact domain alone gives neither uniform valuation-nullness across
copies nor a single denominator over all its points under our weak topology.
`f(n)=e_n, f(infinity)=0` is continuous into R coordinatewise, but for each
copy cutoff J the value at n=J+1 has valuation0 in copy J+1. It is not
continuous for the **uniform** x-adic R topology, since it never enters xR.
`g(n)=x^-n e_n, g(infinity)=0` is continuous into R_x and every individual
value has a common denominator, but for each proposed uniform denominator
N, choosing n>N gives valuation -n<-N. These are compact-image witnesses,
not noncompactness arguments.

The separate noncompact hostile uses discrete N and
`a(n)=sum_(j<=n)e_j`. Its values lie in R and the map is continuous on N,
but its coordinatewise limit `(1)_j` is not valuation-null. It has no
extension into R at infinity. Finally do not substitute the Laurent
coefficient-product topology over all integer exponents for the Tate
topology: then x^-n would tend to0, and x^n tends to0 in A, while their
product is1. Joint A-action continuity would fail. Our Tate topology
does not have x^-n->0, so that false client is excluded.

`apoly/theory331_completion.py` exposes `fixture(mode=...)`,
`receive_packet(packet)` and deterministic `certificate()` in five modes:
`fracture-sections`, `stationary-sections`, `selection-obstruction`,
`topology-hostiles`, `finite-free-sections`. Exact copied literals retain
the site, support, parameter, coefficients, topology and cochain degrees;
wrong categories, uniform topologies, unknown fields, bool-as-int and
out-of-bound inputs raise ValueError. Arithmetic identity failures raise
ArithmeticError; there is no promotion fallback.

The service accepts only primes2,3,5. It retains finite prefixes of at most8
parameters with exact symbolic moving-monomial or moving-D-layer tails;
sample probes are at most8 parameter values and16 copy coordinates in
0..32. The polynomial tail bounds are copy offset0..8, exponent slope
-4..4, shift -16..16, and denominator0..32. Stationary checks allow
0..16 iterations and x-division powers1..8. Selection thresholds are0..8;
hostile cutoffs/denominators0..32; finite-free orders1..16, slope1..4 and
shift0..8. The full theorem includes all countably many coordinates by
written proof, not extrapolation from these resource bounds. Reported
uniform denominator powers are certified sufficient bounds, not claimed
minimal powers. The finite-prefix and symbolic-tail information remains
separate in the receipt. Tests cover signs at three primes, exact tail
thresholds, hostile receiver/schema rejection, arbitrary supplied
neighborhood witnesses, continuous-layer support, x-division, compatible
finite reductions, no input mutation and full JSON replay.

## 7. Source contrast, independent challenge and residual debt

After the root's blind-freeze signal, this reused reader inspected the
read-only pinned mirror, not a redownload. In
[2609.28141v2](https://arxiv.org/abs/2609.28141v2),
`LocallyAnalyticRepresentations.tex:411-418,711-774,1748-1803`, the default
module and tensor category is solid. The norm-stack embedding uses its
actual norm branch and a convergent cosimplicial codegeneracy; the analytic
representation comparison requires a complete Tate Huber pair of slope
at least1, residual finite type, a group and descent inputs. None supplies
an identification with this ordinary C(T,-) functor. Archive SHA256:
`00f9acf856d667fbcd022be9da2d2bec02e385c8dbdc0a520ac6c6c3a1cd108a`;
TeX SHA256:
`b5748d2e7aa5e7a5abba05c8659ae8328193d1d4f44888e4658bd0d43f0f66bf`.

[2403.08472v3](https://arxiv.org/abs/2403.08472v3),
`general_solid.tex:1-163`, explicitly warns that the ordinary embedding
need not preserve general infinite products. Its compact solid-tensor
comparison is for uniformly bounded-above products in its actual solid
category, with the stated finite-type coefficient context and AB6 index
discipline. We do not import it to A=k[[x]] or to these ordinary section
modules. Archive SHA256:
`220b7f33232e66e06b144fb1fd805abd15c1e26bdd4647e590d640deb6035611`;
section SHA256:
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.

These reads are source-scoped contrast/guards, not proofs of the new
native claims. The root's separate point-supported Rlim skeptic attacked
the topology and quotient proof read-only and confirmed the product-
subspace support description, the continuous principal lift, and Roos
finite-sum/deletion reconstruction. Its retained guard is that the
connecting image equals Delta(X) only after proving pi_T surjective, as
done here. This second challenge is not a second fresh blind example.

The successful cross-interface inputs are the continuous S-fracture and
the rank-one completed comparison, with the ordinary injective stationary
tower explicitly realized on the same site. The selection counterexample
preserves genuine derived debt even when every point sees zero. Remaining
debt is topology-dependent exactness for stronger/uniform receivers;
an actual condensed/solid analytic-ring adapter; unbounded or general
sheaf section/completion exchanges; and formal verification of any
countable analytic claim. No causal literature-effectiveness or learned
ranking gain is asserted. Root integration alone may publish authority.
