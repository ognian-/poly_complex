# Work 184 — guarded EML semantic-state functors and sharing

Status: complete.

Date: 2026-08-28.

Fourth work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 184 constructs the second independent sector instance of the Work-182
theorem.  Both the expanded occurrence tree and the shared DAG for

\[
u=E(x,1),\qquad z=E(u,u),
\qquad E(a,b)=e^a-\log b
\tag{184.1}
\]

now carry literal guarded semantic-state functors.

The sharing map is classified precisely:

\[
\boxed{
\text{a natural semantic fold over a surjective noninjective monotone
base functor}.}
\tag{184.2}
\]

It is not full as a functor between the thin ideal categories, not a geometric
isomorphism, and not a Boolean-cell-preserving map.  This is the first exact
description of how an EML DAG fold relates semantic and execution geometry.

## 2. Partial valuations as states

The expanded dependency poset is

\[
u_L,u_R<z,
\tag{184.3}
\]

with five ideals, while the shared dependency poset is

\[
u<z,
\tag{184.4}
\]

with three ideals.  For every ideal and every input token, the state object
contains a partial valuation recording:

* the exact rational input;
* the computed node-occurrence tokens;
* canonical symbolic values;
* corresponding safe-real numerical values; and
* the domain guards proved by completed EML nodes.

The seven input tokens are

\[
-2,-1,-\tfrac12,0,\tfrac12,1,2.
\tag{184.5}
\]

These are exact rational tokens.  Transcendental outputs are retained both as
symbolic expressions and as checked numerical evaluations; no floating value
is advertised as an exact transcendental representation.

## 3. The two functors

### 3.1 Expanded occurrence tree

| field | value |
|---|---:|
| ideal objects | 5 |
| partial valuations | 35 |
| cover updates | 5 |
| enabled-pair diamonds | 1 |
| ideal intervals | 14 |
| composition triples | 30 |
| complete routes | 2 |

The single local diamond commutes and every interval and functor law passes.
The two routes retain distinct event words

\[
(u_L,u_R,z),\qquad(u_R,u_L,z),
\tag{184.6}
\]

even though the two (u)-occurrences have equal symbolic and numerical
values.

### 3.2 Shared DAG

| field | value |
|---|---:|
| ideal objects | 3 |
| partial valuations | 21 |
| cover updates | 2 |
| enabled-pair diamonds | 0 |
| ideal intervals | 6 |
| composition triples | 10 |
| complete routes | 1 |

It is a chain and therefore has no concurrency square.  Its functor laws are
still checked explicitly rather than inferred from its smaller size.

## 4. Guards are structural

For each (u)-node, the right input is (1>0).  For the terminal node, the
right input is

\[
u=e^x>0.
\tag{184.7}
\]

All 49 partial update occurrences extend their source valuation by exactly
one node and supply exactly one new positivity certificate.  The terminal
symbolic expression is

\[
e^{e^x}-x,
\tag{184.8}
\]

using the guarded real identity (log(e^x)=x).

Across the seven inputs:

| comparison | checks | failures |
|---|---:|---:|
| expanded/shared symbolic terminal | 7 | 0 |
| expanded/shared numerical terminal | 7 | 0 |
| frozen Work-127 evaluator | 14 | 0 |

The maximum expanded/shared numerical difference is zero at the represented
precision.

Two raw EML inputs with right arguments (-1) and (0) are rejected as
domain-undefined.  Separately, (E(1000,1)) is rejected for numerical
overflow.  This yields a useful three-way separation:

\[
\text{symbolic expression},\qquad
\text{log-domain validity},\qquad
\text{finite machine evaluation}.
\tag{184.9}
\]

## 5. The base fold

The event map is

\[
u_L,u_R\longmapsto u,
\qquad z\longmapsto z.
\tag{184.10}
\]

It induces an order-preserving ideal map

\[
F:J(P_{\mathrm{expanded}})\longrightarrow J(P_{\mathrm{shared}})
\tag{184.11}
\]

with fiber sizes

\[
(1,1,3).
\tag{184.12}
\]

All fourteen source comparable pairs map monotonically.  The map is
surjective and noninjective.  It is not full: the incomparable source ideals
\({u_L}\) and ({u_R}\) have the same image, so the identity comparison
between their images has no source arrow for that ordered pair.

This blocks an overstrong categorical-quotient claim without weakening the
literal monotone functor that exists.

## 6. The semantic natural transformation

For every expanded ideal (I\), Work 184 constructs a component

\[
\eta_I:X_{\mathrm{expanded}}(I)
\longrightarrow X_{\mathrm{shared}}(F(I)).
\tag{184.13}
\]

It maps (u_L) or (u_R) to the shared (u), preserves (x) and (z), and
retains the rational input token.  The finite component census is:

| layer | checks | failures |
|---|---:|---:|
| components | 5 | 0 |
| semantic values | 35 | 0 |
| component bijections on each fiber | 5 | 0 |
| naturality squares | 5 | 0 |

Some source covers map to identity arrows because adding the second duplicate
occurrence does not change the shared ideal.  Naturality still holds:

\[
\eta_JX_{\mathrm{expanded}}(I\subseteq J)
=X_{\mathrm{shared}}(F(I)\subseteq F(J))\eta_I.
\tag{184.14}
\]

The source has 35 total state occurrences and the target has 21.  Their fold
is surjective onto all 21 target occurrences.  Both expanded routes fold to
the one shared route, and the expanded scheduling square becomes a degenerate
identity direction rather than a target square.

Hence componentwise bijectivity does not make the whole indexed geometry an
isomorphism: the base functor itself collapses three ideals to one.

## 7. What has been learned about sharing

Sharing simultaneously preserves and destroys structure:

\[
\begin{array}{c|c}
\text{preserved}&\text{collapsed}\\ \hline
\text{guarded terminal meaning}&\text{one independent event occurrence}\\
\text{partial-valuation naturality}&\text{one complete route}\\
\text{all target state occurrences}&\text{one Boolean scheduling square}.
\end{array}
\tag{184.15}
\]

This provides a concrete global-theory lesson.  A fold of a computation DAG
is naturally a morphism of semantic state diagrams even when it is not a
homeomorphism, cubical map, or equivalence of execution complexes.

## 8. Retained boundaries

Work 184 does not assert:

* that seven inputs prove unrestricted analytic equality;
* branch or monodromy data from the safe-real model;
* that positivity prevents numerical overflow;
* that sharing is a geometric isomorphism or preserves Boolean cells;
* that the non-full base map is a categorical quotient;
* quotienting of equal-valued event occurrences;
* a complete equational theory of EML terms; or
* identity of the EML and factor semantic targets.

## 9. Verification

The release gate rebuilds both diagrams, verifies every diamond, interval,
composition law, guard, symbolic value, compiler evaluation, fold component,
and naturality square.  Eleven focused mutations plus a corrupt seal are
rejected.  No predecessor experiment is replayed.

The report identifier is

```text
Coh_poly/work184-eml-semantic-state/v1
```

with digest

```text
44490f83fc9fb52004b69dfa9be4f54e7681ee9e299d0c4dc75f30b97f3b0353
```

Work 185 will compare the two sectors' diagram morphisms and determine which
composition and naturality law actually recurs with identical hypotheses.
