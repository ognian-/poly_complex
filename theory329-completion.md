# Theory329 — a native ordinary completion cone and punctured pullback

Baseline `57bdceed7c490a302806eb0b39db406251657984`; blind/orthogonal packet
freeze `29290e6a6342aacb890fbfb594ea39196e25e98e`. The fresh orthogonal
seed O1 preceded campaign conditioning and corpus reading. These are written
receiver-local proofs with exact bounded companions, not kernel-checked
countable analysis. Main-agent adjudication pending. `automatic_promotions=0`.

## 1. Fixed coefficients and the actual native sheaf map

Fix a prime ell, `k=F_ell`, `S=k[x]`, `A=k[[x]]`, and

```text
V=direct-sum_(j>=0) k e_j,
M=direct-sum_j S e_j,
U=V tensor_k A=direct-sum_j A e_j,
R={(f_j) in product_j A: v_x(f_j) tends to infinity},
Q=R/U.
```

Set `v_x(0)=infinity`. The maps use ordinary abstract modules; an adic
topology on R is retained as provenance, not converted into a solid tensor
product. Theory328 proves `R=lim_N M/x^N M`, the trace realization below,
and the nonzero witness `z=(x^j)_j in R\U`. Those proofs are necessary inputs,
not replayed to gain authority by repetition. Its pin is
`theory328-artin.md`, SHA256
`7f3773eca8974861383150336e81bc8ca61011d3a887d576f5b88e2a73b1a68d`.

Keep the actual complex-topological site of `E=C/(Z+iZ)` and its point
inclusion `i:{0}->E`. For
`E_n=C/(ell^n Z+iZ)` let `pi_n:E_n->E` be induced by identity on C.
The marked deck generator is integer translation; the cover degree is
`m_n=ell^n`, not the degree `m_n^2` of a multiplication endomorphism.
The actual sheaf `P_infinity=i_*V` has countable stalk. Its finite-cover
pullback/pushforward is the skyscraper

`T_n=(pi_n)_*(pi_n)^*P_infinity=i_*(V tensor_k k[C_(m_n)])`.

Identify its sheets with `gamma^s`. The A action factors through
`A/(x^m_n)` with `x=gamma-1`; the triangular binomial sheet/polynomial
change of basis is invertible. The transition is the actual trace
`gamma^s -> gamma^(s mod m_n)` and hence the polynomial quotient.
Thus the entire inverse system lies in the exact point-supported subcategory
equivalent to ordinary A-modules. Products and kernels there are computed
on its point stalk. The quotient bonds are surjective on every open set
containing0, so the countable Roos complex has zero lim1 by its recursive
shift-equation solution. Cofinality of the orders ell^n gives

`Rlim_n T_n=i_*R` in degree0.

The *naive completed coefficient sheaf* is `F_U=i_*U`. Define
`F_R=i_*R` and the actual sheaf map `f:F_U->F_R` by coordinate inclusion.
This is a new explicit native sheaf coefficient/site binding for the
comparison, not an inference from equal ranks. The same map on derived
global sections is `U->R`: any skyscraper `i_*W` is flabby, since an open
set has sections W when it contains0 and0 otherwise. Its restrictions are
identities or maps onto0, and its higher cohomology vanishes.

## 2. Comparison cone, its nonzero cohomology, and localization

Use the cohomological convention `Cone(f)^n=F_R^n+F_U^(n+1)` with
`d(b,a)=(db+f(a),-da)`. In this receiver its only terms are

`C^-1=i_*U --inclusion--> C^0=i_*R`.

The sequence `0->U->R->Q->0` is exact by the actual coordinate inclusion,
so `H^-1(C)=0`, `H^0(C)=i_*Q`, and all other cohomology vanishes. The
chain map `C->i_*Q[0]` is the quotient in degree0 and0 in degree-1; it is
a quasi-isomorphism. In particular `RΓ(E,C)=Q[0]` and is nonzero by [z].
There is no unstated geometric differential that kills this point-supported
class. At every finite coefficient order the reduced map is an isomorphism;
finite-stage cone acyclicity therefore does not prove C acyclic.

Here is a useful explicit operator on Q. For `f=(f_j) in R` let
`p_N(f)` be the coordinatewise polynomial principal part of degrees0,...,N-1.
Only finitely many coordinates have any such coefficient, so `p_N(f) in U`.
Then

`D_N(f)=(f-p_N(f))/x^N in R`,
`x^N D_N(f)=f-p_N(f)`.

If f changes by an element of U, so does D_N(f). Hence D_N descends to
the inverse of x^N on Q. Injectivity follows independently: if x^N f has
finite coordinate support, nonzerodivisibility of x on A implies f has
finite coordinate support. These prove that x is an automorphism on Q.
The representative operator D_N is k-linear, not asserted to be A-linear
on R; its induced inverse on Q is A-linear because it is the inverse of an
A-linear automorphism. For z, `D_1(z)` has coordinate0 equal0 and coordinate
j>=1 equal `x^(j-1)`; multiplying by x differs from z by exactly e_0.

Consequently Q has a unique A_x=`k((x))` module structure extending A,
where `x^-N[f]=[D_N(f)]`. Ordinary localization is exact, and gives

`0 -> U_x -> R_x -> Q_x -> 0`,
`Q_x=Q`, hence `R_x/U_x` is canonically Q.

This is a surviving punctured-coefficient defect, not an isomorphism U=R.
No original polynomial M is reconstructed from U here: M and U already
differ by coordinatewise polynomial versus power-series completion.

## 3. An actual punctured pullback, not the full Laurent product

Define actual localizations `U_x=U[1/x]`, `R_x=R[1/x]`. Under coordinate
embedding into `product_j k((x))`,

```text
U_x = finite-support Laurent-series tuples,
R_x = Laurent-series tuples with a common finite lower exponent bound
      and valuations tending to infinity.
```

Every localized element has a common denominator, and its numerator lies in
R. Conversely a tuple with those two properties becomes an element of R
after multiplication by a sufficiently large fixed power of x. The common
bound follows already from valuation tending to infinity and finite lower
valuation at each coordinate, but retaining it explicitly prevents an
arbitrary product of Laurent series from being mistaken for localization.

The intersection `R intersect U_x` inside R_x is U: finite support plus
power-series coordinates gives exactly U. More importantly `R+U_x=R_x`.
For f in R_x, take each coordinate's negative Laurent principal part.
Only finitely many coordinates have negative valuation and each such
principal part is finite, so these parts form v in U_x. The remainder
r=f-v has power-series coordinates with valuations tending to infinity;
therefore r in R. This defines a k-linear splitting of the difference
surjection, not a claimed A-linear direct-sum decomposition.

For the exact difference map `d(r,v)=r-v`, choosing `(r,-v)` for the
decomposition f=r+v proves surjectivity. Its kernel consists of pairs
`(u,u)` with u in the intersection U. We have proved

`0 -> U --u|->(u,u)--> R direct-sum U_x --(r,v)|->r-v--> R_x -> 0`. (1)

Thus the square `U->U_x`, `U->R`, `R->R_x`, `U_x->R_x` is an ordinary
pullback. It is also a homotopy pullback in D(A): the two-term homotopy
fibre `[R+U_x -> R_x]` in degrees0,1 has H0=U and H1=0 by (1).
It is a reconstruction of U using both branches and their actual maps,
not a completion/tensor exchange or a reconstruction from R alone.

Apply exact i_* to (1) to get a square of ordinary A-module skyscrapers on
the **same E site**. Here “puncture” is the formal coefficient puncture
`Spec A_x`, not the geometric open `E\{0}`: restricting to that geometric
open would erase every sheaf in this square and give a different receiver.

Two hostiles are exact. The tuple `(x^-j)_j` lies in the full Laurent
product but has no common denominator; for every N its index N+1 violates
the lower bound -N. The tuple `(1)_j` has a common denominator but its
valuations do not tend to infinity, so it also is not in R_x. Finally
discarding the U_x branch leaves R and incorrectly includes z among
finite-support coefficients.

## 4. Koszul masking with the full cone identity

Let `K_x(W)=[W --x--> W]` in cochain degrees0,1. On Q the degree-1
homotopy with `h^1=x^-1`, `h^0=0` obeys `dh+hd=id` in both degrees.
Thus K_x(Q) is contractible. This is an actual ordinary A-module
contraction, and exact i_* gives the same sheaf contraction.

For completeness the comparison cone of `K_x(U)->K_x(R)` has

```text
degree -1: U,
degree  0: R plus U,
degree  1: R,
d^-1(u)=(u,-xu),     d^0(r,u)=xr+u.
```

Their composite is `xu-xu=0`. The natural projection to K_x(Q) sends
`(r,u)` to [r] in degree0, r to [r] in degree1, and U to0 in degree-1.
Its kernel is the cone of the identity on K_x(U). It contracts explicitly
by `h^0(r,u)=r`, `h^1(v)=(0,v)`, using r in U inside the kernel; direct
substitution gives `dh+hd=id` in degrees-1,0,1. The projection is therefore
a quasi-isomorphism and the comparison cone is acyclic. This proves the
Koszul comparison is a quasi-isomorphism without falsely declaring the
original completion cone zero.

More generally `Q tensor_A^L A/(x^N)=0`: the length-one free resolution
of A/(x^N) acts by the automorphism x^N on Q. Hence its derived x-adic
completion is0, although Q is not0. Finite neighbourhoods and this circle
Koszul receiver are genuinely nonconservative on this coefficient. The
same native point-supported cone, without the added x differential,
retains Q in degree0.

## 5. Exact-source challenge and authority boundaries

After the blind freeze, the mirrored primary TeX was read without changing
the corpus. [Choudhury–Shuddhodan, 2609.35404v1](https://arxiv.org/abs/2609.35404v1)
was read at main.tex124–206 and438–650: conventions, both transition
variances, group algebra, tautological systems, and complete proofs of
`lem:finite-level` and `lem:FM-finiteness`. Archive SHA256
`b8c5104619371758c5200ea330905842429f71bea96f44b74cffcbef1994b14a`;
main.tex SHA256
`81028ad89623c6eaf9038fa93f10d1b384a2808b507579e0bf6aca94c6d1157d`.

Its finite-level comparison uses a finite Galois multiplication cover,
regular local system, finite-map projection formula, and trace naturality.
Its completed-transform perfectness uses bounded constructible étale
coefficients over an algebraically closed field, regular completed group
ring, and the cited adic finiteness foundations. P_infinity has an infinite
stalk and is not constructible. Neither that perfectness conclusion nor
its arbitrary-constructible vanishing theorems are applied here. The native
one-direction complex cyclic cover and point-supported calculation above
are independently reconstructed, not a claimed application to the source's
full multiplication tower or site.

[Brav–Konovalov, 2403.08472v3](https://arxiv.org/abs/2403.08472v3), complete
general_solid.tex1–163, explicitly separates ordinary/solid modules, an
ordinary embedding that does not preserve general infinite products, solid
product compact generators, independent coordinate indexing in derived AB6,
and compact-coefficient tensor preserving uniformly bounded-above products.
Archive SHA256 `220b7f33232e66e06b144fb1fd805abd15c1e26bdd4647e590d640deb6035611`;
section SHA256 `ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
This is source-scoped context, not a transport into its solid category.
Theory271's separate scoped solid exchange remains unchanged.

## 6. Companions, guards, unchanged clients, and reopening

`apoly/theory329_completion.py` exports `fixture('cone'|'puncture')`,
`receive_packet(dict)`, and `certificate()`. The cone mode constructs
literal finite-cover trace companions, checks the witness quotient bonds,
the signed three-term Koszul-cone identity/contraction, an arbitrary entered
finite support-bound hostile, and the exact symbolic x-inverse of z modulo
a finite correction. The puncture mode performs a principal-part split on
an entered finite Laurent prefix plus a declared countable monomial tail.
The tail formulas are exact for this bounded representation class; they
are not a general infinite-series computational checker.

Nine tests in `tests/test_theory329_completion.py` check independent
polynomial-vector identities, arbitrary guarded tail splits, x^-N quotient
representatives, common-denominator product hostiles, trace/replication,
strict receiver/site/degree/coefficient/type/resource guards, and mutation
safety. Commands and outputs are frozen in the completion evidence. The
finite reductions intentionally have acyclic cones; their acyclicity is
not presented as an infinite proof. Written arguments above authorize the
countable cone, exact pullback, localization and masking statements only
after main adjudication.

Resource guards: primes2,3,5; finite-cover next fibre at most64; order1..32;
at most4 finite copies; support-bound0..31; entered denominator0..32;
finite prefix/tail start at most32 and bounded Laurent terms. These are
service bounds, not mathematical impossibility results. Coefficient
localization, support-point inclusion and base-site variance remain named.

No solid tensor category, perfectoid untilt, site comparison, finite-free
continuous base change, effective descent, Lie action, Hodge algebraicity,
or categorical equivalence is constructed. All standing broad benchmark
gates remain open. Reopen a new client only with an actual coefficient/site
functor and checked map carrying this cone or its punctured square; absence
of such a producer is a guarded question, not universal no-path. The
independent seed O2 resolved multiplication remains an advisory successor,
not work required or claimed completed by this completion lane.
