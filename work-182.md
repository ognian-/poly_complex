# Work 182 — the local-diamond semantic-state theorem

Status: complete.

Date: 2026-08-28.

Second work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 182 establishes the generic core promised by the charter:

\[
\boxed{
\begin{array}{c}
\text{typed cover updates on }J(P)\\
+\text{ exact guarded diamonds for concurrently enabled pairs}
\end{array}
\Longrightarrow
X:J(P)\to\mathcal C.}
\tag{182.1}
\]

More precisely, the cover data determine a unique endpoint map for every
ideal inclusion.  Every saturated path gives that map, identities are empty
paths, and concatenation supplies functorial composition.  Conversely, a
functor on the thin ideal category restricts to every required local diamond.

The executable model is `apoly/semantic_state_core.py`; the formal generic
surface is `env-lean/EnvLean/SemanticStateCore.lean`.

## 2. Typed and guarded cover data

For each ideal (I\) and enabled event (e), retain a partial map

\[
u_{I,e}:X(I)\rightharpoonup X(I+e).
\tag{182.2}
\]

Its record contains:

* the exact source and target type tokens;
* its guarded domain;
* its value table on that domain; and
* its event-occurrence word.

Composition uses the pullback guard:

\[
\operatorname{dom}(v\circ u)
=\{x\in\operatorname{dom}u:u(x)\in\operatorname{dom}v\}.
\tag{182.3}
\]

Thus equality of guarded maps compares types, domains, and values.  It
deliberately ignores only the provenance word when testing semantic equality;
the word remains present as route evidence.

For concurrently enabled (e,f), the local requirement is

\[
u_{I+e,f}\circ u_{I,e}
=u_{I+f,e}\circ u_{I,f}
\tag{182.4}
\]

as exact partial maps.  Agreement merely on the intersection of their
domains is insufficient.

## 3. Why local diamonds suffice

Let (I\subseteq K\) be ideals.  Saturated paths from (I) to (K) are
linear extensions of the induced dependency order on (K\setminus I).
Any two linear extensions are connected by adjacent swaps of incomparable
events.  Every such swap occurs at an ideal where both events are enabled,
so equation (182.4) preserves the path composite.

Consequently all routes from (I) to (K) have the same semantic map:

\[
X(I\subseteq K)
:=u_{e_r}\circ\cdots\circ u_{e_1}.
\tag{182.5}
\]

The definition is independent of the chosen route.  An empty route gives

\[
X(I\subseteq I)=1_{X(I)},
\tag{182.6}
\]

and concatenating a route from (I) to (J) with one from (J) to (K)
gives

\[
X(J\subseteq K)X(I\subseteq J)=X(I\subseteq K).
\tag{182.7}
\]

This is the desired functor law without choosing a universal target
category.  The Python carrier uses finite guarded maps; the same proof needs
only typed associative composition and exact local diamond equalities.

Conversely, thin-category functoriality makes both sides of (182.4) equal to
the image of the same inclusion

\[
I\subseteq I\cup\{e,f\}.
\tag{182.8}
\]

## 4. Finite exhaustive screen

The implementation enumerates all transitively closed dependency relations
whose displayed labels form a chosen linear extension through five events.
Every finite poset of that size is isomorphic to one in this screen.  It then
checks every ideal interval and every saturated path.

| events | natural relations | ideals total | intervals | route occurrences | swap edges | disconnected intervals |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 2 | 3 | 3 | 0 | 0 |
| 2 | 2 | 7 | 15 | 16 | 1 | 0 |
| 3 | 7 | 40 | 119 | 146 | 28 | 0 |
| 4 | 40 | 357 | 1,447 | 2,229 | 876 | 0 |
| 5 | 357 | 4,824 | 26,286 | 56,140 | 37,418 | 0 |

The census is a bounded independent screen of the combinatorial mechanism,
not the proof of the unbounded theorem.

## 5. Nontrivial semantic models

For each Boolean dimension (0\le q\le5), the gate constructs a typed
finite diagram.  Event (e) translates a residue by (e+1) modulo seven,
but each ideal has its own object token.  This is not a singleton-valued
vacuous diagram.

| (q) | ideals | complete routes | enabled-pair diamonds | local failures | extension failures | functor failures |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 1 | 2 | 1 | 0 | 0 | 0 | 0 |
| 2 | 4 | 2 | 1 | 0 | 0 | 0 |
| 3 | 8 | 6 | 6 | 0 | 0 | 0 |
| 4 | 16 | 24 | 24 | 0 | 0 | 0 |
| 5 | 32 | 120 | 80 | 0 | 0 | 0 |

Every inclusion map is constructed from a canonical route only after all
route composites have been compared.  Identity and composition are then
checked over every triple (I\subseteq J\subseteq K\).

## 6. Three minimal failures

### 6.1 A broken diamond

On (Q_2), replace one commuting translation by a doubling map modulo five.
The diagram remains well typed, but its single local diamond fails.  Exactly
one ideal interval has route-dependent composites.  This shows that the
local condition is substantive.

### 6.2 Erasing a guard

On a second (Q_2), restrict one upper cover update.  The two route
composites agree on every input in their common domain, but their exact
domains differ.  The local diamond and endpoint extension both fail:

\[
f|_{D_1\cap D_2}=g|_{D_1\cap D_2}
\centernot\Longrightarrow
f=g
\quad\text{when }D_1\ne D_2.
\tag{182.9}
\]

This is the minimal warning needed before guarded EML in Work 184.

### 6.3 A type mismatch

Changing one cover's target token while retaining its value table causes the
diagram validator to reject it before any route equality is tested.  Equal
displayed numbers do not repair an ill-typed composite.

## 7. Formal surface

The Lean module proves:

```text
applyRoute_swap
applyRoute_perm
routeIndependent
functorSuppliesDiamond
guardErasureNotInjective
```

`applyRoute_perm` is an induction over the adjacent-swap presentation of
`List.Perm`.  `functorSuppliesDiamond` derives the two composites from the
same thin-category map.  The module compiles with warnings as errors and has
no `sorry`, `admit`, custom axiom, unsafe shortcut, or `sorryAx` dependency.

The formal endomorphism model isolates the generic algebraic mechanism.  The
Python model additionally checks varying object tokens and exact partial-map
domains.  Neither is advertised as the sector-specific factor or EML
construction; those are the next two works.

## 8. Consequence and retained boundary

Work 182 adds the first actual interaction law to Theory 9's state geometry:

\[
\boxed{
\text{local semantic confluence on enabled pairs}
\Longleftrightarrow
\text{functorial semantics on the ideal lattice}.}
\tag{182.10}
\]

The reverse implication is restriction to squares; the forward implication
uses connectivity by adjacent incomparable swaps.  This connects the route
dual to semantic path independence, but only through supplied exact
diamonds.

It does not claim:

* that the finite census proves the generic theorem;
* one target category for factor, EML, HDAG, or ETP;
* equality after erasing guards;
* diamonds for dependent event pairs;
* that a commuting semantic square is a proof 2-cell;
* a higher filler for a closed route graph; or
* a non-Boolean construction.

## 9. Verification

The release gate checks the exact census, all positive diagram laws, the
three counterexamples, nine structural mutations plus a corrupt seal, and a
fresh warnings-as-errors Lean compilation.  It reads two narrow predecessor
pins and executes no predecessor report.

The next work instantiates the theorem in the affine factor-normalization
sector.
