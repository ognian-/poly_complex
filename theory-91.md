# Theory 91 — Krasner residual hypergeometry and witness-coherent descent

Status: promoted scoped theory. Date: 2026-09-07.

## 1. Scope and governing packet

Theory 91 joins quotient operations, witness-preserving folds, relational ETP,
hyperfield coefficients, polynomial and matroid shadows, collision response,
valued precision, and reflective proof geometry on explicit finite and guarded
analytic laboratories. It does not claim that every quotient carries a
hyperfield, that hyperpolynomials form an ordinary polynomial ring, or that
finite witness models realize arbitrary perfectoid, condensed, or topological
quotients.

Let `q : A -> B` and let `mu : A x A -> A`. Define the relational pushforward

\[
 z\in \bar\mu_q(x,y)
 \quad\Longleftrightarrow\quad
 \exists a,b:\ q(a)=x,\ q(b)=y,\ q(\mu(a,b))=z.           \tag{91.1}
\]

Its provenance fibre is

\[
 W_q(x,y;z)=\{(a,b):q(a)=x, q(b)=y, q(\mu(a,b))=z\}.    \tag{91.2}
\]

The theory records the packet

\[
 \mathfrak R(q,\mu)=
 (A,B,q,\mu,\bar\mu_q,W_q,\operatorname{Aut}_q,
  \operatorname{Res}_q,\Gamma_q).                         \tag{91.3}
\]

Here `Aut_q` records quotient symmetry, `Res_q` records information needed by
another observer, and `Gamma_q` records domain and source guards.

## 2. Failed functional descent has exact relational descent

Equation (91.1) is exactly the direct image of the source operation graph.
Every source operation instance supplies a quotient witness, and every point
of the quotient relation is backed by a source instance. It therefore remains
exact even when one input pair has several outputs and no operation
`B x B -> B` exists.

For nested quotients

\[
 A\xrightarrow q B\xrightarrow r C,                      \tag{91.4}
\]

direct relational descent along `r o q` is equivalent to first descending
along `q` and then pushing the resulting witnesses through `r`. This is a
general existential identity and is machine-checked in both directions by
`pushBinary_nested_iff`.

Thus the campaign establishes the bounded principle

\[
 \boxed{
 \text{failed functional descent}
 \Longrightarrow
 \text{exact relational descent plus a typed witness fibre}.} \tag{91.5}
\]

It is a construction theorem, not a claim that the resulting relation has
every desired algebraic or topological property.

## 3. Coherence lives in source witnesses

The two-element Krasner hyperfield, sign hyperfield, and
`F_7/{+/-1}` quotient provide executable models. Sign hyperaddition is
commutative and associative as a set-valued operation. In the finite quotient
models, coherent source triples surject onto both quotient associativity
histories. For four inputs, source quadruples jointly refine all five
parenthesizations of the associahedral pentagon.

This supplies higher cells of the form

\[
 \begin{array}{ccc}
 &(a,b,c)&\\[-1mm]
 \swarrow&&\searrow\\
 ((x\boxplus y)\boxplus z)&\Longleftrightarrow&
 (x\boxplus(y\boxplus z)),
 \end{array}                                               \tag{91.6}
\]

where the apex retains representative and intermediate history. A source
triple always gives both histories when `mu` is associative, but the converse
surjectivity onto all quotient histories needs the named quotient conditions;
it is not asserted for arbitrary maps `q`.

The distinction is sharp. Choosing one output deterministically from each
finite quotient sum produces a nonassociative operation. Filling native
witness rectangles can kill cycle homology while leaving disconnected gauge
sectors. Equal output sets therefore neither choose a coherent selector nor
identify witness spaces.

## 4. Fold and ETP receive provenance-bearing operations

The quotient `q` is a fold. Its lossless completion has the schematic form

\[
 a\longmapsto(q(a),\operatorname{Res}_q(a)).               \tag{91.7}
\]

The residual may be a representative orbit, phase sheet, valuation digit,
spectral frame, or proof history. Because (91.4) composes, nested folds can
retain a compatible lift tree rather than only the terminal quotient value.

ETP now admits operation cells presented by spans

\[
 A\times A\longleftarrow W_\mu\longrightarrow A,          \tag{91.8}
\]

with pullback-based witness composition. Functional magmas are the
singleton-output sector; hyperoperations and constraint cells are genuine
additional sectors. This extends ETP beyond changing operation arity: a cell
can represent an operation's failure to descend.

EML remains adjacent but guarded. Since `exp` and `log` depend on modulus,
domain, lift, and branch, an EML cell does not automatically define a
hyperfield operation after quotienting. It may be evaluated on a chosen
analytic cover and then relationally pushed forward, with the lift and branch
retained. The theory promotes this adapter boundary, not an unguarded
hyperfield-valued EML primitive.

## 5. Hyperpolynomials require proof-relevant multiplication

The coefficient ladder separates exact, sign, Krasner-support,
valuation-plus-residue, and tropical observers. Its forward maps preserve
specific relations, but none is treated as a reversible identification.

Naive coefficientwise set convolution over the sign hyperfield is not
associative. With

\[
 p=q=1+T,\qquad r=1-T,                                    \tag{91.9}
\]

the left parenthesization has 9 possible coefficient vectors and the right
has 5. Hence a hyperpolynomial computation must retain at least one of:

- its parenthesized expression history;
- simultaneous representatives in a common source;
- a relational polynomial system; or
- an explicitly stronger tract or semiring-system envelope.

Root semantics has the same provenance boundary. The polynomial `1+T^2`
has no root over `F_7`, yet its quotient polynomial has a hyperroot over
`F_7/{+/-1}`. An upstairs root maps forward to a hyperroot; the converse does
not select a lift or factorization.

Sign-hyperfield multiplicity recovers the stated Descartes bound, and tropical
hyperfield roots recover Newton minimum ties. The controls
`(T-1)^2` and `T^2-6T+1` have matching coarse sign, valuation, and tropical
double-root shadows but different discriminants. Root multiplicity and
tropical order are useful invariants, not complete factorization or collision
classifiers.

## 6. Matroid circuits mediate coefficient and geometric shadows

An exact `U(2,4)` Pluecker relation transports to sign and Krasner
hyperrelations and to the tropical minimum-attained-twice relation. The
`U(2,3)` tropical circuit independently reconstructs the balanced triangle
Bergman fan. Exact coefficients give a common-source higher cell comparing
the sign and valuation routes.

Support is strictly coarser: two exact realizations can have the same support
and trivial valuation but distinct labelled chirotopes. Neither support nor a
hyperfield shadow alone proves realizability over a selected source field.
Weak and strong matroid theories, tracts, hypersystems, and hyperfields retain
their source distinctions.

## 7. Ramification and spectral collision share a residual pattern

The quotient `C/U(1)` sends a pair of moduli `(r,s)` to the interval

\[
 r\boxplus s=[|r-s|,r+s].                                  \tag{91.10}
\]

For positive unequal moduli, an interior output has two phase sheets; the
endpoints merge them. This gives an intrinsic ramification locus. Intrinsic
fibre topology and ambient complement topology are distinct observers, and
neither finite homology nor contractibility alone proves Bing shrinkability.

For

\[
 H(x,y)=\begin{pmatrix}x&y\\y&-x\end{pmatrix},             \tag{91.11}
\]

rank-one spectral projectors have direction-dependent limits at the repeated
eigenvalue, whereas the projector onto the full collision block is
canonically the identity. Characteristic polynomial, tropical collision
order, and HN slope can detect the collision while losing the approach frame.
Thus phase ramification and spectral collision both demand a residual frame,
although the theory does not identify their native categories.

## 8. The dynamic packet gains a moving-parameter connection

In the proved sink-star model with a `d`-dimensional sink and
one-dimensional source arms, the source-native metric flow strictly decreases
every live arrow norm and total mass. Loewner order supplies the sign without
commuting Gram matrices. The flow is forward complete and converges to zero.

At endpoint BGP reflection, the static complement is exact, while the moment
operator is preserved dynamically by the affine transport

\[
 (C,z)\longmapsto(C+pI,z-p).                               \tag{91.12}
\]

The transport is reversible. No single fixed central parameter absorbs every
shift in a nontrivial additive group. This resolves the previous same-
parameter mismatch as a connection rather than declaring covariance or
reflection to have failed.

Matroid rank data and tropical collision data attach to this packet as
shadows. They do not prove BGP flow covariance or the analytic Lyapunov
inequality.

## 9. Valued quotients form a precision-indexed lift tree

The quotients

\[
 \mathbb Q_3/(1+3^n\mathbb Z_3),\qquad n=1,2,3,            \tag{91.13}
\]

retain valuation and successively finer angular digits. Their projections
form a strict tower; multiplication is exact and addition is relational.
Cancellation branches the compatible lift tree and prevents finite shadows
from selecting one inverse-limit lift.

For the guarded truncated-DVR comparison, resolving `n` angular digits after
valuation `v` requires precision at least

\[
 N\ge v+n.                                                 \tag{91.14}
\]

This is a diagonal relation between valuation and residual rank. Existing
perfectoid and condensed charts can receive the packet under their own
hypotheses, and Jun's `H`-point topology supplies a guarded Berkovich receiver.
A finite valued quotient is not thereby a perfectoid field; its tower is not
automatically an effective inverse-limit or condensed object.

## 10. Object-per-dimension becomes a relative rank system

Theory 91 adds the relative rank vector

\[
 (r_{\rm quotient},r_{\rm witness},r_{\rm parenthesis},
  r_{\rm coefficient},r_{\rm response},r_{\rm valuation},r_{\rm proof}).
                                                               \tag{91.15}
\]

The coordinates measure roles at an attachment, not absolute dimensions of
one ambient CW complex. Rank-skipping incidence is essential: exact
coefficients can attach directly to a Pluecker comparison, representative
tuples to both ETP and associahedral histories, and projector residues above
characteristic data. This gives object-per-dimension an executable use rather
than a naming convention.

## 11. Reflective search is useful and non-self-authorizing

Forty-one prospective rules generate 81 dependency incidences, 126 two-step
paths, and six ranked parallel shells. Before promotion, 21 outcome requests
were frozen. A clean-room implementation importing no project mathematics
reconstructed all 21 outcomes and rejected 21 forbidden implications.

Only two of six highly ranked shells admit native common-source comparison
cells. Four are merely parallel incidences. Hence

\[
 \boxed{\text{search rank}\ne\text{proof authority}.}     \tag{91.16}
\]

The two successful cells, four unresolved shells, 21 rejected implications,
and every reconstructed route all remain in the global relation complex.
Failure evidence enlarges future search without being frozen as ontology.

## 12. Formal spine, footprint, and boundary

Twenty-four Lean theorems formalize nested relational descent, sign
hyperaddition, selector nonassociativity, common-source histories, finite
root and Pluecker controls, collision projectors, affine BGP transport,
finite precision, and search nonpromotion. The formal file deliberately
excludes imported analytic functional calculus, deep decomposition topology,
perfectoid/Berkovich comparison, inverse-limit effectivity, and search
completeness.

After proof-only promotion, the persistent grammar has 695 productions. The
global relation atlas has 683 nodes, 1,446 typed edges, 468 higher cells, and
398 residual signatures. No inherited route is deleted.

Theory 91 therefore promotes a residual-fibration method, not a universal
hyperfield ontology:

\[
 \boxed{
 \text{quotient value}
 +\text{ witness provenance}
 +\text{ typed guards}
 \quad\text{supports guarded transport across observers}.} \tag{91.17}
\]

The next frontier is stacky residual coefficient geometry: action-groupoid
witnesses, explicit adapters among hyperfields, hyperrings, tracts, and
semiring systems, base-change coherence for nested quotients, and comparison
of isotropy with phase ramification and collision frames. These remain open
until finite native laboratories decide them.

> **Freeze evidence, not ontology.**
