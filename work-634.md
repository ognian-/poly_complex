# Work 634 — Fibre groupoids and affine descent

Work 634 identifies the common quotient object behind the new secondary
fibres without forcing every case into one cohomology group:

\[
\boxed{\text{residual data live naturally in an action groupoid }[X/G].}
\]

When (X) is an abelian torsor and (G) acts affinely, this groupoid has a
canonical (H^1)-obstruction.  When stabilizers are present or the required
action has not been constructed, the groupoid remains the honest endpoint.

## The affine-torsor descent theorem

Let (K) be an abelian (G)-module and (T) a (K)-torsor with a compatible
affine (G)-action.  Choose an origin (t_0\in T), and write

\[
 g(t_0+x)=t_0+\rho_g(x)+c_g.
\]

Associativity says

\[
 c_{gh}=c_g+\rho_g(c_h),
\]

so (c\in Z^1(G;K)).  Replacing (t_0) by (t_0+u) changes (c_g) by
((\rho_g-1)u).  Therefore

\[
 [c]\in H^1(G;K)
\]

is intrinsic, and

\[
\boxed{[c]=0\quad\Longleftrightarrow\quad T\text{ has a }G\text{-fixed origin}.}
\]

This turns the translation term left open in Work 629 into a precise kind of
object.  It does not compute that term for the full (X_A) self-equivalence
group; it says exactly what must be constructed before such a class exists.

For (G=C_r), (K=C_n), and generator acting linearly by a unit (l), the
formula becomes

\[
 H^1(C_r;C_n)=
 \frac{\ker(1+l+\cdots+l^{r-1})}{\operatorname{im}(l-1)}.
\tag{GD.1}
\]

The candidate-free panel checks every (2\le n\le12), (2\le r\le6), and
every unit (l) satisfying (l^r=1): 117 linear actions, of which 51 have
nontrivial (H^1).  Every affine cyclic relation and every fixed-origin
criterion is verified elementwise.  The first genuinely twisted example is

\[
 C_2\curvearrowright C_4,\qquad l=-1,
\]

where the four cocycles split into the two classes

\[
 \{0,2\},\qquad\{1,3\}.
\]

Only the first class admits a fixed origin.

## Stabilizers are the common branch mechanism

For a general action, the quotient must retain isotropy:

\[
 |Gx|=\frac{|G|}{|G_x|}.
\]

A jump in (G_x) lowers the orbit or fibre degree.  This explains the CRT
orientation strata cleanly.  Over a product with (k) chiral components,
local sign choices form a torsor under ((C_2)^k); quotienting by the one
global diagonal sign leaves

\[
 (C_2)^k/\Delta C_2,
\]

of order (2^{k-1}) for (k\ge1).  At a wholly achiral point, reversal lies
in the stabilizer and the fibre is a singleton.  All 62 chiral/achiral
patterns on one through five components obey this law.

This gives a common groupoid reading of ramification-like behavior, but not
an algebraic ramification divisor: that stronger name still requires an
algebraic moduli map and local multiplicity theory.

## What descends in each lineage

The comparison now separates five cases rather than blurring them.

- **ETP.** Fixed-boundary fillers modulo higher proof cells form an (H_2)-torsor.
  A supplied proof symmetry would act affinely, but the chain data alone do
  not invent one.

- **EML.** Logarithm branches form a genuine (\mathbb Z)-torsor.  Winding is
  the translation cocycle obstructing a global logarithm.  The nested outer
  exponential is invariant under the deck group and therefore descends
  across the whole branch fibre.

- **(X_A).** Cell pinches reduce attaching lifts to the certified torsor
  (Q_A^{\mathrm{pinch}}\cong\operatorname{Ext}^1_R(B_2,\Gamma(M_A))).
  Remaining self-equivalences must act affinely on it, but their translation
  cocycle and full quotient remain open.

- **Metric/factorization.** A real Gram fibre is an (O(n))-homogeneous space,
  usually with stabilizers rather than a torsor.  Integral points form the
  action groupoid for (O(n,\mathbb Z)).  Fitting observers descend to its
  orbit set but do not classify it.

- **CRT folds.** Chiral strata are residual sign torsors; achiral strata have
  inertia.  The previously observed branch degree is therefore an exact
  stabilizer law.

An observer on any one of these subjects descends to the ordinary orbit set
exactly when it is constant on orbits.  Keeping the action groupoid retains
the automorphisms lost by that coarse quotient.

## Consequence

The unified relation has acquired a two-stage quotient calculus:

\[
\text{raw lifts}
\longrightarrow
\text{kernel torsor}
\longrightarrow
[\text{torsor}/\text{symmetry}].
\]

The first arrow is controlled by exact or derived algebra.  The second is
controlled by affine cohomology only when its hypotheses are present, and by
stabilizers more generally.  This is strong enough to connect the lineages
while preserving their different ontologies.

The executable certificate is
[`apoly/fibre_groupoid_descent.py`](apoly/fibre_groupoid_descent.py), with
frozen evidence in
[`evidence/fibre-groupoid-descent-v1.json`](evidence/fibre-groupoid-descent-v1.json).

> **Freeze evidence, not ontology.**

