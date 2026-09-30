# Theory332 — uniform coefficient sections and a new invisible kernel

Baseline `4a3a41c7d6ed9fcf1dfef2fe1c0e2e4df70e65f7`, pinned by
`theory332-baseline.json`; the fresh blind packet was frozen before this
conditioned constructor/source role. Theory331's completion document and
backend have SHA256 `1ec1d0296da1d3f7ca867d78382487fc2a554ab640f87d534761670b1200355b`
and `d175310e8393667840f4ab256da8ec0bae504a56082555e8e7a044fd509f21a4`.
Written countable proofs, exact companions and source-scoped contrasts remain
distinct. This is an advisory native lane; root adjudication alone changes
atlas authority. `automatic_promotions=0`.

## 1. The stronger receiver is supplied, not silently substituted

Keep finite discrete `k=F_ell`, `S=k[x]`, `A=k[[x]]`, `K=k((x))`, the
actual profinite parameter `T=N union {infinity}` with cofinite tail
neighborhoods at infinity, and the same site `B=C/(Z+iZ)` and `i:{0}->B`.
Use precisely Theory331's algebraic modules

```text
M=direct-sum_j S, U=direct-sum_j A, M_x=direct-sum_j k[x,x^-1],
E=direct-sum_j K, R={(f_j) in product A : v_x(f_j)->infinity},
R_x=R[1/x]=c0(K), D=E/U=direct-sum_j K/A,
W=direct-sum_r D, I=E direct-sum W.
```

Here `c0(K)` means valuation-null coordinate sequences, not arbitrary
bounded sequences. Such a sequence has a common finite denominator: outside
a finite set its valuations are nonnegative, and the finite set has a finite
minimum. Conversely multiplying a valuation-null K-sequence by a suitable
power of x puts it in R, proving the displayed equality.

Put `nu(f)=inf_j v_x(f_j)` and `nu(0)=infinity`. Supply R and c0(K) the
**uniform** valuation topology, with neighborhoods `nu(f)>=N`. Supply
M,U,M_x,E their subspace topologies in this same uniform c0(K). Supply D
the quotient topology of E/U. Since U is the open subgroup `nu>=0` in E,
D is **globally discrete**, not merely coordinate-discrete. Supply W the
globally discrete topology, and I the product topology E times W. Addition
and multiplication by a fixed coefficient are continuous. Norm estimates
give this for E and c0(K); the quotient and discrete finite-support formulas
give it for D and W. No derived category of topological modules is asserted.

The uniform completion of E is c0(K): finite coordinate truncations converge
uniformly, and a uniform Cauchy sequence has coordinate limits whose tails
remain valuation-null. E itself is not complete. These facts do not identify
the receiver with a solid or analytic-ring category. All section modules
below are ordinary abstract modules `C(T,N)`, with no topology placed on
that section module. The coefficient support remains the same-point `i_*`,
not a changed base B times T or a perfectoid parameter.

## 2. Actual uniform polynomial fracture survives

Let P_-(f) be the coordinatewise negative Laurent principal part. For
f in c0(K), only finitely many coordinates have negative valuation and each
has finitely many negative terms. Thus P_-(f) lies in M_x. If `f-g in R`,
then `P_-(f)=P_-(g)`. Therefore P_- is locally constant on the open cosets
of R and continuous even into the negative-principal-part subspace with
the discrete topology. It is k-linear, not S-linear:
`P_-(x*x^-1)=0` but `x P_-(x^-1)=1`.

The actual continuous k-linear lift

`f |-> (f-P_-(f), -P_-(f))`

splits the S-linear difference map `(r,m)|->r-m` from R direct-sum M_x
to c0(K). Continuity of its R component follows from subtraction in the
uniform topology. Since `R intersect M_x=M`, and every topology is the
same uniform subspace topology on the intersection, this gives the exact
sequence of **ordinary S-modules**

`0->C(T,M)->C(T,R) direct-sum C(T,M_x)->C(T,c0(K))->0`.

Hence the two-term fibre has H0=C(T,M), H1=0 in D(S). The lift is not
claimed S-linear; it suffices to prove surjectivity on sections of the
S-linear difference map. Replacing M_x by E instead reconstructs C(T,U),
not C(T,M). M and M_x are not silently promoted to A-modules.

There are stronger compactness controls here than in Theory331. For a
compact subset C of c0(K), choose for every f an open translate f+R and
take a finite subcover. Their finitely many centers have one lower bound
on nu, so C has a common denominator. At any entered precision N, every
center has a copy-tail cutoff and every point in its open translate
`f+{nu>=N}` has the same precision bound on that tail. A finite subcover
therefore gives J such that `v_x(g_j)>=N` for all g in C and j>=J.
Thus every continuous compact T-section has uniformly valuation-null
coordinate tails. P_-(C) has finite image because it is discrete and compact.
Neither conclusion is extrapolated from a sampled prefix.

These statements do **not** give uniform finite E-support: the actual
section `e(n)=x^n e_n`, `e(infinity)=0`, is uniformly continuous into E
and has unbounded global inner support. The weak-continuous sections
`e_n` and `x^-n e_n` do not approach0 uniformly; the latter also violates
every proposed global denominator by choosing n larger than that bound.

## 3. Discrete outer support changes the actual stationary tower

Put `mathcal E=C(T,E)`, `X=C(T,D_discrete)`,
`mathcal W=C(T,W_discrete)`, `mathcal I=mathcal E direct-sum mathcal W`.
A map T->D is continuous exactly when its finite-point sequence is
eventually equal to its value at infinity. Its image is finite.
A continuous map T->W likewise has finite image; the union of the outer
supports of those finitely many values is finite. Conversely a finite sum
of continuous D-sections is a continuous W-section. Hence

`mathcal W=direct-sum_r X`.

This equality is a proved change of receiver, not a reinterpretation of
Theory331's pointwise finite-support module. In particular the moving outer
section with fixed nonzero d in layer n and0 at infinity is rejected.

The quotient pi:E->D is continuous and has the actual principal-part
k-linear section lambda:D->E. Since D is discrete lambda is continuous.
Thus `pi_T:mathcal E->X` is surjective, with lift lambda composed with a
section, and kernel C(T,U). For nonzero a in A, division by a on E is
continuous. On D use the zero-preserving map
`d |-> pi(a^-1 lambda(d))`; it is continuous on discrete D. Apply it to
the finite outer support of W to obtain division on W. Composing these
maps with sections proves divisibility of mathcal E, X, mathcal W and
mathcal I. Over the DVR A, Baer's criterion makes them injective ordinary
A-modules. Nothing about injectivity in a topological category follows.

The actual continuous A-linear formulas remain

```text
sigma(e,(w0,w1,...))=(e,(pi(e),w0,w1,...)),
tau(e,(w0,w1,...))=(e,(w1,w2,...)), tau sigma=id.
```

They induce the stationary inverse tower with sigma bonds on mathcal I.
Its ordinary limit is C(T,U): a compatible state belongs to every
sigma-image, which forces its outer layers to repeat pi(e) forever.
Finite support forces pi(e)=0 and all layers0. Conversely every U-section
gives the constant compatible state. This argument uses all tower levels,
not a finite iterate.

## 4. Countable Roos calculation, signs and ordinary derived authority

For the shift s prepending0 on mathcal W use
`delta(v)_n=v_n-s v_(n+1)`. Let `P=X^omega` and set
`L(v)=sum_(n>=0) s^n v_n`. Each outer output coordinate uses only
finitely many n, so this is an ordinary algebraic map, not a presumed
convergent sum. It is onto: realize p_n in layer0 of v_n. Telescoping gives
`L(delta(w))=w0 in mathcal W`. If L(v) is in mathcal W, set

`w_n=s^-n(L(v)-sum_(r<n)s^r v_r)`.

The numerator is a finite sum of elements of direct-sum X, its first n
coordinates vanish, and deleting them retains finite support. Here s^-n
means deleting those n zero coordinates on this numerator, not a globally
invertible shift on mathcal W. This gives
`w_n=v_n+s w_(n+1)`. Consequently shift H0=0 and H1=P/mathcal W.

Apply `0->(mathcal W,s)->(mathcal I,sigma)->(mathcal E,id)->0`.
Constant lifts `(e,0)` have differential with negative pi(e) in outer0,
so the connecting image in P/mathcal W is `-Delta(pi_T(e))`.
The supplied surjectivity of pi_T identifies it with Delta(X), and a
nonzero diagonal meets direct-sum X only at0. Thus

```text
H0 Rlim(mathcal I,sigma)=C(T,U),
H1 Rlim(mathcal I,sigma)=X^omega/(X^(omega)+Delta(X)),
Hq Rlim(mathcal I,sigma)=0, q>=2.
```

Derived authority is ordinary A-modules. Products are exact there; the
two-term Roos cohomology is an effaceable delta-functor, by embedding a
tower V into `P_n=product_(j<=n)V_j` with projection bonds and transition
images. The projection-bond Roos differential is onto by recursion. This
identifies the calculation with Rlim and rules out the false inference
that stage injectivity makes delta onto. The same-point i_* is exact,
preserves these products and tower injectives (stalk pullback is its exact
left adjoint), giving the same derived result on the unchanged B site.
No all-sheaf exact-products hypothesis or topological/solid Rlim is used.
Constant-in-T alternating `(d,0,d,0,...)` proves H1 nonzero by evaluation.

## 5. Every point sees zero; two different global failures

Fix any nonzero d in D and any offset a>=0. For the **threshold** family
put `p_r(t)=d` at finite t<=r+a and0 otherwise. Each p_r has finite
clopen support and belongs to X. At each finite t its outer sequence is
eventually d, and at infinity it is0, so every pointwise old H1 class is0.
If `p=w+Delta(c)` in the uniform quotient, finite outer support forces
the unique eventual value `c(t)=d` at every finite point and
`c(infinity)=0`. That c is discontinuous into discrete D. Thus p is
nonzero. This preserves Theory331's selection obstruction in the new
receiver; it does not remove it by imposing stronger input topology.

There is a new **singleton** separator:
`q_r(t)=d` at t=r+a and0 otherwise. Again every q_r is continuous and
every pointwise old H1 class is0. Its unique eventual diagonal value is
identically0, which *is continuous*. If `q=w+Delta(c)`, evaluation at
each t nevertheless forces c=0. Then w=q, impossible in direct-sum X:
for every proposed outer bound R choose r>R and t=r+a, where q_r=d.
This is a pure global-support obstruction, separate from discontinuous
selection. Every finite outer truncation of p or q belongs to direct-sum
X and vanishes; finite truncation cannot prove the infinite result.

## 6. An actual comparison chain map and a nonzero kernel

Write superscripts u,w for uniform and Theory331 weak topologies on the
same algebraic E,D,W,I. The identity maps E^u->E^w are continuous because
each coordinate projection is continuous for the uniform norm. D^u and
W^u are discrete, so their identity maps to the weak product-subspace
receivers are continuous. These maps commute literally with pi, sigma,
tau and s; no inverse continuity is asserted. Composition therefore
supplies A-linear inclusions on continuous section modules and a map of
stationary towers `mathcal I^u->mathcal I^w`. Its countable Roos chain map
is the coordinatewise inclusion in both cochain degrees0 and1, and
commutes with delta by the displayed sigma formula.

Under the proved quotient presentations the induced H1 map is

`(X^u)^omega/((X^u)^(omega)+Delta(X^u))`
` -> (X^w)^omega/(mathcal W^w+Delta(X^w))`,

induced by componentwise `X^u->X^w`. It is well defined because finite
outer sums of X^u map to continuous weak W-sections and diagonal sections
map to diagonal sections. The singleton q represents a **nonzero kernel
element**. It is nonzero on the uniform side by section5, but on the weak
side the actual map `t |-> (q_r(t))_r` belongs to C(T,W^w): each outer
coordinate is continuous, each finite t has at most one outer layer, and
the value at infinity is0. The weak subspace topology requires precisely
those coordinatewise conditions. Therefore q lies in mathcal W^w and
its weak H1 class is0. This supplies an actual chain-map kernel, not a
comparison by slogans or an assertion about all possible H1 classes.

The threshold p remains nonzero on the weak side by the same forced
diagonal argument at the fixed nonzero inner coordinate of d. The two
examples consequently distinguish selection debt from newly exposed
uniform-support debt.

## 7. Exact backend, scope, source contrast and successor

`apoly/theory332_uniform.py` has strict `fixture(mode)`,
`receive_packet(packet)`, `certificate()` and an explicit `--output`
generator. Modes are `uniform-fracture`, `uniform-stationary`,
`uniform-invisible`, `uniform-hostiles`. Exact stdlib companions reuse
the actual sparse Laurent/sign and Roos arithmetic, not labels attached
to an unrelated graph. Fixed keys, receiver/site/category/topology/degree,
primes2,3,5, bool-as-int, duplicate coordinates and malformed quotient
terms are rejected. Nonpositive moving valuation slopes and moving
discrete D-layers are rejected. Input and nested output are copied.

Resource bounds retain finite parameter prefixes at most8, coordinate
probes at most16 in0..32, parameter probes at most8 in0..32 or infinity,
valuation slopes1..4, shifts-16..16, offsets0..8, precisions/entered
denominators0..32, stationary iterations0..16 and division powers1..8.
Symbolic valuation tails and singleton/threshold formulas are retained
separately from finite checks. Denominator/copy bounds are certified
sufficient bounds, not claims of minimality. The written proofs above
establish unrestricted countable statements in the declared receiver.

Executed `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python
tests/test_theory332_uniform.py -v`:11 tests pass. They independently
check signed principal lifts at all three primes, exact norm thresholds,
uniform tail bounds, finite Roos telescoping/preimages, two invisible
families and hostile guard/no-mutation/JSON controls. No Lean proof of
the topological/countable theorem is claimed.

The read-only exact-source packet is `theory332-uniform-corpus.md/json`.
It verifies the old pins and reopens two mechanisms under the changed
topology: actual convergence before a cosimplicial contraction, and
category/upper-bound discipline before product exchanges. The source
proofs stay source-scoped; neither identifies ordinary C(T,-) or its
Roos products with solid sections. No literature-caused discovery or
learned-ranking gain is claimed. Root coordinates halo/trajectory lanes;
this lane supplies one correlated mathematical family, not one example
per generated receipt.

Successor: classify the kernel/image of this actual uniform-to-weak Rlim
map beyond the singleton family, then declare an analytic/solid adapter
with its category, coefficient, completion, product and functoriality
maps. Also test noncompact parameter domains, where discrete images need
not be finite and direct-sum section commutation can fail. All fifteen
broad benchmark obligations remain open.
