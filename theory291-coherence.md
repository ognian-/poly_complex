# Theory291 — arity-four rational transfer and actual simplicial gluing

Baseline `ea4475e799e78a4e906df8e032092e1474295438`; blind packet frozen
before this lane read the campaign plan or sources. Coefficients are Q;
`automatic_promotions=0`. This is a receiver-local construction on ordered
intervals, triangles, and the two explicit glued complexes below. It is not
an all-dimensional/all-arity engine, nor a native Kähler or cycle realization.

## Construction and complete sign dictionary

Reuse the exact polynomial forms, wedge product, Whitney map W, integration I,
and Dupont H from Theory290. Their convention is `dH+Hd=1-WI`. Polynomial
products are never truncated. Shift by `|sa|=|a|-1`; the shifted differential
is `b1(sa)=-s da`. For underlying homogeneous forms set

\[
 T(A,B)=(-1)^{|A|}A\wedge B.
\]

The shifted homotopy is the same underlying H: because the differential is
negative, `b1 H+H b1=WI-1`. Consequently the rooted-tree recursion has no
extra sign at an H-edge. Define, on homogeneous cochains,

\[
 F_1(a)=Wa,\quad V_n(a_1,\ldots,a_n)
 =\sum_{i=1}^{n-1}T(F_i(a_1,\ldots,a_i),
                         F_{n-i}(a_{i+1},\ldots,a_n)),
\qquad F_n=HV_n,\quad b_n=IV_n\ (n\ge2).
\]

Values of `b_n` are stored desuspended, of ordinary degree
`sum |a_i|-n+2`; every shifted b_n has degree one. The F_n have shifted
degree zero, so their tensor products introduce no further Koszul sign.
In particular,

\[
 b_2(sa,sb)=(-1)^{|a|}s m_2(a,b),\qquad
 b_3(sa,sb,sc)=(-1)^{|b|}s m_3(a,b,c),
\]

with exactly Theory290's m3, not a newly chosen convention. The executable
checks both formulas on every homogeneous basis pair/triple.

The new operation is explicitly the five planar binary trees:

\[
\begin{aligned}
b_4(a,b,c,d)=I\bigl(&T(Wa,H T(Wb,H T(Wc,Wd)))\\
 &+T(Wa,H T(H T(Wb,Wc),Wd))\\
 &+T(H T(Wa,Wb),H T(Wc,Wd))\\
 &+T(H T(Wa,H T(Wb,Wc)),Wd)\\
 &+T(H T(H T(Wa,Wb),Wc),Wd)\bigr).
\end{aligned}
\]

Here the `s` symbols are suppressed only in this five-tree formula; T uses
the current underlying form degree at each internal vertex. A separate test
constructs the five summands directly and compares them with recursion.

For n=4 the exact coderivation identity checked is

\[
 \sum_{k=1}^{4}\sum_{j=0}^{4-k}
 (-1)^{\sum_{i=1}^{j}(|a_i|-1)}
 b_{5-k}(a_1,\ldots,a_j,b_k(a_{j+1},\ldots,a_{j+k}),
 a_{j+k+1},\ldots,a_4)=0.
\]

The checker also evaluates all three shifted shuffle sums `(1,3),(2,2),(3,1)`.
An inversion contributes `(-1)^((|a|-1)(|b|-1))`. No ordinary commutativity
test replaces these shuffle equations.

## Exact result and independent hostile control

On the interval basis `(e0,e1,u01)`, b4 is zero on all 81 quadruples.
On the triangle basis `(e0,e1,e2,u01,u02,u12,u012)`, it is nonzero on
288 of 2401 quadruples. For example,

\[
 b_4(e_0,e_1,u_{012},u_{012})=-\frac1{540}u_{012}.
\]

All 2482 local arity-four coderivation equations and all 7446 shuffle sums
vanish exactly over Q. These are complete homogeneous bases, so
multilinearity proves the identities for **every rational cochain input**
on the two simplices, not just a numerical sample. Dense rational inputs
are additionally checked. The triangle's nonzero b4 coefficient denominators
are `135,180,216,240,270,360,432,540,720,1080,2160`.

Omitting every b4 term in the coderivation square on
`(e0,e0,u01,u012)` leaves `+u012/144`. Thus the triangle cannot inherit
the interval's arity-four vanishing. This is a strict nonzero obstruction to
the proposed truncation, not an obstruction to higher coherent transfer.

## Native gluing, with mismatch rejection

The global receiver is an actual ordered simplicial complex, not two
unrelated local tables. The two fixtures are

\[
 K_1=[0,1]\cup[1,2],\qquad K_2=[0,1,2]\cup[1,2,3].
\]

Their cochain ranks are `(3,2)` and `(4,5,2)`. A global cochain assigns a
single rational value to each increasing oriented face. Restriction to a
facet reads those values. The gluer rejects unequal values on any shared
face; in K2 the overlap is the full edge `[1,2]` and its endpoints.

Define each global b_n by restricting its inputs, computing local b_n, and
gluing the outputs. Equality on overlaps is checked on all homogeneous
global basis tuples at every implemented arity 1 through 4: 780 tuples for
K1 and 16104 for K2, including respectively 625 and 14641 quadruples.
Each condition is multilinear, so this establishes well-defined gluing on
all rational inputs to these two complexes. Facet restrictions commute with
coboundary by the alternating-face formula and are jointly injective.
They also commute with the newly defined b_n by construction. Restricting
the coderivation and shuffle residuals therefore gives the proved local
zero residuals on every facet; joint injectivity proves the global laws
through arity four. This proof does not require claiming that the gluer
automatically handles arbitrary dimension, triangulation, or geometric sites.

## Source bridge and an orthogonal failed simplification

The source theorem supplies a general transfer mechanism over characteristic
zero; the executable and this proof certify the declared finite receivers and
arity bound. The relevant source is [Cheng–Getzler, math/0610912v2](https://arxiv.org/html/math/0610912v2),
Theorems 6, 12, 15–17 and Lemma 7. Source and local homotopy signs are
converted explicitly above. Its interval formula is compatible with the
observed b4 vanishing; the triangle calculation is separately reconstructed.

The read-only 2026 corpus suggested a possible collapse criterion: in
Parent's `2609.02980v1`, Lemma `stab:lem:higher-transfer-vanishing`, a
projection with an H-stable ideal kernel kills every higher tree at its root.
This criterion does **not** apply here. On the interval,

\[
 f=t^2-t,\qquad I(f)=0,\qquad I(f\,dt)=-1/6.
\]

Thus `ker I` is not a wedge ideal. The exact hostile calculation is included
in the tests. No whole-paper claim from that source is needed or promoted.

## Assembly and authority boundary

No actual same-object producer matrix for the named projected Hodge target
was supplied or constructed in this lane. That port remains
`ActualGeometricCycleColumns + target coordinates + cycle-class comparison`.
Theory290's proved conic divisor fixture remains valid but is not relabelled
as such a producer. Rational transfer denominators are not algebraic
cycle-existence certificates or integral-lattice obstructions.

Run `python apoly/theory291_coherence.py` and
`python -m unittest discover -s tests -p 'test_theory291_coherence.py' -v`.
This lane is standard-library/Fraction only; no SymPy wrapper is needed.
Written receiver-local proofs and exact finite-basis reconstruction are
distinct from Lean verification; no new Lean proof is claimed here.
