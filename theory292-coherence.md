# Theory292 — nonzero arity five and actual shared-face assembly

Baseline commit `396544ed7a16d16c1f3ea611f6314e70f5ce98fa`. The fresh
blind packet was frozen before this lane saw the successor seed or sources.
Coefficients are Q, dimensions are one and two, and the implemented arity
bound is five. `automatic_promotions=0`. This is not a native Kähler,
algebraic-cycle, or all-dimensional construction.

## Construction and sign dictionary

Keep Theory290's actual polynomial forms, wedge product, Whitney inclusion W,
integration I, and Dupont H with `dH+Hd=1-WI`. No polynomial degree is
truncated. On the shifted complex, `|sa|=|a|-1` and `b1(sa)=-s da`.
For forms define `T(A,B)=(-1)^|A| A wedge B`, and recursively set

\[
 L_1(a)=Wa,\qquad
 V_n(a_1,\ldots,a_n)=\sum_{i=1}^{n-1}
 T(L_i(a_1,\ldots,a_i),L_{n-i}(a_{i+1},\ldots,a_n)),
 \quad L_n=HV_n,\quad b_n=IV_n.
\]

This expands b5 into the fourteen planar binary trees. The ordinary output
degree is `sum |a_i|-3`; every shifted b_n has degree one. The implementation
caches equal exact forms and basis values but never changes the polynomial
receiver. A separate test enumerates all fourteen tree shapes and evaluates
the triangle witness directly, independent of the memoized recurrence.

The exact arity-five equation is

\[
 \sum_{k=1}^{5}\sum_{j=0}^{5-k}
 (-1)^{\sum_{i=1}^j(|a_i|-1)}
 b_{6-k}(a_1,\ldots,a_j,b_k(a_{j+1},\ldots,a_{j+k}),
 a_{j+k+1},\ldots,a_5)=0.
\]

All four shifted shuffle equations `(1,4),(2,3),(3,2),(4,1)` are checked.
Each inversion has sign `(-1)^((|a|-1)(|b|-1))`. These are actual shuffle
identities, not ungraded symmetry tests.

## Exact results and the arity-four trap

On the interval basis `(e0,e1,u01)`, ten of the 243 quintuple values are
nonzero, including

\[
 b_5(e_0,u_{01},u_{01},u_{01},u_{01})=-u_{01}/720.
\]

Thus the interval's b4=0 does not persist at the next arity. Suppressing all
b5 terms in the coderivation equation on `(e0,e0,u01,u01,u01)` leaves
`-u01/144`. This is an exact obstruction to that truncation, not to coherent
transfer itself.

On the triangle basis `(e0,e1,e2,u01,u02,u12,u012)`, 1524 of the 16807 values
are nonzero. For example,

\[
 b_5(e_0,e_0,u_{01},u_{012},u_{012})=-u_{012}/2880.
\]

The b5-omission residual on `(e0,e0,e1,u012,u012)` is `-u012/810`.
Every one of the 17050 interval/triangle coderivation equations and 68200
shuffle equations vanishes over Q. Since the maps and residuals are
multilinear, the complete homogeneous-basis checks prove the stated
identities on all rational cochains in these receivers. The full coefficient
denominator census is retained in `theory292-coherence.json`.

## Face-local proof of genuine gluing

For every triangle basis quintuple and each of its three increasing edges,
the checker compares the actual restricted b5 with the interval b5 of the
restricted inputs: 50421 exact equations. Restriction to vertices agrees
because all higher operations there vanish and the interval output in
degree zero is zero. Earlier arities retain their established face laws.

Consequently, if global inputs agree on a common face, the two local outputs
agree there as well. The inherited gluer rejects unequal shared-face values;
it never overwrites one by the other. This constructs b5 on the actual
ordered complexes

\[
 K_1=[0,1]\cup[1,2],\qquad K_2=[0,1,2]\cup[1,2,3],
\]

whose cochain ranks are `(3,2)` and `(4,5,2)`. It covers respectively 3125 and
161051 global basis quintuples by the local naturality proof; these are not
reported as separately replayed global tests. Dense rational global inputs
are additionally evaluated and retained. The shared edge of K2 is `[1,2]`,
including its endpoints.

Facet restrictions commute with the differential and with the assembled
operations, and are jointly injective. Restricting each global coderivation
or shuffle residual therefore yields zero on every facet, proving the global
laws through arity five. No arbitrary-dimensional triangulation or geometric
site is inferred from these fixtures.

## Source scope, callable, and residuals

[Cheng–Getzler, math/0610912v2](https://arxiv.org/html/math/0610912v2)
provides characteristic-zero contraction transfer and its shuffle refinement.
The receiver-local computations above use the explicit shifted sign
conversion; their arity bound is independent of the source's general theorem.
The interval value is consistent with the Bernoulli mechanism in Proposition19.

`apoly/theory292_coherence.py:service` accepts exact `dimension` and five
homogeneous `inputs` with `degree` and `values`; it returns b5 together with
its exact coderivation and four shuffle checks. Dimensions outside `{1,2}`,
floats, booleans, malformed ranks, or numerator/denominator sizes above 10^6
are rejected. `global_b` consumes actual `GlobalCochain` values on a named
complex and checks overlap compatibility.

The companion AW–Whitney higher comparison is in `theory292-etp.md/json`.
This lane supplies no new matrix of algebraic-cycle producers for the old
Theory284 target, no global E11 cocycle, and no native Kähler arrow. All
fifteen standing benchmark gates remain open. Selective Lean kernels are
handled by the main campaign; these finite-basis transfer checks are not
advertised as Lean proofs.
