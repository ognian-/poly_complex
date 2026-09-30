# Theory330 — stationary injective towers and the original polynomial fracture

Baseline `02211a841a79365b8f6006e0e10470072aaa1857`, the closed Theory329.
This lane retains its actual coefficient maps and complex-topological site.
The results below are written receiver-local proofs with exact bounded
companions, pending main adjudication; not kernel-checked countable analysis.
`automatic_promotions=0`. The lane's reader is the reused wave42 literature
reviewer, **not** a fresh independent reader. The campaign's fresh blind halo
is recorded separately; this conditioned lane is not presented as blind.

## 1. Fixed modules, coefficients and the same support point

Fix a prime ell, `k=F_ell`, `S=k[x]`, `A=k[[x]]`, `K=k((x))`, and retain

```text
M = direct-sum_(j>=0) S e_j,
U = direct-sum_(j>=0) A e_j,
R = {(f_j) in product_j A : v_x(f_j) tends to infinity},
U_x = U[1/x] = direct-sum_j K e_j,
M_x = M[1/x] = direct-sum_j k[x,x^-1] e_j,
R_x = R[1/x].
```

These are ordinary abstract modules. The adic topology records the original
completion, not a solid tensor product. Theory329's proofs of the native
surjective trace tower, the nonzero cone `Q=R/U`, its x-inverse, and its
ordinary `D(A)` square are unchanged necessary inputs. They are not replayed
as a trust ritual. Its current main adjudication is
`theory329-main-integration.md:49-54`.

The stationary construction below is in `A`-modules. The polynomial
fracture is in `S`-modules, restricting `R,R_x` along the literal inclusion
`S->A`, `x->x`. Neither `M` nor `M_x` is silently treated as an A-module:
the coordinate action of `1/(1-x)` on a polynomial basis vector is already
not polynomial. Keep coefficient restriction visible in the derived square.

The native base is still `B=C/(Z+iZ)` with its point inclusion
`i:{0}->B`. For ordinary modules `i_*` is exact, preserves products, and
identifies maps of point-supported sheaves with their stalk maps. Stalk
pullback is exact; consequently its right adjoint `i_*` also sends injective
ordinary coefficient modules to injective coefficient sheaves. Thus every
map and Roos complex below has a literal same-site skyscraper realization.
The puncture is coefficient localization at x, not `B\{0}`; that geometric
restriction would erase every object and is a different receiver.

## 2. A stationary injective split-monic tower for U

Put `E=U_x`, `D=E/U`, `W=D^(omega)` (direct sum), and `I=E direct-sum W`.
The quotient `pi:E->D` is surjective with kernel U. The ring A is a DVR;
every nonzero element is a unit times a power of x. E is divisible since it
is a K-vector space. Its quotient D is divisible: lift a class to E, divide
by a nonzero element there, then take its class. A direct sum of divisible
modules is divisible, choosing preimages on its finitely many nonzero
coordinates. Hence W and I are divisible as well.

For completeness, divisibility implies injectivity here by Baer's criterion:
each nonzero ideal is principal `(a)`, and a homomorphism `(a)->J` extends
to A by choosing `b in J` with `ab=f(a)`. The zero ideal is harmless. Thus
E,D,W,I are injective A-modules. This is a DVR argument, not the false
statement that arbitrary direct sums of injectives over arbitrary rings are
injective.

Define actual A-linear maps

```text
sigma(e,(u_0,u_1,...)) = (e,(pi(e),u_0,u_1,...)),
tau(e,(u_0,u_1,...))   = (e,(u_1,u_2,...)).
```

Both preserve finite outer support; `tau sigma=id_I`. Therefore sigma is a
split monomorphism. It is not generally an epimorphism: for `d!=0 in D`,
the element `(0,(d,0,...))` cannot be an image. After n iterations the first
n outer coordinates equal pi(e). A fixed element in every image must have
pi(e)=0, or it would have arbitrarily many nonzero outer coordinates. With
pi(e)=0, belonging to all images forces every outer coordinate to vanish.
Conversely sigma fixes `(e,0)` for every e in U. Hence

`intersection_(n>=0) sigma^n(I) = U direct-sum0`.

For a monic stationary inverse system the first projection identifies its
limit with this intersection: compatible preimages are unique. We have
constructed `lim(I <-sigma- I <-sigma- ...)=U` using injective stages and
literal split-monic bonds, not merely an existential representation.

This construction adapts the shift-insertion proof of Zhang's Theorem B to
the specified DVR receiver. It does **not** replace Theory329's native trace
bonds, whose stages are `A/(x^m)`-coefficients and are not injective A-modules.
There is no claim that the two towers have the same derived limit.

## 3. Independent countable derived-limit calculation

All products here are ordinary module products, which are exact. For a
countable inverse tower `(N_n,p_n)`, its derived limit is computed by the
two-term Roos complex

`product_n N_n --delta--> product_n N_n`,
`delta(v)_n=v_n-p_n(v_(n+1))`, in cochain degrees0,1.

In particular higher cohomology above1 vanishes; injectivity of its stages
alone does not make delta surjective.

First compute the pure shift tower `(W,s)`, where `s` prepends zero. Let
`P=D^omega` denote the **product**, distinct from `W=D^(omega)`. Define

`L: product_n W -> P`, `L(v)=sum_(n>=0) s^n v_n`.

This is an ordinary A-linear map: its j-th outer coordinate is a finite sum
over `0<=n<=j`; no topological infinite summation is assumed. It is
surjective: for `p=(p_n) in P`, take `v_n=(p_n,0,0,...) in W`. Coordinatewise
telescoping proves `L(delta(w))=w_0 in W`. Thus L induces a surjection from
the Roos cokernel to P/W.

It is an isomorphism. If `L(v) in W`, put

`w_n=s^-n(L(v)-sum_(0<=r<n) s^r v_r)`.

The expression before `s^-n` is in W, and its first n coordinates vanish by
the coordinatewise formula for L. Therefore w_n is a well-defined member
of W, and `w_n=v_n+s w_(n+1)`. This solves delta(w)=v and proves injectivity
of the induced map. Also `intersection_n s^n W=0`. Consequently

`lim(W,s)=0`, `lim^1(W,s)=P/W`.

Now use the short exact sequence of **inverse systems**

`0 -> (W,s) -> (I,sigma) -> (E,id) ->0`.

The projection is `(e,u)->e`, and it intertwines sigma with id. For the
constant E tower, `lim E=E` and `lim^1 E=0`: the identity-bond difference
equations solve recursively. Its connecting map to `P/W` is computed from
the constant chosen lifts `(e,0)`. Their Roos differential is
`(0,(-pi(e),0,0,...))` at every level. Under L this is the class of the
constant product sequence `-Delta(pi(e))`.

Since pi is **surjective**, the connecting image is exactly the diagonal
copy `Delta(D)` modulo W, not an assumed image of a nonsurjective map.
`Delta(D) intersect W=0`. The long exact sequence therefore gives

```text
H^0 Rlim(I,sigma) = U,
H^1 Rlim(I,sigma) = P/(W+Delta(D)),
H^q Rlim(I,sigma) = 0 for q>=2.
```

This is an actual derived-limit calculation, independent of the source's
ordinary-limit assertion. Do not assert a canonical splitting of the
resulting derived object from this cohomology calculation.

The degree1 group is nonzero. Take `d=[x^-1 e_0] in D`, which is nonzero,
and the sequence `(d,0,d,0,...) in P`. Every sequence in `W+Delta(D)` is
eventually constant; this one is not. Hence it gives a nonzero class. The
same witness works for all primes, including2. Every **finite truncation**
is in W and vanishes in the quotient. The finite companions deliberately
demonstrate finite boundary solutions while retaining the symbolic-tail
obstruction. Finite success is not an infinite surjectivity argument.

Apply exact, product-preserving `i_*` to the Roos complexes to obtain these
same cohomology sheaves on the unchanged B site. No analytic-stack or
ordinary-to-solid comparison is used.

## 4. The original polynomial module is reconstructed by an S-fracture

Use the actual embeddings into `product_j K`. An element of R_x has a
common finite x-denominator and valuations tending to infinity. For
`f in R_x`, take the negative Laurent principal part in each coordinate.
There are only finitely many negative-valuation coordinates; each contains
finitely many negative exponents. Their tuple v is therefore a
finite-support **Laurent polynomial** element of M_x, not merely of U_x.
The remainder `r=f-v` has power-series coordinates and valuations tending
to infinity, so r lies in R. Thus `R+M_x=R_x`.

Conversely an element in `R intersect M_x` has finite coordinate support,
is polynomial Laurent in each coordinate, and has no negative exponents
because it belongs to R. It is therefore in M. Every element of M plainly
belongs to that intersection. We have proved `R intersect M_x=M`.

For the literal S-linear difference map `d(r,v)=r-v`, the decomposition
`f=r+v` gives the preimage `(r,-v)`. Its kernel consists exactly of diagonal
pairs `(m,m)` with m in the intersection. Hence

`0 -> M --(m,m)--> R direct-sum M_x --(r,v)|->r-v--> R_x ->0`. (1)

The square with branches `M->R` and `M->M_x`, and common target R_x, is an
ordinary pullback. It is also a homotopy pullback in **D(S)**: its fibre
complex `[R direct-sum M_x -> R_x]` in degrees0,1 has H0=M and H1=0 by
(1). This reconstructs the original polynomial module from both branches
and actual maps. It does not say that R alone recovers M. Exact i_* binds
the square to the same ordinary S-module skyscrapers on B.

The old D(A) square is not rewritten: its Laurent-series branch U_x gives
`R intersect U_x=U`, not M. The one-coordinate series
`(1/(1-x))e_0=(1+x+x^2+...)e_0` belongs to `R intersect U_x`, but not M or
M_x. A finite Laurent polynomial cannot equal this series: multiplying by
`1-x` would make it a Laurent-polynomial inverse of `1-x`, whereas the only
units of `k[x,x^-1]` are nonzero monomials. Thus changing the branch changes
the reconstructed object.

The principal-part split is k-linear, not S-linear: the negative principal
part of x^-1 is x^-1, but the principal part of `x*x^-1=1` is0, not1. It
does not supply an S-linear polar decomposition. Also R and M_x intersect
nontrivially (they contain e_0); their sum is not asserted to be direct.
The service's negative sign in the difference preimage is tested separately
over primes3 and5, where a characteristic2-only sign check would be weak.

Further hostiles remain exact: `(x^-j)_j` has no common denominator;
`(1)_j` has a common denominator but is not valuation-null; discarding M_x
incorrectly includes `z=(x^j)_j in R\M` in the reconstructed module. A
geometric puncture erases the support rather than producing M_x or R_x.

## 5. Source pins, exact companions and residuals

Read-only mirrored primary source:
[Zhang, 2609.36089v1](https://arxiv.org/abs/2609.36089v1),
`inverse_limits_note.tex:110-235`, including the full copresentation,
empty-limit argument and Theorem B proof. Archive SHA256
`c4f4611bc6ad70f6bd963c3f095ee12729804a80ad045657dd154a27a111739b`;
TeX SHA256
`a1a7941775263fbac86fa3469c9a69072da9e6f135e9953b9c4df10bf2b526a3`.
Theorem A computes an ordinary uncountable inverse limit; it does not
calculate its higher derived limits. Theorem B computes an ordinary
countable split-monic limit; section3 supplies this lane's separate debt.

`apoly/theory330_completion.py` exports uniform `fixture(mode)`,
`receive_packet(packet)` and `certificate()`. Modes are `stationary`,
`roos`, and `polynomial-fracture`. Stationary input is a finite Laurent
E-vector plus finitely many D-layers; D is represented by finite negative
principal parts. Roos mode checks arbitrary entered finite layer vectors
and exact declared periodic D-tails. Fracture mode accepts the inherited
finite Laurent prefix plus declared countable monomial tail and constructs
the actual difference preimage. These representations are exact subclasses,
not arbitrary infinite-series algorithms.

Ten tests independently check signed coefficient identities, shift sections,
range/stable-locus conditions, all-prime fractures, Roos telescope and
finite-boundary solutions, periodic-tail obstruction, non-S-linear polar
parts, coefficient/site/degree/type/resource hostiles and mutation safety.
Executed command: `python -m unittest discover -s tests -p
test_theory330_completion.py -v`: ten tests passed. The deterministic
generated companion is `theory330-completion.json`; a passing finite test
suite does not replace sections2–4's countable proofs.

Resource guards: primes2,3,5; finite Laurent copy indices0..31, at most32
rows and16 terms per row, exponents -32..64; at most32 D-layers and32
iterations; at most16 finite Roos vectors; periodic prefix at most32 and
period1..8. The inherited fracture tail keeps its declared support, exponent
and common-denominator guards. These are service bounds, not mathematical
nonexistence results.

No finite-free continuous-section comparison is asserted: a topological
coefficient object and actual section-domain receiver have not been supplied
in this lane. No solid/perfectoid adapter, effective descent, categorical
equivalence or benchmark discharge follows. Source-scoped solid context
from Theory329 and the norm-stack paper remains separated from this ordinary
site. The strongest successor is an actual coefficient/site functor carrying
the S-fracture and its maps, or a compatible derived comparison retaining
the newly computed stationary H1; naming the destination is not that functor.
