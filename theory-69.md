# Theory 69 — coefficiented monodromy, descent, and residual extensions

Status: promoted scoped theory. Date: 2026-09-04.

## 1. The theorem packet

The campaign supports a typed coefficiented-descent packet

\[
\mathfrak M(K)=
(K,\mathcal L,\operatorname{Path},c,\operatorname{Gauge},
\operatorname{Obs},R,\mathcal F,\Gamma),
\tag{69.1}
\]

where `K` is the native complex and parent data, `L` is a local coefficient
system, `Path` retains histories, `c` is a cocycle or holonomy, `Gauge`
changes local presentations, `Obs` is a possibly lossy observer, `R` is its
typed residual fibre, `F` is the family of genuine higher fillers, and
`Gamma` contains domain, source, and completion guards.

The lineages do not become one object.  Their common theorem is about how
meaning moves through this packet.

## 2. Coefficiented descent theorem

Let a rewrite complex have group-valued edge transport and let its declared
higher cells generate the relations between paths with common endpoints.
Then

\[
\boxed{\text{the path fold descends}
\iff\text{ every generating higher boundary has trivial holonomy}.}
\tag{69.2}
\]

For additive coefficients, holonomy is an oriented sum.  For nonabelian
coefficients it is an ordered product.  A vertex gauge telescopes along an
open path and conjugates a based loop residual, so flatness is invariant.
The generating hypothesis is essential: an unfilled circle has no local
2-cell failure but can carry nonzero holonomy.

For a coefficient observer \(\phi:G\to H\), native flatness implies observed
flatness.  Reflection on a declared residual family \(\mathcal R\) holds
exactly when

\[
\ker\phi\cap\mathcal R=\{1\}.
\tag{69.3}
\]

Thus every information-losing map should expose a kernel receipt rather than
silently becoming an equivalence.

## 3. Local logarithms produce the first exact coefficient

For a local logarithm section \(\ell\),

\[
c_\ell(a,b)=\frac{\ell(a)+\ell(b)-\ell(ab)}{2\pi i}\in\mathbb Z
\tag{69.4}
\]

satisfies the normalized symmetric two-cocycle law.  Replacing
\(\ell\) by \(\ell+2\pi i q\) changes `c` by the coboundary of `q`.
On overlaps, deck transitions and operation carries occupy different axes and
obey

\[
d_{\check C}c=d_{\rm op}t.
\tag{69.5}
\]

This is a bicomplex compatibility, not an identification of Čech and
operation cochains.  All statements remain local to admitted nonzero charts.

## 4. EML fold becomes branch- and jet-aware

The EML cell \(E(x,y)=e^x-\log y\) has asymmetric ports.  Exponentiation
kills integral deck shifts; translating the logarithmic input generally
requires a fresh lift.  A shared EML DAG therefore folds only as a product
packet.  Ordinary derivatives sum over paths, Hessians sum over ordered path
pairs, and branch events are classified by their first consumer as direct,
annihilated, or relift-required.  This preserves sharing without pretending
that jets reflect sheets.

For the nth-root macro,

\[
x^{1/n}_{(k)}=\exp\frac{\operatorname{Log}x+2\pi i k}{n},
\tag{69.6}
\]

analytic continuation agrees exactly with Kummer monodromy after
\(\mathbb Z\to\mathbb Z/n\); its kernel is \(n\mathbb Z\).

## 5. Kummer descent is actual before the perfectoid frontier

For the Laurent cover \(u=t^n\) with \(n\) invertible, the algebra is finite
free and étale.  Its tensor powers form an actual Čech ComparisonNerve, and
after base change they identify with the \(\mu_n\)-torsor nerve.  This is a
genuine descent object rather than a nerve of labels.

Along the p-power tower, finite monodromies have limit \(\mathbb Z_p\).  The
ordinary winding image \(\mathbb Z\) is dense at every finite level but not
exhaustive; an alternating-digit coherent sheet witnesses the completion
residual \(\mathbb Z_p/\mathbb Z\).  Generic fibres are tame, integral
derivatives contain a nonunit `p`, and special fibres are inseparable.  None
of this by itself constructs a perfectoid space or completed descent datum.

## 6. Topological history and factorization form a strict loss ladder

The endpoint map has the exact sequence

\[
1\longrightarrow P_n\longrightarrow B_n\longrightarrow S_n
\longrightarrow1.
\tag{69.7}
\]

Pure braids remain nontrivial histories over the identity permutation.  Root
factorization then gives

\[
B_n\to S_n\to\operatorname{sign}\to V
\to V^2=\operatorname{Disc},\qquad V\to|V|^2.
\tag{69.8}
\]

Each arrow answers a different question.  Squaring loses alternating sign;
the Hermitian norm loses continuous phase.  A rational unit rotation
preserves pair distances while changing phase, and a dilation shows that
metric transport needs its unitarity/horizontality guard.

## 7. ETP and Work2 acquire coefficients without losing their parents

The logarithmic carry can coefficient a native ETP associator cell because
the two oriented path sums agree.  It cannot construct the join.  A parented
Work2 schedule fold accepts braid coefficients exactly when labels on every
incomparable event pair commute; otherwise the Peiffer square carries their
commutator.  Permutation and writhe observers can both miss this curvature.

Gauge transport is nevertheless natural.  Work2 edge gauges telescope and
conjugate loop residuals; writhe sends this to the additive ETP coboundary
law.  This is a nonreflecting natural transformation between two native
readings, not an identification of ETP and Work2.

## 8. Higher coherence requires action, factors, pentagons, and hexagons

When coefficients are acted on, the central cocycle equation becomes the
action-twisted equation.  With a nonabelian kernel, the action is weak:

\[
\alpha_q\alpha_r=\operatorname{Inn}(f(q,r))\alpha_{qr},
\tag{69.9}
\]

and `f` satisfies its corresponding twisted factor identity.  Separately,
bounded abelian phase charts show that an associator and braiding solve one
coupled three-cocycle system: the associahedral pentagon and both hexagons.
Some pentagon solutions have no compatible braiding.  The symmetric log
carry closes this next boundary trivially and does not manufacture a new
braided phase.

## 9. Kähler presentation data reveals what a metric omits

For the quadratic rank-one quiver chart

\[
Q(x;c,w)=\frac12\sum_e w_e(x_{h(e)}-x_{t(e)}+c_e)^2,
\tag{69.10}
\]

the gauge \(x\mapsto x+q\), \(c\mapsto c-B^Tq\) preserves every edge
argument.  Cycle pairings classify offset presentations modulo this gauge.
The Hessian \(B\operatorname{diag}(w)B^T\) forgets all offsets, while the
full potential retains them.  Parallel recompression also retains a scalar
value residual invisible to gradient and Hessian; series elimination retains
its Schur pivot.  These are exact presentation receipts in the quadratic
chart, not a proof of the source paper's global presentation conjecture.

## 10. Residual extension theorem

The blind grammar found the campaign's strongest unplanned theorem.  Let
\(p:E\to Q\) be a group observer with kernel \(K\) and a chosen normalized
set-theoretic section \(s\).  Every element has a unique form

\[
e=k\,s(p(e)),\qquad k=e\,s(p(e))^{-1}\in K.
\tag{69.11}
\]

Define

\[
\alpha_q(k)=s(q)ks(q)^{-1},\qquad
f(q,r)=s(q)s(r)s(qr)^{-1}.
\tag{69.12}
\]

Then the native multiplication is reconstructed by

\[
(k,q)(\ell,r)=
(k\alpha_q(\ell)f(q,r),qr).
\tag{69.13}
\]

The weak-action and factor identities are precisely its coherence laws.
Changing section to \(u(q)s(q)\) changes `(alpha,f)` by gauge and yields the
same extension.  The theorem is independently checked on fourteen finite
extensions and by fourteen Lean theorems.  The hostile
\(C_4\to C_2\) case proves why kernel plus quotient is not automatically
\(C_2\times C_2\).

This turns residuals from passive warnings into possible reconstruction
coordinates.  It applies only when the residual really is a group kernel and
a section exists in the working category.  EML relift obligations, affine
Kähler torsors, stacky descent, and pro-completions require generalized
versions rather than coercion into (69.13).

## 11. Unified consequence

The global relation complex now contains 36 native nodes, 50 typed adapters,
11 higher cells, ten explicit residual species, 18 grammar productions, and
49 guarded routes.  Object-per-dimension has acquired a stable relative
meaning: rank 0 presents carriers, rank 1 transports, rank 2 defects and
folds, rank 3 descent/gauge fillers, rank 4 coupled coherence, and rank 5 the
guarded realization frontier.  Rank skips encode actual incidence and never
synthesize missing objects.

The emergent principle is:

\[
\boxed{\text{arrange operations, retain their path geometry, expose every
observer fibre, and reconstruct only through certified higher data}.}
\tag{69.14}
\]

## 12. Open frontier

The next campaign should test **stacky residual reconstruction**.  It should
ask, lineage by lineage, when local sections of an observer extension glue;
whether their action/factor gauges form nonabelian Čech descent; how pure
braid, Kummer, affine Kähler, and partial EML residuals differ; and which
pro-extensions survive completion.  The homological sieve should reject
unfilled path cycles, while reflection again produces review requests only.

The global branch sheaf, an actual perfectoid realization, arbitrary Kähler
presentation invariance, and extension reconstruction for partial groupoids,
torsors, stacks, pro-objects, and non-group residuals remain open.

> **Freeze evidence, not ontology.**
