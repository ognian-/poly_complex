# Work 196 — branch transport as a cellular local system

Status: complete.

Date: 2026-08-28.

Fourth work of the Interacting Semantic Carrier Atlas campaign.

## 1. Outcome

Work 196 upgrades Work 150's finite root-loop pilot into an actual bounded
cellular local system.  On an eight-edge circle, take the sheet fiber
\(\{0,1\}\) and the transition cocycle

\[
c=(0,0,0,0,0,0,0,1)\in C^1(S^1;\mathbb Z/2).
\tag{196.1}
\]

Seven edge transports retain the sheet label; the seam swaps it.  The total
space is one sixteen-edge circle, not two disjoint copies of the base.

One loop acts by the deck involution and two loops close:

\[
\boxed{\rho(1)=(0\;1),\qquad \rho(2)=\mathrm{id}.}
\tag{196.2}
\]

The same transport simultaneously carries four representations of a root—an
algebraic relation point, a cover point, an EML branch macro, and a named
local germ—and their first jets.  Branch erasure preserves squared values but
destroys (196.2).

This is a finite cellular monodromy theorem.  It is not promoted to arbitrary
analytic paths.

## 2. From two charts to one loop

The pinned Work-150 surface supplies:

* two slit-plane patches;
* eighteen named sheet samples;
* identity transition on the upper overlap;
* deck-swap transition on the lower overlap; and
* exact relation/cover/EML patch maps and first jets.

Work 196 uses these transition types as the two local behaviors in (196.1).
The ordinary edges model an identity chart transition, while the closing edge
models the lower-overlap swap.  It does not rerun Work 150's campaign or
claim that eight samples exhaust the complex plane.

## 3. The exact two-sheet carrier

Write base phases modulo eight and root phases modulo sixteen.  Over base
phase \(k\), sheet \(s\) is

\[
r(k,s)=k+8s\pmod {16}.
\tag{196.3}
\]

Squaring projects \(r(k,s)\) to \(k\).  Every base edge has a unique lift
from each sheet state.  Across all sixteen lifted edges, the root phase
increments by one modulo sixteen, including the seam:

\[
(7,0)\longrightarrow(0,1),qquad
(7,1)\longrightarrow(0,0).
\tag{196.4}
\]

The deck map \((k,s)\mapsto(k,1-s)\) is free, involutive, projection
preserving, and commutes with all lifted transports.  The base and total
carriers have

\[
H_*(S^1;\mathbb Z)=(\mathbb Z,\mathbb Z),
\tag{196.5}
\]

but the projection retains the nontrivial sheet action that ordinary homology
alone does not see.

## 4. Four representations over the same sheet state

Each of the sixteen branch states has four typed readings:

\[
\begin{array}{c}
(x,y):y^2=x\\
\updownarrow\\
y\in\widetilde{\mathbb C^\times}\\
\updownarrow\\
(-1)^s\exp\!\left(\tfrac12\operatorname{Log}_U x\right)\\
\updownarrow\\
\text{named local root germ}.
\end{array}
\tag{196.6}
\]

The three adjacent comparison maps pass 48 state checks, 48 inverse checks,
and 48 edge-naturality checks.  Every map preserves the sheet token.  Thus
these are geometrical morphisms between finite branch-aware
representations—not merely equal released numbers.

The named germ tokens are still only a finite local model.  Work 196 does not
claim to have constructed an analytic sheaf or a global single-valued root.

## 5. Jets travel in the same local system

Away from zero, all three differential readings give

\[
\frac{dy}{dx}=\frac1{2y}.
\tag{196.7}
\]

In phase coordinates the jet has phase \(-r(k,s)\pmod {16}\).  Sixteen
relation/macro comparisons, sixteen macro/germ comparisons, sixteen edge
transports, and sixteen deck checks all agree.  One base loop adds eight to
the jet phase, so the jet reaches its negated deck partner exactly when the
root does.

This is stronger than endpoint jet equality: branch transport and
differentiation commute on every supplied edge.

## 6. The obstruction is a cohomology class

On a graph every 1-cochain is a cocycle.  The gauge-invariant parity around
the circle is

\[
[c]=\sum_{e\in S^1}c(e)=1\in
H^1(S^1;\mathbb Z/2)\cong\mathbb Z/2.
\tag{196.8}
\]

All \(2^8=256\) vertex sheet assignments were screened.  None is compatible
with all eight edge transports; every candidate fails at least one edge.
Hence the finite cover has no cellular section.

Forgetting sheet labels maps sixteen branch-aware states to eight base
states, with eight fibers of size two.  Both roots still square to the same
base value, so all sixteen square checks pass.  But the erased loop acts as
the identity on base labels and cannot recover (196.2).  Therefore

\[
\boxed{
\text{released value agreement does not preserve branch holonomy}.}
\tag{196.9}
\]

The no-section statement is restricted to this cellular model; it is not an
unproved global analytic theorem.

## 7. The discriminant remains outside

At \((x,y)=(0,0)\), the algebraic relation remains meaningful, but

\[
\partial_y(y^2-x)=2y=0.
\tag{196.10}
\]

The nonzero cover, logarithmic EML macro, transported germ, and jet formula
are all undefined there.  The cellular local system is not extended across
zero and no étale claim is made at the discriminant.

## 8. Consequence for the unified direction

The displayed-carrier idea now has a branch-sensitive counterpart:

```text
dependency/base loop
        |
two-sheet semantic state + transition cocycle
        |
relation / cover / EML / germ / jet views
        |
computable H^1 obstruction and deck monodromy.
```

The key reusable datum is not a chosen branch but a state fiber plus transport.
That is exactly the form needed to keep EML, algebraic relations, geometry,
and topology compatible without collapsing them.

## 9. Verification

The gate reads the pinned Work-150 report surface, constructs the sixteen
states and lifted edges, computes components and deck action, verifies every
representation and jet square, exhausts all 256 cellular sections, and checks
the discriminant boundary.  Eleven focused mutations are rejected, including
seam erasure, invented sections, branch erasure without loss, analytic
overclaim, and sheaf overclaim.

The report identifier is

```text
Coh_poly/work196-branch-semantic-transport/v1
```

with digest

```text
c9ede1aa4db860380abe345020f777a11c8dbdeb30df7d2020c37b8c409f7244
```

Work 197 returns to the native triangle–square patch and asks which of its
semantic boundary cycles lift to literal ETP proof cells.
