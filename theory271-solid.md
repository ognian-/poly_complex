# Theory271 — convergent cellular solid envelopes and product-defect realization

Advisory receiver-local proof packet. Main-campaign adjudication alone owns
admission; `automatic_promotions = 0`. Baseline commit:
`5ae54e5242d25db93bb6edf98750a9483f1044e6`. The arguments in Sections 1–7
were discovered before consulting any corpus source. Byte pins appear in the
companion JSON. No predecessor evidence is changed.

This preserves the pre-source discovery route. The subsequent separate
`theory271-solid-all-object.md` reconstructs a stronger source-conditioned
all-object theorem. The remaining-frontier statements here record what was
established before that additional argument, not a veto on it.

## 1. Fixed receiver and exact enlargement

Keep

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad \mathcal S=\operatorname{Mod}_{B_\bullet},
\quad K_n=\iota(B/t^n),\quad E=\operatorname{Rlim}_nK_n,
\quad L=E\otimes-,\quad \Lambda=\operatorname{Rlim}_n(K_n\otimes-).
\]

All products and colimits below are in S. We import precisely Theory270's
ordinary-derived product theorem and finite-envelope theorem, and its pinned
foundations: exact products and filtered colimits, the nondegenerate standard
t-structure, exact colimit preservation by L and iota, and the actual object
bound E in degrees [-1,1]. The latter is **not** a solid Tor-amplitude bound.

The new positive result allows a family to be assembled by **infinitely many
actual, possibly nonsplit, cellular attachments** whose finite envelope
depths have no common finite bound. Its guard is a cohomological convergence
condition proved on both the cells and their L-images, uniformly over the
family index. A concrete shifted-cell construction verifies the two bounds
without any assertion about E tensor an arbitrary solid heart object.

This extends the supplied-presentation calculus. It does not prove that the
resulting objects have no alternative uniform finite-depth presentations;
in particular it is not a nonmembership theorem for the old envelope.
It does not assert all-solid exchange, smashing completion, dualizability,
native perfectoid descent, or a nonzero outer defect.

## 2. Uniform cohomological stabilization commutes with products

Consider arbitrary families of sequential direct systems
\(X_i^0\to X_i^1\to\cdots\), with all maps actually supplied. Put
\(X_i=\operatorname{colim}_n X_i^n\) and
\(C_i^n=\operatorname{cofib}(X_i^n\to X_i^{n+1})\).

**Lemma 1.** Suppose there are integers a_n tending to positive infinity,
independent of i, such that every \(C_i^n\in\mathcal S^{\ge a_n}\).
Then the canonical map

\[
\operatorname{colim}_n\prod_i X_i^n\longrightarrow
\prod_i\operatorname{colim}_nX_i^n                                      \tag{1}
\]

is an equivalence.

**Proof.** Fix a cohomological degree r. Choose N such that a_n>r for all
n>=N. The exact cohomology sequence of each cell triangle shows that
\(H^r(X_i^n)\to H^r(X_i^{n+1})\) is an isomorphism for all i and n>=N:
both \(H^{r-1}(C_i^n)\) and \(H^r(C_i^n)\) vanish. Thus all diagrams
stabilize in this degree at the same N. Exact products and exact filtered
colimits compute H^r of the two sides of (1), and their comparison becomes

\[
\operatorname{colim}_n\prod_i H^r(X_i^n)
\simeq\prod_i H^r(X_i^N)
\simeq\prod_i\operatorname{colim}_nH^r(X_i^n).
\]

These are the maps induced by the actual transition maps and projections.
Nondegeneracy proves the assertion. No tensor-continuity claim or convergence
of an infinite extension spectral sequence is used. The assumption can be
weakened to uniform eventual H^r-stabilization for every r; the cell bounds
are a convenient independently verifiable sufficient condition.

## 3. A convergent-colimit closure theorem for exchange families

Call a family \((Z_i)_i\) exchangeable when its **canonical** comparison
\(L\prod_i Z_i\to\prod_i LZ_i\) is an equivalence. This terminology names
the conclusion, not a code-verifiable membership predicate.

**Theorem 2.** In the setup of Lemma 1 suppose:

1. for every n, the family \((X_i^n)_i\) is exchangeable;
2. the cells \(C_i^n\) and \(LC_i^n\) are uniformly lower-escaping over i:
   there are a_n,b_n tending to infinity with
   \(C_i^n\in\mathcal S^{\ge a_n}\) and
   \(LC_i^n\in\mathcal S^{\ge b_n}\) for every i.

Then the family \((X_i)_i\) is exchangeable. In particular condition 1
holds if, for each n, one finite d_n bounds Theory270 envelope presentations
of all \(X_i^n\). No bound on d_n as n varies is required.

**Proof.** Lemma 1 applies both to the input diagrams and, by exactness of L,
to their L-images with cells LC_i^n. Therefore

\[
\begin{aligned}
L\prod_iX_i
&\simeq L\operatorname{colim}_n\prod_iX_i^n\\
&\simeq\operatorname{colim}_nL\prod_iX_i^n\\
&\simeq\operatorname{colim}_n\prod_i LX_i^n\\
&\simeq\prod_i\operatorname{colim}_n LX_i^n
 \simeq\prod_i LX_i.                                             \tag{2}
\end{aligned}
\]

The middle equivalences at different n form a natural transformation,
because each is the canonical comparison. Every composite with an
i-projection is the tensor of the original projection. Hence (2) is the
canonical comparison, not an abstract equivalence of its endpoints.

The theorem makes no interchange of an inverse limit with a direct limit.
The filtered diagrams are a way of presenting their stage objects. Any
subsequent outer inverse tower retains its own actual bonds.

## 4. Explicit cell bounds without a solid Tor-amplitude assertion

Define classes of supplied presentations \(\mathcal P_d\) as follows.
P_0 consists of retracts of solid products of \(\iota Q_j\), where each
Q_j is an arbitrary ordinary projective B-module in degree zero. P_{d+1}
consists of retracts of cofibers of actual maps between P_d-presentations.
The classes are nested using a zero source. Arbitrary product and retract
data are retained. These are normalized cells, not shift-closed classes.

**Lemma 3.** For each nonnegative integer d,

\[
\mathcal P_d\subseteq\mathcal A_d,\qquad
P\in\mathcal P_d\Longrightarrow
P\in\mathcal S^{[-d,0]},\quad LP\in\mathcal S^{[-d-1,1]}.           \tag{3}
\]

The P_d classes are closed under arbitrary products.

**Proof.** For d=0, every iota Q_j is a retract of a coproduct of units.
Its L-image is a retract of a coproduct of E's, so is in [-1,1].
Theory270's product comparison (equivalently the compact-coefficient lemma
on this degree-zero family) and t-exact products give the same bound for
the solid product and its retracts. The inputs are in the heart.
For the induction, if U,V lie in [a,b], their cofiber lies in [a-1,b].
This follows directly from its long exact cohomology sequence, including
the cohomological shift sign. The same argument applies after exact L.
Products preserve these bounds, finite cofibers, and retracts. Induction
also proves membership in A_d. No global dimension of the solid heart or
flatness of a solid projective is asserted.

**Corollary 4 (convergent cellular envelope).** Let all X_i^0 have supplied
A_e-presentations for a common finite e. Suppose actual cell triangles have

\[
C_i^n=P_i^n[-s_n],\qquad P_i^n\in\mathcal P_{d_n},\qquad
                              s_n-d_n\longrightarrow+\infty.     \tag{4}
\]

Here d_n>=0 and s_n are integers independent of i; P_i^n, their maps, and
all retract data are supplied. Then X_i=colim_n X_i^n form an exchangeable
family. Depth d_n may grow at any rate.

Indeed (3) gives the explicit windows

\[
C_i^n\in[s_n-d_n,s_n],\qquad
LC_i^n\in[s_n-d_n-1,s_n+1].                                    \tag{5}
\]

Every finite stage is in a uniform finite envelope: start e_0=e and take
\(e_{n+1}=\max(e_n,d_n)+1\), since
\(X_i^{n+1}=\operatorname{cofib}(C_i^n[-1]\to X_i^n)\).
The general A_d classes, unlike normalized P_d, are shift closed.
Thus Theorem 2 applies using the literal bounds (5). One useful closed
schedule is

\[
d_n=n^2+n,\qquad s_n=n^2+2n+4,
\quad C_i^n\in[n+4,n^2+2n+4],\quad
LC_i^n\in[n+3,n^2+2n+5].                                     \tag{6}
\]

The arithmetic schedule proves the two connectivity guards for **any**
supplied attachments of these types. It does not construct them from an
untyped label. Zero attaching maps give an always available split example;
nonzero attaching maps and their native realization must be supplied, and
are permitted without any splitting assumption. The proof does not need a
nonzero attachment in every degree or claim such attachments always exist.

There is a related direct-sum proof for split attachments: when the input
and output cells are lower-escaping uniformly over i, sums equal products
in the cell index, products can be reassociated, and each fixed-depth cell
row satisfies Theory270 exchange. This alternate proof is preserved as a
useful special route. The filtered-colimit proof above additionally handles
genuine nonsplit attachments with exactly the same tail bounds.

## 5. Actual outer towers and completion remain distinct

Suppose \((M_i,f_i)\) is any actual countable inverse tower whose family
of stages satisfies Theorem 2 or Corollary 4. Its bonds need **not** preserve
the chosen filtrations, cell decompositions, or retract presentations.
The theorem established the canonical product comparison for the stage
objects. Its naturality intertwines the endomorphisms of the stage products
formed from the supplied bonds. Taking the two Roos fibers therefore gives

\[
L\operatorname{Rlim}_iM_i\simeq\operatorname{Rlim}_iLM_i,
\qquad O(M_\bullet)=0.                                       \tag{7}
\]

By the inherited exact outer-defect triangle,
\(D(\operatorname{Rlim}M_i)\simeq\operatorname{Rlim}D(M_i)\).
Neither side is thereby zero. In particular the old constant identity tower
on iota(B[1/p]) still has O=0 and nonzero completion defect. No filtration
construction turns a forward localization map into an inverse bond.

## 6. A canonical tower realizes every countable product defect

There is also an exact search reduction, valid for arbitrary solid Y_j and
not conditional on any positive exchange guard. Define

\[
G(Y)=\operatorname{cofib}\left(L\prod_{j\ge0}Y_j
                       \longrightarrow\prod_{j\ge0}LY_j\right),\qquad
T_n=\bigoplus_{0\le j<n}Y_j
\]

with the actual coordinate-deletion projection bonds T_{n+1}->T_n.

**Theorem 5.** The canonical outer defect of this tower is G(Y). If
\(F_T=\operatorname{cofib}(L\prod_nT_n\to\prod_nLT_n)\) and s_{F_T}
is its actual induced Roos shift, then

\[
O(T_\bullet)\simeq G(Y)
 \simeq\operatorname{fib}(1-s_{F_T}:F_T\to F_T).                \tag{8}
\]

**Proof.** The universal property of products identifies Rlim T_n with
prod_j Y_j: coordinate j is eventually constant with identity bonds.
Equivalently present the stages as products with zero in not-yet-born
coordinates and commute these limits. L preserves finite direct sums, so
the identical argument identifies Rlim LT_n with prod_j LY_j. Under these
canonical identifications the outer comparison is precisely the defining
product comparison for G(Y). The second equivalence is the inherited
all-object Roos theorem applied to these actual projection bonds.

Thus **a genuine nonzero countable product defect suffices to construct
a genuine outer defect**, without guessing a separate favorable bond map.
For an arbitrary preselected tower nonzero F still does not imply nonzero
O: the induced shift must be evaluated. In (8) that requirement is met by
the projection construction and proof, not dropped. F_T and G(Y) are
different definitions; this packet does not identify them with each other.
No nonzero G(Y) is constructed here. In particular neither growing depth
nor failure of the convergence guard supplies one.

## 7. Hostile controls and exact scope of native checks

**Uniformity is essential for the product/colimit step.** Let i>=0 and set
X_i^n=iota B for i<n, and zero otherwise, with the natural direct-system
maps. For each fixed i the diagram stabilizes. But

\[
\operatorname{colim}_n\prod_iX_i^n=\bigoplus_i\iota B,
\qquad \prod_i\operatorname{colim}_nX_i^n=\prod_i\iota B.
\]

The comparison is not an equivalence: Hom(iota B,-) identifies its map in
degree zero with sum_i B -> product_i B, and the all-ones sequence is not
in the image. On the sum side this uses only colimit preservation and full
faithfulness of iota; on the product side representable functors preserve
products. This detects failure without asserting conservativity of Gamma.
At every n the cell with i=n lives in degree zero, so the required **uniform**
connectivity never improves. Importantly these objects are ordinary, and
their L-product exchange still holds by Theory270. The hostile refutes a
bad proof interchange, not the true ordinary-input exchange theorem.

**Finite-prefix trap.** For any sampled length N, a schedule can agree with
(6) through N and then have s_n=d_n forever. Every inspected prefix passes
the positive-tail pattern, but the necessary all-index convergence guard
is false. The checker accepts only its explicitly described closed affine
gap family, not extrapolated values. Slope zero/negative, booleans posing
as integers, missing output bounds, and arbitrary solid labels are rejected
or receive honest abstention. Rejecting this guard never asserts O nonzero.

**Non-uniform depth alone is inconclusive.** A cone/retract presentation can
be padded to any larger depth using zero maps. Hence even an unbounded
sequence of supplied d_n is not evidence of minimal-depth growth. The new
theorem checks convergence of the actual cells; the bad case is a missing
certificate, not an impossibility theorem.

The companion Python module checks exact integer support-window recursion,
the cohomological shift orientation, symbolic affine-gap convergence and a
uniform stabilization modulus, the diagonal hostile, and the finite-prefix
trap. It is not an evaluator of solid objects, a membership algorithm, a
construction of unknown attaching maps, or an infinite theorem proved by
sampling. The symbolic claims have their full proofs above.

## 8. Authority and remaining frontier

The new local arguments are Lemma 1, the canonical exchange closure,
normalized-cell bounds, the convergent cellular envelope, and canonical
realization (8). The source-scoped foundations remain those explicitly
imported from the pinned predecessor. The exact native computations are a
third, strictly finite authority class; no Lean verification is asserted.

The strongest remaining tasks are an explicit countable family with nonzero
G(Y) in this receiver, to which Theorem 5 supplies actual outer bonds, or a
larger positive guard for nonconvergent, genuinely solid constructions.
Neither all-solid exchange nor a solid-heart Tor bound is obtained.
Perfectoid realization, descent, and ComparisonNerve remain open. All
companion receipts belong to one mathematical lineage.
