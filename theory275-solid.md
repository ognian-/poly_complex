# Theory275 — native invisible operator algebras and recurrence cofibers

Advisory receiver-local reconstruction at baseline
`ed4c5755048c9e8cfd70469de0dff74c7136ebdb`.
`automatic_promotions = 0`; only the main campaign adjudicates admission.
The discovery and proofs below use pinned local prerequisites, with no new
corpus intake and no source-mirror changes. They construct native maps;
ordinary sections supply negative obstructions, never positive replacement
objects. Companion finite calculations are not native-category execution.

## 1. Fixed receiver and scope

Retain the actual Theory273–274 objects and functors:

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad E=\operatorname{Rlim}_n\iota(B/t^n),
\quad R=E[1/t],\quad A=\mathbb Z[[t]],\quad C=A[1/t],
\]
\[
\mathcal N=\{E\text{-local, }t\text{-invertible native objects}\},
\quad F:D(C)\hookrightarrow\mathcal N,\quad
\Gamma_CF=\mathrm{id},\quad
\mathsf Q=\operatorname{cofib}(F\Gamma_C\longrightarrow\mathrm{id}),
\quad\mathcal K=\ker\Gamma_C.
\]

For this packet all index sets are \(\mathbb N=\{0,1,\ldots\}\). Write

\[
P=\prod_{n\ge0}^{\mathcal S}B,\quad
Y=\prod_{n\ge0}^{\mathcal S}E\simeq E\otimes P,\quad
G=Y[1/t]=R\otimes P,\quad H=\mathsf QG,
\]
\[
X=\prod_{n\ge0}^{\mathcal N}R,\qquad \rho:G\longrightarrow X.
\]

Theory273 supplies compactness of G in N, nonzero H compact in K, and
\(\Gamma_CG=M=(A^{\mathbb N})[1/t]\). Theory274 supplies
\(\Gamma_CX=C^{\mathbb N}\), the common-pole inclusion
\(\Gamma_C\rho:M\hookrightarrow C^{\mathbb N}\), nonzero Qrho, and:

* A native map with compact source is Q-null exactly when it factors
  through a finite R-cellular object.
* Infinite fraction-field rank of the induced section map obstructs
  such a factorization.
* A compact R-cellular object is finite R-cellular, so its section
  complex is perfect over C.

The scope is an exact operator classification for a supplied matrix class,
native recurrence kernels/cofibers, a faithful rational shift action, and
hostiles for coefficient and product changes. It is not a classification
of all native endomorphisms or all geometric completion defects. We write
\(K_0=\operatorname{Frac}(C)\), distinct from the category K.

## 2. The exact finite-column ideal

Let RF(A) be the ring of countable matrices over A with **finite support in
each row**; there is no uniform bound on row lengths. Define

\[
\operatorname{RF}_{\mathrm{bp}}(C)
 =\bigcup_{m\ge0}t^{-m}\operatorname{RF}(A).
\tag{1}
\]

Thus every matrix in (1) has one common lower t-degree bound across all
its entries. Matrix products are defined: each output row is a finite
sum of finite rows, and pole bounds add. Let FC be the two-sided ideal
of matrices with only finitely many nonzero columns. Such columns may
have infinitely many entries. FC is an ideal because multiplying on the
right only uses the finitely many rows of the other factor selected by
the nonzero columns; multiplying on the left cannot create new columns.

**Native construction.** A row of a matrix over A defines a finite sum of
coordinate projections Y→E followed by the actual scalar endomorphisms
of E. More precisely, localization adjunction identifies the entire derived
endomorphism algebra of its E-local unit with RHom_S(B,E)=A[0]; this supplies
the coherent scalar action, not only an abstract degree-zero group match.
The product universal property supplies Y→Y. These maps and
their compositions satisfy the literal matrix identities. Localizing at
t, and multiplying by one common t-power inverse, constructs the native
map T:G→G for (1). No map is invented from an abstract section matrix.
For coefficients in B the same construction already exists on P.

**Theorem 1 (effective-class kernel, all indices).** The representation

\[
\operatorname{RF}_{\mathrm{bp}}(C)/\mathrm{FC}
 \lhook\joinrel\longrightarrow
 \operatorname{End}_{\operatorname{Ho}(\mathcal K)}(H)
\tag{2}
\]

is injective. Equivalently, for this native supplied class,

\[
\mathsf QT=0\iff T\text{ has finitely many nonzero columns}.
\tag{3}
\]

In particular Q(T1)=Q(T2) exactly when T1−T2 has finitely many nonzero
columns. This is an exact mathematical criterion on the whole matrix,
not a finite-sampling decision algorithm for arbitrary infinite inputs.

**Proof.** If the nonzero columns are indexed by a finite set S, the
actual map factors

\[
G\xrightarrow{\pi_S}R^S\xrightarrow{\text{specified columns}}G.
\tag{4}
\]

The second arrow exists before localization as E^S→Y after the one
common pole is cleared. Thus (4) is a native finite-cell factorization,
and Q kills T.

Conversely suppose T has infinitely many nonzero columns. Regard its
rows as vectors in the direct sum \(K_0^{(\mathbb N)}\). Their span is
infinite-dimensional: if finitely many rows spanned it, the union of
their finite supports would contain the support of every row, leaving
only finitely many nonzero columns. Consequently for every d there are
d independent rows. Their supports have finite union, so some finite
submatrix has rank d over K0. Its selected columns are the sections
T(e_j), tested by finitely many coordinate projections. Their images in
\(K_0\otimes_C M\) are independent. Therefore Gamma_C T has infinite
fraction-field-rank image. G is compact in N, so Theory274's native
factorization obstruction proves QT≠0. This proves (3) and (2).

**Product version.** All row-finite C-matrices, without a common pole
bound, act natively on X by the product universal property. They satisfy

\[
\operatorname{RF}(C)/\mathrm{FC}
 \lhook\joinrel\longrightarrow
 \operatorname{End}_{\operatorname{Ho}(\mathcal K)}(\mathsf QX).
\tag{5}
\]

For finitely many columns the native factorization is X→R^S→X.
For infinitely many columns apply the preceding finite-submatrix rank
argument to the actual composite T rho:G→X. Its source G is compact
and its section map has infinite-rank image, so Q(T rho)≠0; hence QT≠0.
No compactness of X is presumed. Uniform-pole matrices intertwine rho,
so (2) and (5) retain the actual, nonzero operator-compatible map Qrho.

There are native maps outside this representation. In particular q:G→H
has zero section map but nonzero Q-image; no finite-column conclusion
applies to an arbitrary map specified only by its sections.

## 3. Explicit shifts and finite-state recurrence splittings

On P, Y, G and X let L and U be the actual coordinate maps

\[
(Lx)_n=x_{n+1},\qquad (Ux)_0=0,\quad (Ux)_{n+1}=x_n.
\]

Their exact native identities are

\[
LU=1,\qquad UL=1-e_0\pi_0.
\tag{6}
\]

The last term factors through the unit. Thus QL is invertible on H
and QX, with inverse QU. The algebraic unilateral shift has become a
genuine Laurent shift on the invisible objects, not merely an isomorphism
of a chosen section quotient. Already on P, fib L=B and cofib L=B[1];
on G and X these objects are R and R[1].

Let

\[
p(z)=z^d+a_{d-1}z^{d-1}+\cdots+a_0\in A[z]
\tag{7}
\]

be monic, including d=0 and p=1. For initial coordinates
\(u=(u_0,\ldots,u_{d-1})\) and a target sequence y, recursively define

\[
x_i=u_i\ (i<d),\qquad
x_{n+d}=y_n-\sum_{i=0}^{d-1}a_i x_{n+i}.
\tag{8}
\]

Every x-coordinate in (8) is a finite A-linear expression in u and
finitely many y-coordinates. Thus (8) constructs an actual native map
\(E^d\oplus Y\to Y\). Its inverse is the actual map
\(x\mapsto(\pi_{<d}x,p(L)x)\): induction verifies both composites
coordinatewise as finite algebraic identities. Hence it is a native
equivalence, not just an isomorphism of section modules.

**Theorem 2 (monic recurrence cofibers).** Localizing that equivalence gives

\[
G\simeq R^d\oplus G,\qquad
\operatorname{fib}(p(L):G\to G)\simeq R^d,\qquad
\operatorname{cofib}(p(L))\simeq R^d[1].
\tag{9}
\]

Under the displayed equivalence p(L) is projection onto the second
summand. Its native right inverse S_p takes zero initial data in (8).
If K_p:R^d→G takes y=0, then

\[
p(L)S_p=1,\qquad S_pp(L)=1-K_p\pi_{<d}.
\tag{10}
\]

S_p is row-finite over A and the error has only its first d columns
possibly nonzero. Therefore Qp(L) is an equivalence with the effective
row-finite inverse QS_p. For p over B the whole splitting already exists
on P with B^d in place of R^d. A unit leading coefficient in A is enough
after normalization; a general nonunit is not.

On X the same construction works for every monic p in C[z], with no
common-pole condition, because every recurrence coordinate uses a finite
number of actual C-scalar operations. Thus (9) holds on X for all such
p, and Qp(L) is invertible on QX. The extension of the coefficients from
A to C here is a **change of receiver**, not an automatic theorem on G.

## 4. Faithful rational actions and a completed inverse

Let Sigma be the multiplicative set of monic polynomials in A[z]. Equations
(9)–(10), together with invertibility of t, give a commutative ring action

\[
\mathcal D_0=A[z][t^{-1},\Sigma^{-1}]
 \lhook\joinrel\longrightarrow\operatorname{End}(H).
\tag{11}
\]

It is faithful. A nonzero polynomial a(z) has infinitely many nonzero
columns in its row-finite matrix a(L): its top nonzero coefficient occurs
in every shifted row. Theorem 1 implies Qa(L)≠0. The denominator maps are
automorphisms, so a nonzero fraction cannot act by zero. The same ring
acts faithfully on QX and makes Qrho D0-linear. On QX alone the larger
monic localization \(C[z][\{\text{monic in }C[z]\}^{-1}]\) acts faithfully
by the product version of Theorems 1–2.

There is another native inverse, not supplied by a row-finite matrix
with a common pole bound. Let

\[
\mathcal U=\{u(z)\in A[z]:u(z)\bmod t=1\text{ or }-1\}.
\]

**Theorem 3 (complete-unit inverses).** Every u(L), u in U, is already an
equivalence on Y and G. Therefore (11) extends faithfully to

\[
\mathcal D_G=A[z][t^{-1},\Sigma^{-1},\mathcal U^{-1}]
 \lhook\joinrel\longrightarrow\operatorname{End}(H).
\tag{12}
\]

**Native proof.** Theory266 supplies E/t^n≃iota(B/t^n) compatibly with
E=Rlim E/t^n. Finite exact constructions commute with products in a
stable category, so

\[
Y/t^n=\prod(E/t^n),\qquad Y\simeq\operatorname{Rlim}_nY/t^n.
\]

For u=±(1+t v), u(L) modulo t^n has the finite inverse
\(\pm\sum_{k=0}^{n-1}(-t v(L))^k\). Thus u(L) is an equivalence on each
native reduction, and hence on their actual limit Y. Localization gives
the equivalence on G. Alternatively its cofiber is derived complete and
has zero t-reduction, so all reductions and the cofiber itself vanish.
Faithfulness follows by the same numerator argument as in (11).

For u=1−tz the inverse on ordinary sections is

\[
((1-tL)^{-1}y)_n=\sum_{k\ge0}t^k y_{n+k}.
\tag{13}
\]

This converges t-adically and retains any one common lower bound shared
by y. Formula (13) describes the sections of the native inverse just
constructed; it is not being used to manufacture a native map. In fact its
Q-class has **no** representative in (2). If a row-finite bounded-pole V
represented the inverse, Theorem 1 would make (1−tL)V−1 supported on a
finite set S of columns. For j outside S, the column V(e_j) would be the
unique solution to (1−tL)x=e_j, whose nth entry is t^(j−n) for n≤j and
zero otherwise. Every fixed row n would then have nonzero entries in
infinitely many columns j≥n outside S, contradicting row-finiteness.
Thus the operator representation (2) is genuinely proper.

Monicity is sufficient, not necessary. For example 1−2tL is already an
equivalence on G by Theorem 3 even though its leading coefficient −2t is
not a unit of C. This contrasts sharply with 1−2L below; a positive
t-degree in the nonconstant part changes the native conclusion.

**Sharp common-pole hostile.** On G, the monic C-polynomial
p(z)=z−t^{-1}=−t^{-1}(1−tz) is an actual equivalence, so its fiber is zero.
On X, its recurrence fiber is R, embedded by

\[
R\longrightarrow X,\qquad r\longmapsto(t^{-n}r)_{n\ge0}.
\tag{14}
\]

The map (14) is native by the product universal property. It cannot
factor through rho: such a factorization, evaluated on the section 1,
would put (t^{-n}) in M, contradicting the common-pole bound. Thus the
claim “every monic C-polynomial on G has kernel R^d” is false. Q kills
the R-fiber on X, so this does not contradict quotient invertibility.
We do not claim all monic C-polynomials invert on H, nor that all the
extra U denominators from (12) act invertibly on QX. The coefficient and
receiver extensions must remain separate.

## 5. An integral nonmonic recurrence that survives Q

Monic denominators cannot be replaced by all nonzero polynomials. Consider

\[
a=1-2L:G\longrightarrow G,\qquad Z=\operatorname{cofib}(a).
\tag{15}
\]

This is an actual B-coefficient operator already defined on P. Its
ordinary section computation is exact and explicit. Put
\(\widehat A_2=\mathbb Z_2[[t]]\), an ordinary ring, and define

\[
\Psi:A^{\mathbb N}\longrightarrow\widehat A_2/A,
\qquad (y_n)\longmapsto\sum_{n\ge0}2^n y_n\pmod A.
\tag{16}
\]

The sum means coefficientwise 2-adic convergence; no native 2-adic
completion identification is asserted. Choosing the binary digits of
every t-coefficient makes Psi surjective. The operator 1−2L is injective
on A^N: x_n=2x_{n+1} forces every integer coefficient of x0, and then of
every xn, divisible by arbitrarily large powers of 2.

Telescoping shows Psi((1−2L)x)=0. Conversely, if the sum in (16) belongs
to A, call it b. Then

\[
x_n=\frac{b-\sum_{i<n}2^i y_i}{2^n}\in A
\tag{17}
\]

because every integer coefficient in the numerator is divisible by 2^n
in Z2 and hence in Z. Equation (17) satisfies x_n−2x_{n+1}=y_n. Thus

\[
0\to A^{\mathbb N}\xrightarrow{1-2L}A^{\mathbb N}
 \xrightarrow{\Psi}\widehat A_2/A\to0
\tag{18}
\]

is exact. Localizing this ordinary exact sequence at t and applying
exactness of the already specified section functor gives

\[
\Gamma_C Z=(\mathbb Z_2[[t]][1/t]/C)[0].
\tag{19}
\]

The module in (19) has infinite C-rank. Choose arbitrarily many constants
alpha_i in Z2 such that 1,alpha_1,...,alpha_d are Q-linearly independent;
these exist because Q has countable finite-dimensional spans whereas Z2
is uncountable. If \(\sum f_i(t)\alpha_i\) lies in C with f_i in C, clear
their finite common negative t-bound and compare each t-coefficient.
Q-linear independence forces every coefficient of every f_i to be zero.
Thus the alpha_i classes are C-linearly independent in (19), for every d.

Z is compact in N, being a cofiber of a map between compact G's. If QZ
were zero, Theory274 would make Z finite R-cellular and (19) perfect.
Its infinite fraction-field rank contradicts perfection. Therefore

\[
\boxed{\mathsf QZ\ne0,\qquad
       1-2\mathsf QL\text{ is not invertible on }H.}
\tag{20}
\]

This is a new actual invisible recurrence cofiber, not merely a failed
ordinary surjectivity test. Sections first disprove finite-cellularity
of the compact native cofiber, and only then Q-nonvanishing follows.

There is an even simpler scalar hostile: Q(2:G→G) is not invertible.
Its compact cofiber has sections
\((\mathbb F_2[[t]]^{\mathbb N})[1/t]\), concentrated in degree zero and
infinite-dimensional over C/2=F2((t)) by the standard coordinate vectors.
It cannot be a finitely generated C-module and hence cannot be perfect.
Thus H does not support the full fraction field C(z) extending this
action. Even the scalar 2 is not automatically inverted.

## 6. Exact companion checks and guards

`apoly/theory275_solid.py` checks finite recurrence identities using exact
integral Laurent-polynomial arithmetic: p(L)S_p=1 and S_pp(L)=1−K_p pi, initial-data recovery,
shift orientation, finite-column residuals, complete-unit inverses modulo
specified t-powers, and finite telescoping/divisibility controls for (18).
Its tests reject nonmonic input, wrong orientation, broken recurrence,
and insufficient finite pole certificates. These are bounded shadows,
not a formal-series solver, an infinity decision procedure, native
category execution, proof of infinite rank, or Lean verification.

Essential guards and non-claims:

* Row-finiteness supplies each coordinate map. Arbitrary infinite sums
  require a separate native convergence construction such as Theorem 3.
* One common entry pole bound supplies a map on G. Arbitrary row-finite
  C-matrices automatically act on X, not automatically on G.
* Finitely many nonzero columns, not merely finitely many columns inspected,
  is the exact ideal condition. Infinite rank is an all-index proof.
* Compactness of G is used for the negative implication in (3) and for
  precomposition in (5); compactness of recurrence cofibers is used in (20).
* Finite-cell factors and recurrence splittings are supplied natively.
  Finite rank of sections alone remains insufficient for arbitrary maps.
* Monic A-coefficients preserve common poles under forward recursion.
  Monic C-coefficients on G need not give the fiber in (9).
* A nonunit leading coefficient is not permission to divide by it.
  The hostile 1−2L and the scalar 2 remain noninvertible after Q.
* H is compact in K, not in N. This packet does not identify all End(H),
  all invisible objects, or a single countable generator for every admitted
  cardinality. It does not supply a perfectoid adapter or ComparisonNerve.

## 7. Synthesis and successor frontier

The finite-cell ideal now has an exact native computation on a substantial
explicit operator class: row-finite bounded-pole matrices modulo their
finite-column ideal. Monic integral recurrences yield actual finite-cell
kernels and effective inverses on H; complete-unit recurrences add native
infinite-row inverses. These provide faithful, non-field rational actions.
The nonmonic 1−2L cofiber survives invisibly and prevents a blanket rational
function-field collapse. Product X admits a larger coefficient class, with
the exact kernel discrepancy (14) recording the common-pole obstruction.

The next frontier is to classify additional coefficient-sensitive
recurrence denominators, or to produce one specified geometric defect
with a native presentation in this operator calculus. The result is not
that all probes are now finitely decidable. E-product exchange and the
fixed-receiver outer comparison remain unchanged; the hard geometric
obligations, descent and ComparisonNerve remain open. Main owns independent
review, recurrent benchmark/source/trajectory lanes and authoritative
publication. All finite companions below are one mathematical family.
