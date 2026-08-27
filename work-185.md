# Work 185 — semantic-state morphisms and stable restriction

Status: complete.

Date: 2026-08-28.

Fifth work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 185 turns the factor and EML maps into a compositional calculus.  A
semantic-state morphism consists of:

1. a monotone map of ideal bases;
2. a total typed component at every source ideal;
3. exact preservation of guarded domains; and
4. a commuting naturality square for every source cover.

These data compose, and their composition is again natural.  The first law
with literally identical hypotheses in both positive sectors is:

\[
\boxed{
\text{update-stable state subsets form natural subdiagrams,
and nested inclusions compose}.}
\tag{185.1}
\]

This applies to factor trajectory/face restrictions and to guarded EML input
subdomains without identifying their target semantics.

## 2. Minimal morphism calculus

For diagrams (X:J(P)\to\mathcal C\) and (Y:J(Q)\to\mathcal D\), the finite
interface records a monotone base map

\[
F:J(P)\longrightarrow J(Q)
\tag{185.2}
\]

and typed components

\[
\eta_I:X(I)\longrightarrow Y(FI).
\tag{185.3}
\]

For every cover (I\lessdot I+e\), it requires

\[
\eta_{I+e}X(I\lessdot I+e)
=Y(FI\subseteq F(I+e))\eta_I.
\tag{185.4}
\]

The target arrow may be an identity.  This is essential for the EML sharing
fold, where executing the second duplicate occurrence leaves the shared ideal
unchanged.

If ((F,\eta):X\to Y\) and ((G,\theta):Y\to Z\), their composite is

\[
(GF,\;\theta_{FI}\eta_I).
\tag{185.5}
\]

Cover naturality for (185.5) follows by pasting the two supplied squares.
The executable implementation checks types and exact partial-map domains
rather than relying only on the formal expression.

Three identities, six nontrivial composites, two identity-law comparisons,
and a sixteen-component three-stage associativity example pass without
failure.

## 3. Factor transformations form a coherent action

### 3.1 Translation composition

For (v,w\in(\mathbb Z/3)^4), translated-section morphisms satisfy

\[
t_w^{a+v}t_v^a=t_{v+w}^a.
\tag{185.6}
\]

All 6,561 vector pairs are checked on all 81 defect values:

\[
531{,}441\text{ comparisons},\qquad0\text{ failures}.
\tag{185.7}
\]

A representative composition is also constructed with the full sixteen
typed components and verified as a diagram morphism.

### 3.2 Reindexing composition

All (24^2=576) pairs of coordinate permutations satisfy their composition
law on all defect values:

\[
46{,}656\text{ comparisons},\qquad0\text{ failures}.
\tag{185.8}
\]

### 3.3 Translation/reindexing interaction

The two actions obey the semidirect interchange law

\[
\pi(d+v)=\pi(d)+\pi(v).
\tag{185.9}
\]

All 157,464 permutation/vector/state cases pass.  This is a genuine
composition law among semantic-state morphisms, not another endpoint count.

The fixed-zero translation remains excluded: all 80 nonzero vectors fail to
define the translated-section morphism when the target anchor is held fixed.

## 4. EML symmetry and sharing compose

Swapping the two occurrence tokens (u_L,u_R) defines a natural automorphism
of the expanded diagram.  Its five cover squares commute, and applying it
twice gives the identity on all five components.

Let

\[
\eta:X_{\mathrm{expanded}}
\longrightarrow X_{\mathrm{shared}}F
\tag{185.10}
\]

be the Work-184 sharing transformation.  Then

\[
\eta\circ\operatorname{swap}=\eta
\tag{185.11}
\]

on all five source ideals.  Sharing forgets which equal-valued occurrence was
computed first, while the expanded diagram continues to retain both tokens.
Composition with the shared identity also returns (eta).

The base fold has exactly two monotone right-inverse sections, choosing either
(u_L) or (u_R).  Neither is a two-sided inverse.  Their existence records
a real choice; it does not make sharing canonically invertible.

## 5. The cross-sector stable-restriction law

Let (A(I)\subseteq X(I)\) be state subsets such that every cover update
restricts totally:

\[
X(I\lessdot J)(A(I))\subseteq A(J).
\tag{185.12}
\]

Retain the inherited guard exactly.  Then the restricted arrows define a
semantic-state diagram (X|_A\), and the inclusions

\[
X|_A\longrightarrow X
\tag{185.13}
\]

form a natural transformation.  If (B(I)\subseteq A(I)\), the staged and
direct inclusions agree.

### 5.1 Factor restrictions

Constrain zero, one, or two pending coordinates to their Work-170 seed value,
switching each to the zero anchor once executed.  The total state occurrence
counts are

\[
256,\quad128,\quad64.
\tag{185.14}
\]

Both restrictions are update-stable.  Their 64 inherited cover squares pass,
and the staged/direct comparison agrees on all sixteen ideal components.

### 5.2 EML restrictions

Restrict the expanded fixture from seven rational inputs to the inner five
and then the inner three.  The state occurrence counts are

\[
35,\quad25,\quad15.
\tag{185.15}
\]

All ten inherited cover squares pass, and the staged/direct comparison agrees
on all five ideal components.  The positivity guards are retained, not
re-derived from the smaller sample.

Equations (185.12)–(185.13) are therefore witnessed under identical
hypotheses in two sectors.  This is the campaign's first promotion candidate.

## 6. Two maps that do not yet enter the calculus

The campaign also screened the requested adjacent lineages.

| pinned map | base-level data | semantic components | admitted? |
|---|:---:|:---:|:---:|
| occurrence singleton insertion | yes | no | no |
| HDAG ideal/realization map | yes | no | no |

Work 175's singleton insertion is a signed native/staircase chain map.  It
lacks sector-specific semantic state objects and components.  The HDAG fixture
has an ideal-state map and realization fibers, but no common semantic target
or component maps between those realization objects.  Both remain valuable
reopening targets; neither is forced into the new calculus by analogy.

This is a positive discovery about scope: the interface identifies exactly
what data must be added for either map to participate.

## 7. Smallest failure of overstrong naturality

Terminal semantic agreement alone is insufficient.  The EML expanded and
shared terms have the same guarded terminal value, but their base map is
noninjective and their cell geometry differs.  Likewise the factor release is
constant under all defects, yet fixed-anchor translation is not natural.

The common missing ingredient is not another equality of outputs.  It is the
typed family of components satisfying (185.4).

## 8. Retained boundaries

Work 185 does not assert:

* naturality from terminal agreement alone;
* bare factor translation without its section;
* invertibility or cell preservation of EML sharing;
* a canonical choice between the two EML base sections;
* semantic-state components for singleton insertion;
* a common semantic target for the HDAG realization map;
* admissibility of guard erasure as restriction; or
* identity of factor and EML target categories.

## 9. Verification

The gate rebuilds the representative typed morphisms, exhausts the finite
factor action laws, verifies both stable-restriction towers, checks all EML
symmetry/sharing composites, and rejects eleven focused mutations plus a
corrupt seal.  Prior gates are not replayed.

The report identifier is

```text
Coh_poly/work185-semantic-state-morphisms/v1
```

with digest

```text
fa11aa0b9f47d20c80fa576857de7a9575b020104711a01d3ed46b2952551532
```

Work 186 will add witnessed comparison cells and locate the exact boundary
between commuting semantic squares and proof-relevant 2-cells.
