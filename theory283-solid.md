# Theory283 — canonical native commutator lifts and unit-normalizer rigidity

Advisory receiver-local proof at baseline
`1fd7628b9eb45ddcae11f29fe488acfa0f285779`. Main integration alone admits
claims; `automatic_promotions=0`. The receiver remains the actual W and
the boundary remains the one obtained from its actual cellular counit.
No ordinary vector space is substituted for W.

## 1. Inherited receiver and exact interface

Retain all objects, shifts, actions, and guards of Theory282. Write

\[
L=\operatorname{Frac}(\mathbb Z_2[[t]][1/t]),\quad H=\mathbb Q_2((t)),
\quad P=H/L\ne0.
\]

There are two applications of every theorem below:

* \(k=K_0=\operatorname{Frac}(\mathbb Z[[t]][1/t])\),
  \(E=\operatorname{End}_{\mathcal K}(W)\).
* \(k=K_1=K_0(\omega)\), \(\omega^2-\omega+4=0\),
  \(E=H^0\operatorname{RHom}_{\mathcal K_{\mathbb F}}(W,W)\),
  for the actual supplied quadratic coefficient field.

Theory282 proves that the actual mapping complex is discrete, that k is
central in E, and gives the actual exact L-bimodule sequence

\[
0\longrightarrow L\longrightarrow E\xrightarrow{\partial}
Q:=P\otimes_k L\longrightarrow0. \tag{1}
\]

Products in E mean composition, with the left factor acting last. The
actions on Q, deliberately in the inherited order, are

\[
a\,(p\otimes b)\,c=(cp)\otimes(ab). \tag{2}
\]

Thus the first factor records source precomposition, the second target
postcomposition. Fix a constant \(\tau\in\mathbb Z_2\) transcendental over
Q. The inherited coefficient-row argument makes it transcendental over
K0, hence also over its finite algebraic extension K1. None of the
following arguments need an H-action on W.

The exact-source file
`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex` was read
completely and read-only after the fresh blind packet was released.
SHA256 is
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
The pinned interface is still fully faithful contravariant native duality
on bounded complexes of projectives of unrestricted rank, with compact
image. Theory282 explicitly verifies that interface on Tt and M and uses
the actual counit to obtain (1). This campaign adds no new duality or
completion theorem. Its new arguments start from the admitted (1), not
from an unverified formal model for the native category.

## 2. The canonical commutator construction

For \(a\in L\), define the L-bimodule operator

\[
\delta_a(p\otimes b)=ap\otimes b-p\otimes ab.
\]

For \(q\in Q\), choose any actual native lift \(f\in E\) with
\(\partial f=q\), and put

\[
\boxed{s_a(q)=[f,a]=fa-af.}\tag{3}
\]

This is an actual, canonical degree-zero native map once a and q have been
specified. Any two lifts differ by an element of L, which commutes with a,
so (3) is independent of the lift. It is additive and L-bilinear, and

\[
\boxed{\partial s_a(q)=\delta_a q.}\tag{4}
\]

Equation (4) is not \(\partial s_a=1\). The map s_a is a canonical
commutator lift of a scalar difference, not an unrestricted section.

Here are exact composition identities, all holding for the actual native
endomorphisms, with no choice of representatives remaining:

\[
\begin{split}
s_{a+b}(q)&=s_a(q)+s_b(q),\
s_{ab}(q)&=s_a(q)b+a s_b(q),\
s_{a^{-1}}(q)&=-a^{-1}s_a(q)a^{-1}\quad(a\ne0),\
s_c(q)&=0\quad(c\in k),\
[s_a(q),b]&=s_a(\delta_bq)=s_b(\delta_aq)=[s_b(q),a].
\end{split}\tag{5}
\]

The first four statements follow by expanding commutators. For the last,
\([f,b]\) is a lift of \(\delta_bq\), and
\([[f,b],a]=[[f,a],b]\) because a and b commute. L-bilinearity supplies
all outer scalar covariance, including inverses.

In particular, for every n>=1,

\[
s_{\tau^n}(q)=\sum_{j=0}^{n-1}\tau^j s_\tau(q)\tau^{n-1-j}.\tag{6}
\]

For a rational function r in k(z), the corresponding formula is
\(s_{r(\tau)}=D_r(\tau_{source},\tau_{target})s_\tau\), where
\(D_r(x,y)=(r(x)-r(y))/(x-y)\). Denominators act invertibly in their
respective L-factors; (5) proves the formula without dividing by
\(\delta_\tau\). The latter division is not available globally.

For an explicit nonzero native input take
\(h(t)=\sum_{n\ge0}2^{-n^2}t^n\), which Theory282 proves is outside L,
and \(q=\bar h\otimes1\). Section 4 proves that
\(s_\tau(q)\) is nonzero and nonscalar. This improves the inherited
nonempty fiber of nonscalar maps to a canonical actual nonscalar map,
relative to the specified \(\tau,h\) and actual counit boundary. There
is no numerically sampled or uniquely preferred transcendental tau.

## 3. All scalar-difference directions have one canonical partial section

The underlying exact sequence (1) does admit L-bimodule sections, but this
does not assert an algebra section. Set \(A=L\otimes_k L\), acting by
the source and target factors. Choose an ordinary L-basis of P. Then
Q is a direct sum of copies of A, hence is projective as an A-module.
Therefore (1), as an actual sequence of ordinary mapping bimodules,
has an A-linear section \(\sigma:Q\to E\). This choice constructs native
maps in E; it does not replace the native receiver.

Define the canonical multiplication map and its kernel

\[
\mu:Q\to P,\qquad p\otimes b\mapsto bp,\qquad J=\ker\mu.\tag{7}
\]

The kernel of \(A\to L\) is generated by
\(a\otimes1-1\otimes a\), a in L. Consequently
\(J=\sum_{a\in L}\delta_aQ\). One can see this directly: modulo these
relations every tensor p tensor b equals bp tensor1, so the resulting
quotient is exactly P, with inverse p mapping to p tensor1.

For any bimodule section sigma,

\[
s_a(q)=[\sigma(q),a]=\sigma(\delta_aq).\tag{8}
\]

Every difference between two bimodule sections is an A-linear map Q->L
and therefore vanishes on J. Thus their restrictions to J agree.
Let \([E,L]_{\mathrm{lin}}\) denote the k-linear span of scalar
commutators; it is also an L-bimodule by scalar commutativity. Equation
(8) proves the canonical isomorphism

\[
\boxed{\partial:[E,L]_{\mathrm{lin}}\xrightarrow{\sim}J,
\qquad j=(\partial|_{[E,L]_{\mathrm{lin}}})^{-1}.}\tag{9}
\]

Concretely, if \(v=\sum_i\delta_{a_i}q_i\), then
\(j(v)=\sum_i[f_i,a_i]\), for any lifts fi. Equation (8) proves
independence both from lifts and from the expression for v. It also proves
\(L\cap[E,L]_{\mathrm{lin}}=0\). All bimodule sections agree on J;
the freedom in a section is exactly

\[
\operatorname{Hom}_{A}(Q,L)\cong\operatorname{Hom}_{L}(P,L),\quad
\phi(p\otimes b)=b\phi(p).\tag{10}
\]

This space is nonzero because P is nonzero. Hence a chosen abstract
bimodule splitting is not itself distinguished by the bimodule data.
Equation (9), in contrast, is canonical and entirely native. The quotient
\(E/[E,L]_{\mathrm{lin}}\) has an exact sequence of symmetric
L-bimodules \(0\to L\to E/[E,L]_{\mathrm{lin}}\to P\to0\).
These are module quotients, not asserted quotient algebras.

## 4. Polynomial torsion-freeness and the exact tau remainder

**Lemma.** If tau is transcendental over k and P is any L-vector space,
then every nonzero polynomial \(F(x)\in L[x]\), acting on
\(P\otimes_k L\) by source tau for x and target scalars for its
coefficients, is injective.

**Proof.** Reduce by an L-basis of P to \(L\otimes_k L\). Write the
target factor first for this proof. Multiplication by the nonzero F(x)
on the domain \(L[x]\) is injective. It is k[x]-linear. The source L is
flat over k[x]: the injection x->tau factors through the field k(tau),
and L is a vector space over that field. Tensoring the injection over
k[x] with source L proves the assertion. Direct sums restore general P.
This is a proof over fields; finite polynomial tests are only companions.

Apply the lemma to F(x)=x-tau. Then delta_tau is injective. Equations
(3)-(4) therefore prove that s_tau is injective and every nonzero output
is nonscalar. Iterated scalar commutators remain nonzero on nonzero q.
Balancing source and target tau identifies the exact cokernel:

\[
Q/\delta_\tau Q\cong P\otimes_{k[\tau]}L
\cong P\otimes_{k(\tau)}L\ne0.\tag{11}
\]

The second isomorphism holds because each nonzero polynomial in tau acts
invertibly on both factors. Nonvanishing follows from faithful extension
of scalars for vector spaces and P nonzero. Thus

\[
\boxed{E/(L\oplus s_\tau Q)\cong P\otimes_{k(\tau)}L.}\tag{12}
\]

This exact obstruction explains why canonical commutator inversion cannot
recover every nonscalar from a single tau. It does not rule out additional
native structure selecting some other global section.

## 5. Actual multiplication and unit restrictions

Let \(R_\tau(f)=f\tau\) and \(\operatorname{ad}_\tau(f)=[f,\tau]\).
Both are left-L-linear. The lemma implies that E/L has no nonzero torsion
for any nonzero polynomial over L in either operator: the latter acts
as source tau minus target tau, an invertible change of polynomial
variable. Consequently:

1. Every finite-dimensional left-L-subspace of E stable under R_tau,
   or under ad_tau, lies in L. Pass to its image in Q and apply the
   characteristic polynomial of the restricted operator. The same
   statement with right and left interchanged also holds.
2. Every intermediate subalgebra \(L\subseteq B\subseteq E\) which is
   finite-dimensional over L on either side equals L. It is stable under
   the needed multiplication by tau. This does not classify arbitrary
   infinite-dimensional intermediate algebras or the algebra generated
   by a single nonscalar without L.
3. There is no nonzero scalar commutator with tau: \([f,\tau]\in L\)
   implies f in L and hence \([f,\tau]=0\). In particular no Weyl
   relation \([f,\tau]=1\) occurs, and no nonscalar has a finite
   ad_tau orbit over L.
4. If a,b in L, b is transcendental over k, and \(fb=af\), then
   \((b_{source}-a_{target})\partial f=0\), so f lies in L. Thus either
   f=0 or a=b. In particular, an actual unit u satisfying
   \(u\tau u^{-1}\in L\) belongs to \(L^\times\), and its conjugate
   is exactly tau. Hence

   \[
   \boxed{N_{E^\times}(L)=L^\times.}\tag{13}
   \]

Equation (13) is a unit-normalizer theorem, not a classification of all
units. Nonscalar units, if they exist, must take tau outside L. None of
these arguments compute the product of two independent nonscalar maps.

## 6. Matched hostile algebras: why full nonscalar products remain open

The following are ordinary algebra controls, emphatically not models
asserted for W. They show a genuine logical limitation of interface (1).
They can be constructed on the very same abstract L, k, P and Q.
Choose a k-linear functional \(\psi:P\to k\) and \(p_0\in P\) with
\(\psi(p_0)=1\). Existence uses only P nonzero. On \(L\oplus Q\), use
the same outer scalar actions (2) and the same scalar multiplication.
There are two associative products on the Q ideal:

\[
q q'=0 \quad\text{(square-zero control)},\tag{14}
\]

or, on pure tensors,

\[
(p\otimes a)(q\otimes b)=q\otimes a\psi(bp)
\quad\text{(rank-one control)}.\tag{15}
\]

Formula (15) is k-balanced, compatible with both scalar actions, and
associative: the two bracketings of three pure tensors each produce
\(r\otimes a\psi(bp)\psi(cq)\). Both controls therefore satisfy
the same split L-bimodule extension (1), the same canonical commutator
construction, and the same centralizer, center, and normalizer conclusions.
In (14), \(e=p_0\otimes1\) has square zero; in (15), it is a nonzero
idempotent. Hence 1-e is a unit in the first control and a nonunit in
the second. Bimodule data alone cannot select native units or products.

The ambiguity reaches the canonical commutator family itself. For a
transparent specialization take k=Q, L=Q(z), P=L, tau=z, and let psi be
the constant Laurent coefficient at z=0. This functional is defined on
every rational function, regardless of poles. For
\(q=z^{-1}\otimes1\), put

\[
n=s_z(q)=1\otimes1-z^{-1}\otimes z.
\]

In (14), n^2=0. In (15), with
\(e=1\otimes1\), \(f=z^{-1}\otimes z\), one has
e^2=e, f^2=f, ef=fe=0, so n=e-f, n^2=e+f, and n^3=n.
The element 1-n is a unit in (14) and annihilates nonzero e in (15).
Moreover \(\mu(n)=0\) while \(\mu(n^2)=2\ne0\) in (15).
Thus the canonical scalar-commutator bimodule is not forced to be a
subalgebra or ideal, and even canonical nonscalar products are not
determined by (1). These algebra controls do not falsify any extra
native relation; they identify exactly what the inherited interface
does and does not imply.

## 7. Attempts, verification, and successor obligations

The initial attempt sought a full native multiplication through the
two-object dg category on R and V followed by the actual quotient killing
R. The ordinary mapping complexes alone do not supply its compositions
and higher coherences; no justified Toda-bracket calculation was obtained.
That route remains open, not a bounded impossibility theorem. A proposed
square-zero multiplication was rejected as an inference: (14) and (15)
show that the known data support incompatible products. Projectivity
repairs the more modest bimodule-splitting question but never repairs
the algebra-splitting inference.

The positive replacement is the canonical native partial section (9),
its explicit nonscalar commutator family, the exact identities (5)-(6),
and the rigidity theorem (13). The canonical construction was suggested
by root after the initial internal attack; the all-difference extension
uses the independent projectivity observation. The initial design and
addendum were both frozen before companion execution.

The exact companions test polynomial nonzerodivisor matrices in degree
boxes 0..5, divided differences 1..8, commuting-scalar Jacobi powers 1..5,
associativity of both hostile products on Laurent basis exponents -1..1,
and the explicit incompatible canonical products and units. All are one
mathematical family with computational authority only. They do not test
the infinite native category, produce numerical tau, certify source
duality, or replace the written proof. No old experiment was replayed.

Remaining native obligations are full multiplication (including any
extra counit/Toda data), products of independent canonical nonscalars,
existence and structure of nonscalar units, and geometric realization.
No H action or perfectoid geometry is claimed. Main owns independent
review, the fresh halo/corpus/trajectory lanes, authoritative publication,
and any atlas or grammar promotion.
