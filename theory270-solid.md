# Theory270 — unrestricted ordinary-input exchange and finite solid envelopes

Advisory receiver-local proof packet; main-campaign adjudication owns promotion.
`automatic_promotions = 0`. Baseline commit
`7aec3ae1f505b951c3fca1d8a63b52b3f71a7b2b`.
No corpus was consulted in discovering the arguments below. The companion
JSON pins the necessary inherited proofs, atlas and grammar.

## 1. Receiver, result, and boundary

Retain the exact receiver

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad\mathcal S=\operatorname{Mod}_{B_\bullet},
\quad K_n=\iota(B/t^n),\quad E=\operatorname{Rlim}_nK_n,
\quad L=E\otimes-,\quad\Lambda=\operatorname{Rlim}_n(K_n\otimes-).
\]

The inherited foundations are: the fully faithful exact, colimit-preserving
discrete embedding \(\iota:D(B)\to\mathcal S\); the complete standard
t-structure, with t-exact products and exact filtered colimits; compactness
of E; the compact-coefficient product lemma on uniformly bounded-above
factors; and the specific finite object bound \(E\in\mathcal S^{[-1,1]}\).
The latter bound is the Theory269 bound from the three-term Roos model,
not a new flatness or uniform solid Tor-amplitude assertion.

**Main theorem.** For every family \(X_i\in D(B)\), with no common upper or
lower cohomological bound and no restriction on ranks or coefficients, the
canonical comparison is an equivalence:

\[
E\otimes\prod_i^{\mathcal S}\iota X_i
  \xrightarrow{\sim}\prod_i^{\mathcal S}(E\otimes\iota X_i). \tag{1}
\]

Consequently every countable tower whose stages are ordinary derived
B-complexes embedded by iota has \(O=0\), for its actual arbitrary bonds.
The theorem also covers uniformly finite solid constructions from products
of these inputs, defined precisely in Section 5. This materially enlarges
the previous common-upper-bound and two-sided-lower-escape guards.

It is **not** an all-object tensor/product theorem in S, a claim that iota
preserves products, a proof of E dualizability, or a proof that completion
is smashing. In particular the known \(D(\iota B[1/p])\ne0\) remains intact.

## 2. An elementary finite global-dimension input

Put R=Z[t]. For any R-module A, including infinitely generated ones, there
is an exact induced-module sequence

\[
0\to R\otimes_{\mathbb Z}A\xrightarrow{\delta}
 R\otimes_{\mathbb Z}A\xrightarrow{\epsilon}A\to0,\qquad
\delta(t^j\otimes a)=t^{j+1}\otimes a-t^j\otimes ta,
\quad\epsilon(t^j\otimes a)=t^ja. \tag{2}
\]

Here A on the tensor factors is its underlying abelian group. The two
R-actions on the right of the formula for delta are deliberately different:
the first is polynomial multiplication on R, the second the supplied
endomorphism of A. The formulas are R-linear and epsilon delta=0.

For injectivity, a nonzero polynomial vector of highest degree d has under
delta the same nonzero leading coefficient in degree d+1. For exactness
in the middle, reduce each \(t^j\otimes a\) modulo the image of delta to
\(1\otimes t^ja\). Equivalently, given coefficients \(a_0,\ldots,a_d\), set
\(b_j=\sum_{k>j}t^{k-j-1}a_k\). Then, literally,

\[
\sum_{j=0}^d t^j\otimes a_j
 =1\otimes\sum_{j=0}^d t^ja_j
   +\delta\left(\sum_{j=0}^{d-1}t^j\otimes b_j\right). \tag{3}
\]

Every abelian group admits a free resolution of length at most one:
choose a free surjection and use that a subgroup of a free module over
the PID Z is free. Tensoring that resolution with the free Z-module R
shows that both induced modules in (2) have R-projective dimension at
most one. Lift delta between length-one projective resolutions; its
mapping cone resolves A in length at most two. Thus every R-module has
projective dimension at most two. Localize such a resolution at 1+t.
Localization is exact and takes projectives to projectives, and any
B-module A is already unchanged by this localization. Therefore

\[
                         \operatorname{gldim}B\le2. \tag{4}
\]

Only the upper bound is needed. It holds for arbitrary modules, not just
finitely generated modules or perfect complexes. No claim about the
global dimension of the solid heart is made.

## 3. Formal projective families and the finite-overlap argument

Call an ordinary complex formal projective if it has the supplied form
\(P_i=\bigoplus_{q\in\mathbb Z}P_i^q[-q]\), where every \(P_i^q\) is an
ordinary projective B-module. This is a construction, not a supposition
that arbitrary complexes split. Write \(A_i^q=\iota(P_i^q)\).

Exact coproducts and t-exact products imply the following elementary
finite-overlap fact. For a family \(Z_q\) such that, in each degree r,
only finitely many \(H^r(Z_q)\) are nonzero, the canonical
\(\bigoplus_q Z_q\to\prod_q Z_q\) is an equivalence: its H^r map is the
finite direct-sum/product isomorphism, and the standard t-structure is
nondegenerate. This also applies to any family with support in
\([q+a,q+b]\), for fixed finite integers a,b. It is stronger than the
lower-escape argument when indices run in both directions.

Since a projective module is a retract of a possibly infinite free module,
\(LA_i^q\) is a retract of a coproduct of copies of E. Exact coproducts
give the **uniform bound on this specified class**

\[
                       LA_i^q\in\mathcal S^{[-1,1]}. \tag{5}
\]

No assertion about tensoring E with an arbitrary solid heart object is
used. For each fixed q the source product lemma applies to the degree-zero
family \(A_i^q\):

\[
L\prod_i A_i^q\simeq\prod_i LA_i^q. \tag{6}
\]

Now all equivalences in the following chain are the canonical sum/product
or product-reassociation maps (or their inverses):

\[
\begin{aligned}
L\prod_i\iota P_i
&\simeq L\prod_q(\prod_i A_i^q)[-q]\\
&\simeq L\bigoplus_q(\prod_i A_i^q)[-q]\\
&\simeq\bigoplus_q(\prod_i LA_i^q)[-q]\\
&\simeq\prod_q(\prod_i LA_i^q)[-q]\\
&\simeq\prod_i\bigoplus_q LA_i^q[-q]
 \simeq\prod_i L\iota P_i. \tag{7}
\end{aligned}
\]

For the second line each inner product is in the heart, so exactly one
q contributes to any fixed cohomological degree. For the fourth line
and the penultimate line, (5) and t-exact products give at most three
contributing q's in each degree. L preserves coproducts. Equation (6)
is the only use of the source product-exchange lemma, and its inputs are
all in degree zero. The composites with each projection in (7) are the
maps induced by the original projection \(\prod_i\iota P_i\to\iota P_i\).
Thus (7) proves the actual comparison, not an unnamed isomorphism.

## 4. Every unbounded ordinary complex has a uniform two-step resolution

For an arbitrary X in D(B), choose, in every degree q, a free surjection
\(P_0^q\twoheadrightarrow H^q(X)\). Projectivity lifts it to cycles of a
representative complex, giving a map
\(P_0=\bigoplus_qP_0^q[-q]\to X\). It is surjective on every cohomology
group. If \(Y_1=\operatorname{fib}(P_0\to X)\), its long exact sequence
gives the short exact sequences

\[
0\to H^q(Y_1)\to P_0^q\to H^q(X)\to0. \tag{8}
\]

By (4), every \(H^q(Y_1)\) has projective dimension at most one.
Repeat the construction with a formal free \(P_1\to Y_1\), surjective
on all cohomology, and put \(Y_2=\operatorname{fib}(P_1\to Y_1)\).
Now every \(H^q(Y_2)\) is projective. Lift the identity of each such
cohomology module to cycles and sum the resulting maps. This gives a
quasi-isomorphism

\[
                 \bigoplus_qH^q(Y_2)[-q]\xrightarrow{\sim}Y_2. \tag{9}
\]

Thus there are two actual triangles
\(Y_2\to P_1\to Y_1\) and \(Y_1\to P_0\to X\), whose terminal
ingredients are formal projective complexes. No truncation limit, bounded
resolution of a chosen representative, or false splitting of X was used.
The choices need not be functorial.

Make these choices separately for every member X_i of the family. Apply
the natural product comparison to the resulting family of first triangles.
Products and L preserve finite exact triangles; (7) proves two of the
three vertical maps are equivalences, hence the third is too. Repeat with
the second triangles. This proves (1). Nonfunctorial resolutions do not
affect the canonical comparison: it is natural in each chosen triangle.

For an actual countable tower, use the Roos fiber of 1-shift. The comparison
on its product is (1), and naturality intertwines the actual shifts, so

\[
L\operatorname{Rlim}_i\iota X_i
 \simeq\operatorname{Rlim}_iL\iota X_i,\qquad O=0. \tag{10}
\]

Consequently \(D(\operatorname{Rlim}\iota X_i)
\simeq\operatorname{Rlim}D(\iota X_i)\), by the inherited outer-defect
triangle. Neither term is claimed to vanish.

## 5. A finite solid envelope, including products and pro-systems

Define classes \(\mathcal A_d\) of **supplied presentations** in S.
An \(\mathcal A_0\)-presentation is a retract of a solid product
\(\prod_j\iota X_j\), with arbitrary ordinary complexes X_j. Given d,
an \(\mathcal A_{d+1}\)-presentation is a retract of
\(\operatorname{cofib}(U\to V)\), where U,V have
\(\mathcal A_d\)-presentations. Include the displayed maps and retract
data; membership is not inferred from finite samples or from Gamma.
The classes are nested (use U=0), stable under shifts and finite sums.

**Finite-envelope theorem.** Each \(\mathcal A_d\) is closed under
arbitrary products, and L commutes with every product of objects with
\(\mathcal A_d\)-presentations. In particular any countable tower with
one **uniform finite d** for all its stages has O=0.

For d=0 flatten the two product indices, use (1), and pass to the supplied
retracts. For the induction, products preserve finite cofibers and
retracts, so a product of the displayed presentations again has depth
d+1. Apply naturality of the comparison to the family of cofiber
triangles and use the induction hypothesis twice. Retracts finish.
The Roos argument then proves the tower statement.

For example a countable derived limit of \(\mathcal A_d\)-objects is
the fiber of an endomorphism of their product, and hence has an
\(\mathcal A_{d+1}\)-presentation (shift the appropriate cofiber).
This permits any supplied **fixed finite number** of nested countable
derived-limit constructions from ordinary complexes, with arbitrary
bonds and no cohomological amplitude restrictions. It does not permit
unbounded construction depth across the outer stages. Product stages are
not replaced by ordinary products under iota.

## 6. Genuine nonformal input and hostile controls

Take a prime p and \(k=B/(p,t)\ne0\). The ordinary complex
\(C=[B^2\xrightarrow{(p,t)}B]\) in degrees 0,1 has
\(H^0(C)=B\), generated by (-t,p), and \(H^1(C)=k\). It is not formal.
Indeed (p,t) is a regular sequence, and its Koszul resolution

\[
0\to B\xrightarrow{(-t,p)}B^2\xrightarrow{(p,t)}B\to k\to0
\]

represents the generator 1 in
\(\operatorname{Ext}^2_B(k,B)=B/(p,t)\). This is the connecting
k-invariant of C, so it does not vanish. Applying Hom(-,B) to the displayed
resolution computes the last cokernel as B/(p,t), establishing the
claim directly. Thus (1) covers genuinely nonformal X_i, arbitrary
shifts of these, and arbitrary bonds; it is not merely the old split
positive-shift argument in different notation. This finite example alone
was already bounded; its purpose is to validate the nonsplitting step,
not to claim a new result merely for bounded factors.

Additional controls retain the precise obstruction maps:

* Constant towers, arbitrary ordinary localization towers with genuine
  inverse bonds, arbitrary unbounded complexes of those coefficients,
  and solid product stages of them fall under (10) or Section 5. Their
  outer defect is zero even when their stage completion defects are not.
* The natural inclusions between successively larger localizations are
  forward maps, not automatic inverse bonds. The theorem does not invent
  backward maps or coherence. Supplied legitimate bonds are required.
* The constant identity tower U=iota(B[1/p]) has O=0 and D(limit)=D(U)\ne0.
  Hence vanishing outer defect must not be advertised as completion success.
* For the finite partial-product projection tower on arbitrary iota X_j,
  the actual outer comparison is precisely (1); its F is already zero.
  More generally Section 5 makes F=0 for every uniformly finite-depth
  family. No conclusion here uses a nonzero F as a substitute for O.
* The finite object bound on E cannot be applied to arbitrary solid
  coefficients. The proof uses it only on free/projective ordinary
  coefficients and proves all subsequent exchanges by finite constructions.
* A family of presentations whose depths tend to infinity does not acquire
  a uniform-depth certificate from any finite prefix. The theorem abstains.

## 7. Authority, exact checks, and remaining frontier

The new proof imports the pinned solid foundations but proves its ordinary
global-dimension input, unbounded two-step construction, finite-overlap
exchange, and finite-envelope closure locally. The finite native checks
verify the exact induced-module delta/remainder identities without deleting
the leading term, degree-overlap formulas, Koszul composition and residue,
and closed-family guard separation. They are arithmetic shadows, not an
implementation of S or a finite proof of an infinite exchange theorem.

No nonzero outer defect is constructed. The frontier is now sharply
smaller: seek stages not admitting a supplied uniform finite presentation
in the above envelope, or prove a genuinely new uniform presentation or
Tor bound there. The first possibility includes diagrams of increasingly
deep genuinely solid constructions, but growing depth is not evidence
of nonzero O. The exact inherited test remains
\(O=\operatorname{fib}(1-s_F:F\to F)\), with its actual induced shift.
Perfectoid realization, effective descent, ComparisonNerve, arbitrary
solid exchange, and Lean verification remain open. All companion receipts
are one mathematical lineage; automatic promotion remains zero.
