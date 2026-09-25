# Theory265 — completed solid receiver and two noncommuting localizations

Construction-lane baseline: `1bbe7a5a9f235593af666d335a37d8cd8a33eabe`.
This is an advisory receiver-local proof packet, not an atlas promotion.
`automatic_promotions = 0`. The main campaign owns publication/adjudication.
The predecessor is Theory264 transport, especially Section 8 and its v2
receipt. No predecessor evidence is changed or silently reinterpreted.

## 1. Exact source and scope

The complete `general_solid.tex` of Brav–Konovalov,
*Beilinson–Parshin adeles via solid algebraic geometry*,
arXiv:2403.08472v3, was read from the read-only mirror
`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex`.
Its SHA256 is
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
Lines 15–34 supply the finite-type base, colimit-preserving fully faithful
symmetric monoidal discrete embedding, compact solid products of the unit,
and their tensor formula. Lines 117–125 give `lem-tensor-vs-prods` for a
compact coefficient and uniformly bounded-above factors. Lines 137–138
state exactness of products and filtered colimits. Those foundations are
imported, not re-proved by the native checker. The source expressly denies
general product preservation by the discrete embedding (25–26).

Fix throughout

\[
 B=\mathbb Z[t,(1+t)^{-1}],\quad
 \mathcal S=\operatorname{Mod}_{B_\bullet},\quad
 P=\prod_{i\geq0}^{\mathcal S}B.
\]

Thus B is static and finite type over Z, and P and B are compact in the
**solid** category. Every product/limit below carries its receiver. All
tensor products in S are derived solid tensor products. Write
\(\iota:D(B)\hookrightarrow\mathcal S\), and define the B-linear global
sections functor

\[
 \Gamma_B(X)=\operatorname{RHom}_{\mathcal S}(B,X)\in D(B).
\]

Here external derived Hom has its B-action; it is not the solid internal
Hom object. It preserves limits and finite exact constructions because it
is representable. It preserves filtered colimits because B is compact.
Full faithfulness gives \(\Gamma_B\iota(M)\simeq M\).
We do not assume that Gamma is conservative or product-preserving iota.

## 2. Actual completion objects and their global sections

For \(k=\mathbb Z,\mathbb Z[1/p],\mathbb Q\), with p a fixed prime, put

\[
 B_{k,n}=k[t]/(t^n),\quad n\geq1,\qquad
 E_k=\lim_{n}^{\mathcal S}\iota(B_{k,n}).                 \tag{1}
\]

The B-action uses the explicit inverse
\((1+t)^{-1}=\sum_{j=0}^{n-1}(-t)^j\) modulo \(t^n\). In particular
\(B/t^nB\cong B_{\mathbb Z,n}\), not merely a bijection of underlying sets.
There are canonical equivalences in the **ordinary derived receiver**

\[
 \Gamma_B(E_k)\simeq k[[t]][0],\qquad
 \Gamma_B\left(\prod_i^{\mathcal S}E_k^{r_i}\right)
 \simeq\prod_i k[[t]]^{r_i}[0]                         \tag{2}
\]

for finite nonnegative ranks r_i. Proof: commute representable Gamma with
the two limits and use full faithfulness. The ordinary quotient tower is
surjective. Its derived limit is concentrated in degree zero: in the
standard fiber of 1−shift on ordinary products, solve
\(x_n-f_nx_{n+1}=y_n\) recursively by surjectivity. The kernel is exactly
the compatible coefficients of a formal series. Ordinary module products
are exact, so the same statement holds for products and finite ranks.

Equation (2) identifies underlying ordinary objects/global sections, not
\(E_k\) with \(\iota(k[[t]])\). Nor is it an assertion that the solid
topology equals a topology reconstructed from points. The right hand
product, **equipped explicitly** with \(F^a=t^a\prod_i k[[t]]^{r_i}\), is
the uniform t-adic complete receiver: its quotient is
\(\prod_i B_{k,a}^{r_i}\), and commuting ordinary limits gives its
completion back. This is not the finite-prefix or product-of-topologies
filtration, where only finitely many coordinates are constrained.

There is an additional integral object-level comparison:

\[
 P\otimes E_{\mathbb Z}
 \simeq\lim_n^{\mathcal S}\prod_i^{\mathcal S}\iota(B_{\mathbb Z,n})
 \simeq\prod_i^{\mathcal S}E_{\mathbb Z}.                \tag{3}
\]

Indeed, a sequential limit is a fiber of 1−shift on a product. The pinned
source lemma and exactness of tensor imply that a compact coefficient
commutes with this limit when the tower is uniformly bounded above.
Apply this with compact P and the degree-zero quotients. At each finite
level \(B/t^n\) is the cofiber of \(t^n:B\to B\); exactness of products
identifies \(P\otimes\iota(B/t^n)\) with the solid product of these
quotients. Finally limits commute with limits. This proves (3), without
exchanging iota with any infinite product.

## 3. The full specified Theory264 fixture is realized

Use the exact B-matrices of Theory264 Section 8, not arbitrary
Q[[t]]-matrices. In particular, with \(a=1+t,b=1+2t\),

\[
 D=ad_c+b,iep,\quad I=i,\quad P_0=p_0,\quad
 Q=be,\quad K=a^{-1}h.                                \tag{4}
\]

Here P_0,p_0 are contraction projections, distinct from the solid product P.
Replace every finite free rank-r term by \(E_k^r\), and form the actual
countable solid products. The scalar a is already invertible by the
B-action on these objects. Matrix entries and the shift are actual maps;
there is no need to postulate convergence of a Neumann series in S.
The finite algebraic identities over B induce their specified maps and
homotopies in S. They include the corrected Roos homotopy with
\(-KFK\), all shear, inclusion/projection and supplied triangle maps,
the two degree −2 triangle compatibility fillers, horizontal interchange,
and binary/triple transfer fillers. This transports only the supplied
bounded coherence, not a full A-infinity or arbitrary diagram theorem.

One precise implementation of the statement is to reduce the **whole
specified diagram**, including its homotopies, modulo t^n; take its limit
in S; then form the indicated product and finite fiber diagrams. These
functors carry the supplied coherences, rather than reconstructing them
from equalities only in the homotopy category. Finite free terms identify
with finite sums of E_k; limit and product commute. Equivalently, apply
the B-linear exact functor \(-\otimes E_k\) to the finite free stage
diagram before forming the countable product.

Gamma carries this diagram to the ordinary complete receiver of (2),
with exactly the original coefficient matrices and countable shift.
Finite fibers commute with Gamma. For k=Q this is an explicit global-
sections realization of the **stationary Theory264 Q[[t]] fixture**,
not merely its finite jets. Uniqueness of the inverse of 1+t gives the
same formal coefficient expansions as the original filtered transfer.
In particular the following nonzero maps survive, with their shifts:

\[
 \alpha(u)=\frac{2b^2}{a}y\;z^2,\quad
 \alpha(v)=au\;z^2,\quad
 \beta(u)=6bx\;z^3,
\]
\[
 KRI(v)=a^{-1}a_0\;z,\qquad
 P_0RK(f)=a^{-1}x\;z.                                  \tag{5}
\]

Their nonzero boundaries are unchanged. The inverse has coefficients
\((-1)^j\) for all j, not a precision-dependent replacement. The new
checker independently tests the inverse recurrence and selected inherited
witness coefficients; the all-order argument is the algebraic B-identity
and (1)–(2), not inference from those tests.

This closes the stationary **global-sections realization** obligation.
It does not identify the original discrete completed complex inside S,
prove arbitrary nonstationary finite-type algebraization, or identify a
completed receiver with unguarded scalar extension of a solid product.

## 4. Sharp hostile: localization, completion, and product differ

Let \(L=\iota(B[1/p])=\operatorname{colim}(B\xrightarrow pB
\xrightarrow pB\to\cdots)\), and abbreviate
\(E_p=E_{\mathbb Z[1/p]}\). There are canonical comparison maps

\[
 X=L\otimes P\otimes E_{\mathbb Z}
 \longrightarrow Y=P\otimes E_p
 \longrightarrow Z=\prod_i^{\mathcal S}E_p.             \tag{6}
\]

The first comes from localization versus limit; the second uses the
coordinate projections \(P\to B\). Both fail to be equivalences.
Here is a sharper exact description than a failure flag. Express a
section of Z as an array \(a_{i,j}\in\mathbb Z[1/p]\), where i is the
product coordinate and j is the t-degree. Gamma of (6) is a chain of
inclusions whose images are:

| Carrier | Exact denominator condition on its sections |
| --- | --- |
| X | One exponent e clears \(p\)-denominators of every \(a_{i,j}\). |
| Y | For every j, some e_j clears denominators of every \(a_{i,j}\) with that j. |
| Z | No uniform denominator condition across i or j. |

**Proof for X.** By (3), Gamma of \(P\otimes E_\mathbb Z\) is
\(\prod_i\mathbb Z[[t]]\). Tensor by L is the filtered colimit of
multiplication by p. Compactness of the unit permits Gamma to commute
with that colimit. Thus
\(\Gamma(X)=(\prod_i\mathbb Z[[t]])[1/p]\), exactly the first condition.

**Proof for Y.** The source compact/right-bounded theorem gives

\[
 P\otimes E_p\simeq
 \lim_n^{\mathcal S}(P\otimes\iota(B_{\mathbb Z,n}[1/p])).
\]

At each level use the filtered-colimit localization and compactness of
the unit, together with the finite-level integral proof of (3), to obtain

\[
 \Gamma(P\otimes\iota(B_{\mathbb Z,n}[1/p]))
  =(\prod_i B_{\mathbb Z,n})[1/p].
\]

The transition maps on these ordinary modules are surjective: a common
denominator and all coefficient arrays lift by adding zero coefficients.
Their derived inverse limit is ordinary. Its image is the arrays with a
denominator bound uniform across i at each finite t-precision. This is
equivalent to the middle condition, by taking the maximum of finitely
many e_j. Naturality shows that both maps of (6) are the displayed
inclusions on Gamma. Equation (2) proves the last row.

**Explicit witnesses.** The section
\(x_i(t)=\sum_{j\geq0}p^{-j}t^j\), identical for every i, belongs to Y
but not X. The section \(y_i(t)=p^{-i}\), constant in t, belongs to Z but
not Y. For any proposed bound e, coefficient j=e+1 of x, or coordinate
i=e+1 of y, refutes it. Thus no finite-prefix observation can certify the
incorrect exchange: every finite rectangular slice has a common
denominator, while the infinite-array bounds fail with these explicit
falsifiers. Failure after Gamma already proves that the solid maps are
not equivalences; conservativity of Gamma is unnecessary.

Even without the product coordinate,

\[
 L\otimes E_\mathbb Z\longrightarrow E_p
\]

fails: its sections are \(\mathbb Z[[t]][1/p]\to
\mathbb Z[1/p][[t]]\), separated by x. Likewise
\(L\otimes P\to\prod_iL\) fails on sections
\((\prod_iB)[1/p]\to\prod_iB[1/p]\), separated by y. In particular L
is not compact in S, although the ordinary algebra B[1/p] is itself
finite type over Z. The two notions must not be confused. The source
compact-tensor lemma is fully respected; dropping its compactness guard
is exactly what the hostile detects.

For k=Q the original completed target is the **solid product**
\(\prod_i E_\mathbb Q\), followed by Gamma. It must not be replaced by
\(P\otimes E_\mathbb Q\), or by rationalizing (3). The analogous
denominator conditions use arbitrary common positive integer
denominators, rather than only p-powers; the same p-power witnesses
separate the three models.

## 5. Authority, native checks, and reopening conditions

The comparison and both strict denominator separations are receiver-local
proofs using pinned solid foundations. They are not literal statements
quoted from the source. Native tests check quotient inverse recurrence,
compatible all-integer coefficient expansions of the inherited nonzero
coherence witnesses, exact algebraic denominator-family classifiers and
falsifying coordinates. The classifier is only for the explicitly typed
family \(a_{i,j}=p^{-(c+r i+s j)}\), not an algorithm deciding membership
of arbitrary infinite arrays. No solid category is simulated by a finite
array; finite tests are supplemental, not the source of infinite claims.

No Lean proof, perfectoid comparison, unbounded tensor-limit theorem,
strict product-preserving scalar extension, iota/completion equivalence,
or arbitrary completed-solid enhancement is asserted. Prior v1/v2 false
flags remain accurate for their respective old meanings and are not
rewritten. The new positive authority is named
`stationary_completed_global_sections_realization`; it is strictly weaker
than `discrete_completion_solid_object_identified` (still false).

Next useful questions are an intrinsic characterization of the solid
completion objects (beyond their global sections), and coefficient-
controlled nonstationary input admitting one finite-type B-model. An
arbitrary rationalized product comparison is not open in the form of
(6): it is explicitly false, and reopens only after changing the receiver
or adding precisely stated denominator/compactness guards.
