# Theory276 — arithmetic native towers and rational invisible slopes

Advisory receiver-local mathematics, campaign baseline
`b093fb46ba89cd06bb84a5631753ab3dd94b5049`; execution began at the committed
Theory276 blind-freeze head `a1e65b6f802a56bca94fc29f1bd107077d7bb670`.
`automatic_promotions = 0`. Main adjudication alone changes authoritative
atlas/grammar records. No corpus mirror was read or changed for this packet;
the already reviewed native prerequisites below are necessary proof inputs,
not sources of the new recurrence theorems. Finite companions are one
mathematical family, not independent evidence for infinite statements.

## 1. Receiver, precise inherited inputs, and scope

Use the actual objects, products and functors from Theory273–275:

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad
\mathcal S=\operatorname{Mod}_{B_\bullet},\quad
E=\operatorname{Rlim}_{n\ge1}\iota(B/t^n),\quad R=E[1/t],
\]
\[
A=\mathbb Z[[t]],\quad C=A[1/t],\quad
Y=\prod_{n\ge0}^{\mathcal S}E,\quad G=Y[1/t],
\quad H=\mathsf QG.
\]

The native E-local, t-invertible category is N. The actual cellular
adjunction is \(F:D(C)\rightleftarrows\mathcal N:\Gamma_C\), with
\(F(C)=R\), \(\Gamma_CF=\mathrm{id}\),
\(\mathsf Q=\operatorname{cofib}(F\Gamma_C\to\mathrm{id})\), and
\(\mathcal K=\ker\Gamma_C\). The kernel of Q is Loc_N(R), not K.

Necessary local references, with hashes in the JSON:

* `theory273-solid.md` Sections 2–4: actual algebraic cellular adjunction,
  exact colimit-preserving Gamma_C and Q, compact G in N, compact H in K,
  and \(\Gamma_CG=(A^{\mathbb N})[1/t][0]\).
* `theory274-solid.md` Section 2, Theorem 1, especially equation (4): a
  compact Q-acyclic object in N is finite R-cellular, so its section
  complex is perfect over C. This is the native nonvanishing bridge.
* `theory275-solid.md` Sections 1 and 3: coherent scalar endomorphism
  actions and actual product-coordinate maps \((Lx)_n=x_{n+1}\); finite
  algebraic recurrence formulas construct native product splittings.
  Sections 4–5 and `theory275-solid-review.md` Sections 1, 3–4 retain the
  common-pole guard, the nonconservativity warning, and the nonrational H
  hostile (multiplication by 2 is not invertible on H).

The algebraic structure of S includes its genuine derived Z-action and
cotensors by ordinary Z-complexes. Below \(\operatorname{RHom}_{\mathbb Z}
(M,E)\) means that native cotensor, computed by products from a free
resolution of M. It is not the ordinary section complex and does not
replace E by a discrete object.

Fix integers a,b with \(b\ge2\) and \(\gcd(a,b)=1\). Thus a is nonzero
and may have either sign. Define actual maps and cofibers

\[
T_{a,b}=a-bL:G\longrightarrow G,\qquad
Z_{a,b}=\operatorname{cofib}(T_{a,b}),\qquad
W_{a,b}=\mathsf Q Z_{a,b}
 =\operatorname{cofib}(a-b\mathsf QL:H\to H).
\tag{1}
\]

Z_ab is compact in N, because G is. W_ab is compact in K, because H
is; neither statement promotes H or W_ab to compactness in N. The
goals are exact arithmetic-family sections, a genuine native tower and
prime-support decomposition, rationality of its nonzero invisible part,
and precisely equivariant slope separation. No perfectoid realization,
arbitrary-endomorphism classification, or full isomorphism classification
of underlying objects is asserted.

## 2. All-index ordinary calculation, including nonunit numerator

Put \(\mathbb Z_b=\operatorname{lim}_k\mathbb Z/b^k\) and
\(\widehat A_b=\mathbb Z_b[[t]]\), both ordinary rings. Since a is
invertible in Z_b, the coefficientwise convergent sum defines

\[
\Psi_{a,b}:A^{\mathbb N}\longrightarrow\widehat A_b/A,
\qquad (y_n)\longmapsto
 \sum_{n\ge0}b^n a^{-n-1}y_n\pmod A.
\tag{2}
\]

**Theorem 1.** There is an exact sequence of ordinary A-modules

\[
0\longrightarrow A^{\mathbb N}\xrightarrow{a-bL}A^{\mathbb N}
 \xrightarrow{\Psi_{a,b}}\widehat A_b/A\longrightarrow0.
\tag{3}
\]

**Proof.** If ax_n=bx_{n+1}, then
\(a^k x_n=b^k x_{n+k}\). Coprimality forces every integer coefficient
of x_n to be divisible by every b^k; hence x_n=0. For any x, finite
telescoping gives

\[
\sum_{n=0}^{N-1}b^n a^{-n-1}(a x_n-bx_{n+1})
 =x_0-b^N a^{-N}x_N.
\tag{4}
\]

For each fixed t-coefficient, x_N is an integer, so the last term tends
to zero in Z_b regardless of its ordinary size. Thus im(a-bL) lies in
ker Psi.

Conversely suppose the sum in (2) is h in A. Define

\[
x_n=\frac{a^n h-
      \sum_{i=0}^{n-1}a^{n-1-i}b^i y_i}{b^n}.
\tag{5}
\]

The numerator has integral coefficients. The tail expression for h
makes each of them divisible by b^n in Z_b. The elementary equality
\(\mathbb Z\cap b^n\mathbb Z_b=b^n\mathbb Z\) therefore puts x_n in
A. Direct subtraction proves ax_n-bx_{n+1}=y_n. This is the integral
converse; no division by a or b in A has been presumed.

For surjectivity let beta_0 be any element of Z_b. Recursively choose
y_n in {0,...,b-1} congruent to a beta_n modulo b and put
\(\beta_{n+1}=(a\beta_n-y_n)/b\in\mathbb Z_b\). Then
\(\beta_0=\sum_{n<N}b^na^{-n-1}y_n+b^Na^{-N}\beta_N\).
Taking the limit gives (2). Perform this independently for every
t-coefficient of an element of Z_b[[t]] and group the nth digits into
y_n in A. This proves surjectivity without an unmentioned uniform
coefficient topology. All maps are A-linear: a given coefficient of a
formal-series product involves only finitely many coefficient sums.

Exact ordinary t-localization and exactness of the specified Gamma_C
give the native cofiber's full section complex:

\[
\Gamma_C Z_{a,b}
 =\bigl((\mathbb Z_b[[t]]/\mathbb Z[[t]])[1/t]\bigr)[0]
 =\bigl(\mathbb Z_b[[t]][1/t]/C\bigr)[0].
\tag{6}
\]

This is not yet a native identification with a discrete quotient.

**Infinite-rank/nonvanishing consequence.** For every d choose constants
\(\alpha_1,\ldots,\alpha_d\in\mathbb Z_b\) such that
\(1,\alpha_1,\ldots,\alpha_d\) are Q-linearly independent in
\(\mathbb Q\otimes\mathbb Z_b\). Such constants exist: Z_b is torsion
free and uncountable, and every finite Q-span is countable. In a
C-linear relation among their classes in (6), clear a common t-power
and compare each t-coefficient. Each comparison is an integral relation
among 1 and the alpha_i, so every coefficient is zero. Thus (6)
contains C^d for every d, and has infinite rank over Frac(C).

If QZ_ab were zero, compactness of Z_ab and Theory274 Section 2 would
force (6) perfect, contradicting infinite rank. Consequently

\[
\boxed{W_{a,b}\ne0.}
\tag{7}
\]

The argument uses sections only to obstruct finite-cellularity of a
compact, already constructed native object. It never assumes Gamma
conservative.

## 3. A native tower for the entire coprime family

**Theorem 2.** For all the allowed a,b there are equivalences of
underlying native objects

\[
\operatorname{fib}(a-bL:Y\to Y)
 \simeq\operatorname{RHom}_{\mathbb Z}(\mathbb Z[1/b],E)
 \simeq\operatorname{Rlim}(E\xleftarrow b E\xleftarrow b\cdots),
\tag{8}
\]
\[
Z_{a,b}\simeq
 \operatorname{Rlim}(E\xleftarrow b E\xleftarrow b\cdots)[1][1/t].
\tag{9}
\]

The t-localization is outside the derived limit in (9); it is not
commuted through that limit or through an infinite product.

**Native free-resolution proof.** As ordinary abelian groups there is
an exact free resolution

\[
0\to\mathbb Z[z]\xrightarrow{a-bz}\mathbb Z[z]
 \xrightarrow{z\mapsto a/b}\mathbb Z[1/b]\to0.
\tag{10}
\]

For integers r,s with ra+sb=1, the quotient by a-bz has
\(b(rz+s)=1\); hence its universal map from Z[1/b] is inverse to the
displayed augmentation. Injectivity on the left follows because
Z[z] is a domain. Applying the genuine native derived Z-cotensor with
E sends the two countable free sums to the actual product Y. The
transpose of multiplication by a-bz is exactly
\(x\mapsto(ax_n-bx_{n+1})_n\). Its homotopy fiber is therefore the
first object in (8). Alternatively, since
\(\mathbb Z[1/b]=\operatorname{colim}(\mathbb Z\xrightarrow b
\mathbb Z\xrightarrow b\cdots)\), the contravariant cotensor sends
that colimit to the native derived inverse limit in (8). All these
objects are E-local (that subcategory is limit closed). Exact
t-localization then gives (9). With cohomological shift convention,
cofib(f)=fib(f)[1]; the ordinary H^1 of the fiber becomes H^0 in (6).

**Explicit integral comparison, without an implicit section adapter.**
Write P_ab for the two-term free resolution in (10) and P_1b for the
standard one with variable u and differential 1-bu. Chain maps are

\[
\begin{array}{lll}
P_{a,b}\to P_{1,b}:& f(z)\mapsto f(au)&\text{in degree 0},\\
                 & f(z)\mapsto a f(au)&\text{in degree -1},\\
P_{1,b}\to P_{a,b}:& g(u)\mapsto g(rz+s)&\text{in degree 0},\\
                 & g(u)\mapsto r g(rz+s)&\text{in degree -1}.
\end{array}
\tag{11}
\]

The chain identities use
\(a-bau=a(1-bu)\) and
\(1-b(rz+s)=r(a-bz)\).
Both composites have degree-zero substitution
\(v\mapsto v+s d(v)\), where d is the corresponding differential
polynomial, and degree-minus-one action
\(f\mapsto ar f(v+s d(v))\). The integral homotopy on a monomial is

\[
h(v^n)=s\sum_{j=0}^{n-1}(v+s d(v))^{n-1-j}v^j.
\tag{12}
\]

It satisfies \(d h=\mathrm{composite}_0-1\), and the chain identity
and injectivity of d give
\(h d=\mathrm{composite}_{-1}-1\). Every polynomial image is finite.
Dualizing therefore gives actual row-finite integral maps of native
products and actual chain homotopies. They preserve common t-poles,
and prove the claimed equivalence of native recurrence complexes.
The homotopies, not finite coefficient sampling, prove it in all degrees.

In particular all Z_ab with the same b are equivalent as underlying
native objects. Their original L-actions need not agree under these
equivalences. This distinction will be essential in Section 6.

## 4. Native arithmetic completion and composite denominators

Define the actual native completion

\[
\Lambda_b E=\operatorname{Rlim}_{n\ge1}\operatorname{cofib}
(b^n:E\to E).
\]

The tower of triangles \(E\xrightarrow{b^n}E\to E/b^n\) has transition
b on the left, identity in the middle, and reduction on the right.
Limits in a stable category preserve these triangles. Thus (8) yields

\[
Z_{a,b}\simeq
\operatorname{cofib}(E\longrightarrow\Lambda_b E)[1/t].
\tag{13}
\]

This is a genuine completion-cofiber realization, independent of the
ordinary calculation (6). It does not assert E is a discrete ring or
that the native completion is a perfectoid object or geometric tower.

Let S(b) be the finite set of prime divisors of b, with cardinality r.
The ordinary Bezout CRT is an isomorphism of finite coefficient modules

\[
\mathbb Z/b^n\simeq
 \bigoplus_{p\mid b}\mathbb Z/p^{n v_p(b)}.
\]

Tensor this actual coefficient isomorphism with E in its algebraic
native category. The resulting equivalences of E/b^n are compatible
with reduction maps. Finite products commute with inverse limits, and
the subsequences \(n v_p(b)\) are cofinal. Therefore

\[
\Lambda_b E\simeq\prod_{p\mid b}\Lambda_p E
\tag{14}
\]

natively, compatibly with the completion maps from E. Apply the
cofiber-of-composite triangle to
\(E\xrightarrow{\mathrm{diag}}E^r\to\prod_{p\mid b}\Lambda_pE\).
The diagonal has cofiber E^{r-1}; then t-localize and use (13). This
constructs the native triangle

\[
R^{r-1}\longrightarrow Z_{a,b}
 \longrightarrow\bigoplus_{p\mid b} Z_{1,p}
 \longrightarrow R^{r-1}[1].
\tag{15}
\]

Since Q kills finite R-cells, it gives the actual equivalence

\[
\boxed{W_{a,b}\simeq\bigoplus_{p\mid b}W_{1,p}}
\quad\text{as underlying objects of K}.
\tag{16}
\]

For b=p^e, equation (13) and cofinality already give
\(Z_{a,p^e}\simeq Z_{1,p}\) in N. Equal prime support thus suffices
for equivalence of the underlying W's; no converse or nonisomorphism
classification for different prime supports is claimed.

**CRT hostile.** Ordinary CRT alone would not prove (15). Even at the
ordinary level it is generally false to drop the diagonal extension:

\[
0\to C^{r-1}\to
(\mathbb Z_b[[t]]/A)[1/t]\to
\bigoplus_{p\mid b}(\mathbb Z_p[[t]]/A)[1/t]\to0.
\tag{17}
\]

Before localization its kernel is A^r/diagonal A, not zero. Equations
(14)–(15) supply the missing native construction. Neither (15) nor (16)
is generally equivariant for the original recurrence shift actions.

## 5. Native prime reductions make the invisible cofiber rational

Write X/ell for the actual derived cofiber of multiplication by a prime
ell on a native object X. Finite colimits commute with products in a
stable category: a finite colimit is a finite limit, and products
preserve limits. Consequently

\[
Y/\ell\simeq\prod_{n\ge0}(E/\ell),\qquad
G/\ell\simeq(Y/\ell)[1/t].
\tag{18}
\]

Because S is algebraic, these reductions carry the genuine ordinary
F_ell-coefficient action; there is no spectral Moore-object ambiguity.
Reducing the actual operator in (1) gives two exhaustive cases:

* If ell divides b, then a is a unit modulo ell and a-bL is that scalar
  equivalence. Hence \(Z_{a,b}/\ell=0\).
* If ell does not divide b, solve
  \(x_{n+1}=b^{-1}(a x_n-y_n)\) over F_ell. Every coordinate is a
  finite scalar combination of the initial coordinate and forcing.
  These are actual product maps and give the native splitting
  \(\operatorname{fib}(a-bL:Y/\ell\to Y/\ell)\simeq E/\ell\).
  Exact t-localization gives
  \(Z_{a,b}/\ell\simeq(R/\ell)[1]\).

Both assertions are native, and together yield

\[
Z_{a,b}/\ell\simeq
\begin{cases}0&\ell\mid b,\\(R/\ell)[1]&\ell\nmid b.\end{cases}
\tag{19}
\]

Since Q is exact and kills R/ell, equation (19) proves
\(W_{a,b}/\ell=0\) for every prime ell. Thus every positive integer
is an equivalence on W_ab. The unit into its ordinary rationalization
is an equivalence, so

\[
\boxed{0\ne W_{a,b}\simeq W_{a,b}\otimes_{\mathbb Z}\mathbb Q.}
\tag{20}
\]

This proves genuine native rationality, not only rationality of sections
(all of which are zero). It is consistent with H not being rational.
The cofiber of a-bL has removed the prime obstructions only after Q.

In fact Z_ab already inverts b: either use (19) for all primes dividing
b, or the Z[1/b]-action in (8). It is not rational in general: if
ell does not divide b, \(R/\ell\ne0\) since its section complex is
\(\mathbb F_\ell((t))[0]\). Equation (19) retains that nonzero
arithmetic part. The ordinary quotient (6) has ell-torsion for these
primes (the class of 1/ell); its derived reduction correctly places
that torsion in cohomological degree -1, matching (R/ell)[1].

The resulting ordinary central scalar ring on W_ab is

\[
C_{\mathbb Q}=C\otimes_{\mathbb Z}\mathbb Q,
\]

not \(\mathbb Q[[t]][1/t]\). Elements of C_Q have one common integer
denominator across all their coefficients, as well as a finite lower
t-degree bound. The series \(\sum_{n\ge0}2^{-n}t^n\) belongs to
Q[[t]] but has no common integer denominator and is not in C_Q.
No enlarged formal-series coefficient action or fraction-field action
is inferred from (20).

## 6. Slope separation is equivariant, not underlying orthogonality

The source Z[1/b] of the cotensor in (8) has the Z[z]-action
z=a/b from the augmentation in (10). Its induced native action on
the fiber, and hence on Z_ab, is exactly the action induced by the
original coordinate shift L. This follows already on the resolution:
precomposition by multiplication by z is the left shift on each
product. Thus Z_ab is C[1/b]-linear and

\[
L|_{Z_{a,b}}=(a/b)\,\mathrm{id},\qquad
L|_{W_{a,b}}=(a/b)\,\mathrm{id}.
\tag{21}
\]

The statement includes the coherent polynomial action supplied by that
resolution, not just an arbitrarily chosen cofiber homotopy. The same
conclusion can be expressed using the derived tensor by the regular
quotient C[z]/(a-bz)=C[1/b] on the recurrence cofiber.

For distinct reduced rational slopes a/b and c/d, a shift-equivariant
map f between any shifts of W_ab and W_cd would satisfy

\[
(a/b-c/d)f=0.
\tag{22}
\]

The nonzero rational scalar on the left is an equivalence by (20), so
f=0. More intrinsically, multiplication by z on the mapping spectrum
of coherent C[z]-modules agrees using its source or its target action;
their difference is the invertible scalar in (22). Hence the whole
equivariant mapping spectrum is zero. This proves no equivariant maps
in any degree, not merely the vanishing of one chosen map.

It would be false to delete "equivariant." For instance
\(Z_{1,2}\simeq Z_{3,2}\) and \(W_{1,2}\simeq W_{3,2}\ne0\) as
underlying native objects by (8)–(9), whereas their L-slopes are 1/2
and 3/2. Those native equivalences cannot intertwine L. Likewise
W_1,6 decomposes into W_1,2 plus W_1,3 by (16), but not with those
three original L-actions. Both descriptions are retained rather than
silently identifying a prime-support decomposition with an equivariant
one.

## 7. Hostiles, exact companions, and residuals

Coprimality is essential. For a=2,b=4, reduction modulo 2 is the zero
operator on G/2. Its cofiber is G/2 plus (G/2)[1], whose Q-image is
nonzero because H/2 is nonzero by the inherited scalar-2 hostile.
Thus the rationality conclusion fails outside the supplied family.
For b=1 the recurrence is unit-leading and its cofiber is R[1], killed
by Q; b>=2 is essential to (7). For a=0 with b>=2 the coprimality
condition fails. Nonunit a such as 5 in the pair (5,6) is permitted:
formula (5) uses genuine integral divisibility, and (10) supplies its
tower without requiring a^{-1} on E.

Changing a coefficient to include t can change the answer: 1-2tL
is already invertible on G by Theory275, unlike 1-2L. The family here
has integer coefficients. Replacing G by product_N R, or exchanging
t-localization with any of the new inverse limits, is not part of any
proof. Finite-prefix solvability alone never certifies an all-index
native limit or the infinite-rank conclusion.

`apoly/theory276_solid.py` and its 15 tests check 334 exact finite
integer/rational polynomial identities: signed Bezout, the two chain
maps and both chain homotopies in (11)–(12), integral recurrence and
telescoping, finite b-adic residues, both prime-reduction branches,
finite CRT idempotents, and the nonzero rational slope multiplier.
Inputs reject noncoprime coefficients, bad prime labels, approximate
numbers, failed divisibility and missing precision. These checks do
not execute S, solve arbitrary formal series, prove infinite rank,
decide native equivalence, or constitute Lean verification.

The principal advance is a nonzero family of compact-in-K rational
invisible objects, constructed by actual arithmetic towers and completion
cofibers. The underlying prime-support decompositions coexist with
strictly separated equivariant slope actions. Remaining debt includes
classification for noncoprime/higher-degree and t-dependent coefficients,
whether distinct prime-support sums have additional underlying
equivalences, and any specified geometric/perfectoid native realization.
No standing global benchmark, descent obligation or ComparisonNerve is
discharged; inherited E-product exchange is unchanged. Main owns the
fresh benchmark, source, trajectory lanes, independent review and
authoritative publication.
