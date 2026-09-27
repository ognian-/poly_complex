# Theory290 — rational polynomial forms, commutative coherence, and cycle coefficients

Baseline: `f54ddfebdbcc52645b670939c9494a1799220f86`. This is a bounded
receiver-local construction, not an extension of the Hodge conjecture claim.
`automatic_promotions = 0`. The fresh blind benchmark packet was frozen by
the campaign parent before this lane read external literature. The corpus
mirror was not changed.

## 1. New native constructor and its precise authority

`apoly/theory290_coherence.py` implements exact rational polynomial differential
forms, wedge products, differentials, polynomial pullback, integration, Whitney
forms, and an explicit degree-minus-one contraction on the oriented interval
and triangle. It also implements the transferred binary and ternary operations,
their shifted shuffle tests, bounded integral Smith invariants, lattice
membership, and an actual projective conic cycle assembly.

The implementation uses only Python's standard library and `Fraction`. It is
executable in the present workspace without importing the repository's optional
Sage/SymPy package initializer:

```sh
python apoly/theory290_coherence.py
python -m unittest discover -s tests -p 'test_theory290_coherence.py' -v
```

The authority levels are separate:

* The interval contraction has the direct all-polynomial derivation below.
* The triangle operator identities are exactly reconstructed on every form
  monomial of polynomial degree at most three, not numerically sampled.
* The binary/ternary laws hold for **all rational cochains on these two
  simplices**, by multilinearity and exhaustive checks on their complete
  homogeneous bases. No truncation is applied during products or homotopies.
* The source has an all-arity theorem. The native executable does **not**
  certify arities four and above or arbitrary simplicial complexes.
* The conic relation is proved by its displayed principal divisor. Theory284
  remains a distinct source-scoped geometric receiver with missing numerical
  producer matrices; none is invented here.

No Lean proof of the differential-form construction is claimed. Exact Python
reconstruction and the written derivations are not a kernel-checked theorem.

## 2. The rational forms and the comparison maps

For the standard oriented simplex of dimension `n=1,2`, use

\[
\Omega_n=\mathbb Q[x_1,\ldots,x_n]\otimes\Lambda(dx_1,\ldots,dx_n),
\qquad \lambda_0=1-\sum_jx_j,\quad\lambda_j=x_j.
\]

Exterior factors are strictly increasing; permuting them contributes the
Koszul sign. A cochain is a rational vector on increasing vertex tuples.
Its coboundary is the alternating face sum. Its degree is not algebraic
codimension or complex dimension.

For `sigma=(i_0,...,i_k)`, define

\[
W(e_\sigma)=k!\sum_{j=0}^k(-1)^j\lambda_{i_j}
 d\lambda_{i_0}\wedge\cdots\widehat{d\lambda_{i_j}}\cdots
 \wedge d\lambda_{i_k}.
\]

Integration `I` first pulls a form back to the indicated oriented face, then
uses the exact monomial integral

\[
\int_{\Delta^k}x_1^{a_1}\cdots x_k^{a_k}\,dx_1\cdots dx_k
 =\frac{a_1!\cdots a_k!}{(k+\sum a_i)!}.
\]

This gives `IW=id`, `dW=Wd`, and `Id=dI`. The check of the last identity
retains orientation: for example `I(x dy)=(0,0,1/2)` on edges `01,02,12`,
and both its coboundary and `I(dx dy)` equal `1/2`.

For each vertex `v_i`, let `h_i` be the integral of the `du` component in
the pullback under `phi_i(u,x)=v_i+u(x-v_i)`. This convention is explicitly
vertex-to-point. The code uses

\[
H=\sum_i\lambda_i h_i-\sum_{i<j}W(e_{ij})h_jh_i
\quad(n=2),
\qquad H=\sum_i\lambda_i h_i\quad(n=1).
\]

The sign convention is checked locally against

\[
dH+Hd=1-WI,\qquad H^2=0,\qquad IH=0,\qquad HW=0.
\]

It is not obtained by copying unconverted shifted/source signs. On the
interval the formula simplifies, for every polynomial `g`, to

\[
H(g(t)dt)=\int_0^t g(s)\,ds-t\int_0^1g(s)\,ds,\qquad H(f)=0.
\]

Differentiating proves `dH(gdt)=gdt-WI(gdt)`. Applying this to `df` proves
`Hdf=f-((1-t)f(0)+tf(1))`. Both side conditions follow from endpoint
evaluation and `H(dt)=0`. In particular

\[
H(t^kdt)=\frac{t^{k+1}-t}{k+1}.
\]

There are 8 interval and 40 triangle polynomial-form basis elements through
polynomial degree three. Every displayed operator identity holds exactly
on them. Independent tests check the interval formula through degree 15 and
the following genuinely two-dimensional witness:

\[
H(y\,dx\wedge dy)=\frac{y-y^2}{3}\,dx+\frac{xy}{3}\,dy.
\]

Its derivative is `(y-1/3)dx dy`, as required. Omitting the edge-homotopy
summands gives half this answer and fails the contraction equation. Thus the
triangle constructor is not just a radial contraction with a renamed output.

Face/orientation compatibility is separately checked on all three edges and
their reversals: 144 polynomial-form restrictions through degree two, plus
all Whitney cochain-basis restrictions. A repeated-vertex map kills the edge
cochain; it does not manufacture a cell.

## 3. Commutativity with a nonzero associator homotopy

For homogeneous cochains write `a'=Wa`, etc., and define

\[
m_2(a,b)=I(a'\wedge b'),
\]

\[
m_3(a,b,c)=I\bigl(-H(a'\wedge b')\wedge c'
             +(-1)^{|a|}a'\wedge H(b'\wedge c')\bigr).
\]

`m_2` has degree zero and `m_3` degree minus one. Our convention is

\[
\begin{split}
&d m_3(a,b,c)+m_3(da,b,c)+(-1)^{|a|}m_3(a,db,c)\\
&\hspace{16mm}+(-1)^{|a|+|b|}m_3(a,b,dc)
 =m_2(m_2(a,b),c)-m_2(a,m_2(b,c)).
\end{split}
\]

Here is the local derivation, not just a tree-shape analogy. Put `P=WI`.
Associativity of wedge rewrites the right side as

\[
I((P-1)(a'b')c'-a'(P-1)(b'c')).
\]

Replace `P-1` by `-(dH+Hd)` and use the Leibniz rule. Collecting the
four differential terms gives exactly the displayed signed `m_3` identity.
The necessary input products have polynomial degree at most two, within the
audited contraction domain. Independently, all 27 interval and 343 triangle
homogeneous triples verify the identity directly. The matching binary
commutativity and Leibniz identities pass on all 9 and 49 basis pairs.

Commutativity is not inferred from those associative identities. On the
shifted space with `|sa|=|a|-1`, set

\[
b_3(sa,sb,sc)=(-1)^{|b|}\,s m_3(a,b,c).
\]

The accompanying shifted conventions are `b1(sa)=-s da` and
`b2(sa,sb)=(-1)^|a| s m2(a,b)`. The length-three component of the
coderivation square is then `(-1)^|b|` times the associator minus the
displayed differential of `m3`. This closes the sign dictionary explicitly;
the independent reviewer reconstructed the same conversion.

The checker separately sums `b_3` over every `(1,2)` and `(2,1)` shuffle,
using the Koszul signs of the shifted degrees. Both sums vanish on every
one of those 370 triples. Together with graded commutativity of `m_2`, this
is an explicitly checked commutative transfer through arity three. It does
not mean that the missing operations `m_4,m_5,...` are zero. The constant
cochain is a strict unit for `m_2` and makes `m_3` vanish in every position.

For interval vertex cochains `e0,e1` and edge `u`,

\[
m_2(e0,u)=\tfrac12u,\quad
(e0*e0)*u-e0*(e0*u)=\tfrac14u,\quad
m_3(e0,u,u)=-\tfrac1{12}u.
\]

Suppressing the `(-1)^|a|` sign in the formula makes the differential
expression on `(e0,e0,u)` equal `u/12`, not `u/4`. This is a hostile control
with a nonzero residual, not a convention-neutral test.

The familiar source comparison is Cheng–Getzler,
[math/0610912v2](https://arxiv.org/html/math/0610912v2), 20 March 2008:
Theorem12 is the characteristic-zero commutative-transfer theorem;
Theorems15–17 treat the simplicial contraction; Proposition19 supplies the
interval Bernoulli family. We retain the version and explicit local sign
conversion instead of importing their full quantifiers into this executable.

## 4. Four distinct origins of rational coefficients

The new native evidence separates the following mechanisms.

1. **Incidence:** interval and triangle boundary/coboundary matrices are
   integral with nonzero Smith entries `(1)`, `(1,1)`, `(1)`. This is analogous
   to, but does not replay, the frozen K7 unit-Smith evidence.
2. **Integration and transfer:** `1/2`, `1/3`, and `1/12` arise from actual
   integrals and homotopies despite the unit Smith entries. Each nonzero
   binary/ternary coefficient denominator is inventoried in the JSON.
3. **Producer-lattice index:** known algebraic cycles may span the target
   rationally without spanning its chosen integral lattice.
4. **Presentation choices:** a particular Gaussian solution can have a
   denominator even when another solution is integral. For the row `[2,3]`
   and target `1`, the deterministic lift is `(1/2,0)`, but `(-1,1)` is an
   integral lift. The solver never infers nonintegrality from its chosen lift.

`smith_entries` computes determinantal divisors by exact integer minors,
bounded to matrices at most 5-by-6. `lattice_membership` accepts at most
5-by-5 producers. If adding the target increases rational rank, membership
fails even over `Q`. Otherwise

\[
\operatorname{ord}(x\bmod L)
 =\Delta_r(A)/\Delta_r([A\mid x]),\qquad L=\operatorname{im}_{\mathbb Z}A.
\]

To justify this formula, both full-rank lattices have the same rational span
and saturation. Their indices in that saturation are the gcds of maximal
minors. Their ratio is `[L+Zx:L]`, the order of the cyclic quotient generated
by `x`. It equals one exactly for integral membership. No unimodular basis
transformation is claimed. The empty-rank zero-target case has order one;
a nonzero target against zero producers fails.

## 5. An actual polynomial-zero-set cycle assembly

This is a new explicit geometric fixture, not a fake matrix for Theory284.
On `P²_C`, let

\[
Q=V(X_0X_1-X_2^2),\qquad L=V(X_2).
\]

The conic is smooth: the three partial derivatives `X1,X0,-2X2` have no
common projective zero. Its equation has no line factor in common with
`X2`. Numerator and denominator in the following quotient have the same
homogeneous degree, so it is a rational function on projective space:

\[
f=(X_0X_1-X_2^2)/X_2^2,\qquad \operatorname{div}(f)=Q-2L.
\]

Consequently `[Q]=2[L]` in the divisor Chow group and after the cycle-class
map, and `(1/2)[Q]` represents the line class over `Q`. This relation proves
the actual one-column cycle-class matrix `[2]` in the line basis; the matrix
is not inferred from matching ranks. The restricted conic-generator lattice
has index two, while adding the already-existing line cycle makes the image
integrally saturated. This is **not** an integral Hodge counterexample.

The fixture keeps the three degree labels explicit: complex codimension one,
cohomological degree two, and real chain dimension two on `P²`. For a general
smooth projective complex `n`-fold and codimension `p`, these would be
`p`, `2p`, and `2(n-p)` respectively. Polynomial coefficients and rational
coefficients in a cycle combination are different types.

The downstream geometric port is the already established projected boundary
presentation in `theory284-hodge.md:147-174`:

\[
eR\longrightarrow e\bigoplus_i NS(D_i)_{\mathbb Q}(-1)
\longrightarrow \operatorname{Hdg}^4(I_e)\longrightarrow0.
\]

That argument obtains rational Hodge-compatible lifts through polarizability,
then uses divisors, proper pushforward, and an algebraic projector. Our linear
solver becomes applicable only after its **actual same-object producer matrix**
and target coordinates are supplied. It does not supply those divisors from
topological chains, prove a period comparison, or extend the projected result
to an unprojected/general target.

## 6. Formally honest successor

The new interval/triangle comparison is a useful native constructor because
it connects polynomial differential forms, rational simplicial cochains,
commutative coherence, and exact coefficient assembly. It does not connect
an arbitrary polynomial zero set to its triangulation automatically. A next
receiver should retain homogeneous ideals, saturation, scheme multiplicity,
stratified chains, algebraic producer provenance, and cycle-class comparison.

The first Hodge-oriented successor is to make a named projected-boundary
cycle-class matrix executable and compare its integral saturation and rational
assembly against the signed geometric relation complex. The next coherence
successor is simplicial gluing plus higher arities with the same sign ledger.

Nonzero chain-level `m_3` is not a new invariant obstruction for a compact
Kähler manifold: an unfiltered formal rational homotopy type can have
nontrivial operations in a chosen nonminimal cochain presentation. Relative,
filtered, equivariant, and comparison-diagram formality need their own
hypotheses and are not supplied by this local computation.

> Freeze evidence, not ontology.
