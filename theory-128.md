# Theory 128 -- Equivariant packet triangles, cartesian EML DAGs, and derived cyclic receivers

Status: scoped synthesis. Date: 2026-09-12.

## Theorem 128.A -- The equivariant packet triangle

Let

\[
M=K_{612}/L_{588},\qquad C_L=\operatorname{Ann}_{C_{612}}(L_{588}),
\]

and let (N) be the even-to-odd square-zero radical in the eight-plane cube
object, including its two line sections on each incidence edge.  The
coordinate-permuting (S_3)-actions give

\[
\chi_M=\chi_{C_L}=(24,2,0),\qquad \chi_N=(24,0,0)
\]

on identity, transposition, and three-cycle classes.  Thus

\[
M,C_L\cong5\mathbf1\oplus3\operatorname{sgn}\oplus8V,
\qquad
N\cong4\mathbf1\oplus4\operatorname{sgn}\oplus8V.
\]

Macaulay evaluation canonically pairs (M) perfectly with (C_L).  By
contrast, (N\not\cong M) as an (S_3)-module.  Their maximal common
isotypic capacity has dimension 23, but
(\dim\operatorname{Hom}_{S_3}(N,M)=96); representation theory therefore
does not select a distinguished nonzero map.  The first missing datum is
geometric incidence, not dimension.

## Theorem 128.B -- Response-visible quotient and Morita obstruction

The restricted response defines the canonical quotient

\[
Q_{22}^{\vee}/\ker(H_L^{\vee})
\]

of dimension 543 and kernel dimension 474.  It is response-visible but not
object-visible: its definition already uses (H_L).  The tested diagonal and
full associated-graded object receivers have dimensions 216 and 300.
Although (A^{\oplus2}) has raw Ext2 dimension 1200, the natural matrix
Morita trace

\[
\operatorname{tr}_r\otimes\operatorname{id}_{\operatorname{Ext}^2(A,A)}
\]

has rank 300 for every (r>0).  Copy amplification cannot produce the
rank-543 categorical receiver through this trace.  A different object or
obstruction functor remains possible.

## Theorem 128.C -- Bounded cartesian EML theory and DAG recovery

Adjoining typed diagonal, deletion, and symmetry to the free EML operad gives
the bounded Lawvere/cartesian theory whose morphisms (n\to m) are (m)-tuples
of free EML terms in (n) variables.  Exhaustive objects (0,1,2) pass 76
unit and 1,203 associativity tests; all 124,416 substitution/interpretation
tests in 32 pointed two-element binary-operation models pass.  Hence the
interpretation is uniquely recursive at this bound.

Hash-consing recovers canonical maximal sharing: the illustrative seven-
occurrence tree has four canonical DAG nodes, and all 132 terms through size
three unfold idempotently.  Extensional cartesian syntax cannot recover an
arbitrary physical cache history.  A noncommutative finite model proves that
the wiring equations impose no commutativity or other hidden EML identity.

## Theorem 128.D -- Guarded folded EML two-jets

The finite guarded grammar has input, constant-one, sheeted EML, Share,
Map, Reduce, and Iter constructors.  On 471 admissible scalar terms it checks
1,332 domain guards and 1,413 tree/DAG comparisons with no discrepancy in
value, ambient gradient, or full Hessian.  Hessian ranks distribute as

\[
17\text{ of rank }0,\quad188\text{ of rank }1,\quad266\text{ of rank }2.
\]

A safe fold key retains structural type, domain, logarithm sheet, occurrence
provenance, ambient first and full second jet, Hessian radical, and refinement
residual.  Erasing a logarithm sheet loses a (-2\pi i) deck shift; diagonal
pullback can identify distinct ambient gradients.  Opposite winners under two
cache-cost models prove that semantic sharing does not determine physical
caching.  Map/Reduce/Iter remain virtual schemas rather than eager expansion.

## Theorem 128.E -- Bounded derived shadow and coshadow

Direct Hochschild calculations through degree two give

\[
HH_*(M_2(\mathbf F_5))=HH^*(M_2(\mathbf F_5))=(1,0,0),
\]

and the generalized matrix trace is a chain map through degree three in 336
basis tests.  The product cotrace is a cochain map in 84 tests, and the
adjoint identity

\[
\operatorname{tr}(a_0\mu_n(a_1,\ldots,a_n))
=\operatorname{Tr}_n(a_0\otimes\cdots\otimes a_n)
\]

passes 340 tests.  The occurrence cell enters degree zero as a rank-one
operator.  For (T_2(\mathbf F_5)), however,
(\dim HH_0=2\ne1=\dim HH^0).  Thus shadow and coshadow form a natural
bounded pairing square, not a universal identification.  The 612-dimensional
Gorenstein dual pair has no native multiplication, unit, or Hochschild
differential, so its positive-degree lift remains open.

## Theorem 128.F -- Resolved eight-meridian base

Blowing up the origin in the eight-line base discriminant yields, in one
chart,

\[
u^8v(v^6-1),\qquad \text{reduced divisor }uv(v^6-1),
\]

and the analogous second chart.  The exceptional (\mathbf P^1) has eight
marked points and the reduced base divisor is SNC.  Its complement has

\[
\pi_1\cong\mathbf Z\langle z\rangle\times F_7,
\qquad m_1\cdots m_8=z,
\]

with (H_1) rank eight.  A projector is horizontal precisely when it
commutes with all eight line monodromies.  The six new commutators and a
smooth or strictly multispecialisable resolved total-space model have not
been constructed; SNC of the base alone does not supply them.

## Theorem 128.G -- Non-torsion motivic elevator with a known-plane boundary

Over a characteristic-zero DVR (R) with uniformizer (\pi),

\[
\alpha=[H_-]\cup\{\pi\}\in CH^2((\mathbf P^1\times\mathbf P^1)_K,1)
\]

is non-torsion because its localization boundary is the ruling (H_{-,0})
of degree one.  The proper flat universal-line correspondence in the fixed
Fermat plane sends it to

\[
[P]\cup\{\pi\}\in CH^3(X_K,1),\qquad
\partial([P]\cup\{\pi\})=[P_0].
\]

Proper pushforward commutes with the valuation boundary in the tested
family.  This validates a nonzero codimension-three elevator mechanism, but
the output is the already known plane class, not an external primitive
cycle.

## Theorem 128.H -- Matching--Kneser incidence channel

The complete 675-pair incidence census between the 45 known type-A and 15
known type-B carriers has 135 projective-plane and 540 projective-line
intersections.  Folding each three-element type-A fibre produces the fifteen
perfect matchings of (K_6), incident with their three edges.  If (B) is
the unfolded (45\times15) incidence matrix, then

\[
B^TB=9I+3A_{KG(6,2)},
\]

with spectrum (27^1,12^9,0^5) and rank 10.  This is a canonical global
channel between the two known orbits, not a primary decomposition of the
whole factorization scheme and not a new cycle class.

## Theorem 128.I -- Cyclotomic-to-analytic Hessian normalization

The roots (4,6\pmod {29}) and (27,32\pmod {43}) satisfy (\Phi_{14}=0),
have order 14, and preserve denominators (4,7,12).  For the smooth Fermat
residue (\operatorname{Res}(P\Omega/F^3)), formal differentiation gives
first scalar (-3), polarized mixed second scalar (3\cdot4=12), and the
Griffiths reduction divisor 4.  At the formula level,

\[
H_{\mathrm{an}}=12H_{\mathrm{GD}}
\]

before any object/Kuranishi adapter.  The split-prime minors imply
characteristic-zero lower bounds 579 and 543; two specializations do not
prove the corresponding upper bounds or equality.

## Theorem 128.J -- Multi-input reflective visibility

Forty-three schemas comprise 30 native or exact-negative rules and 13 open
requests; all 30 eligible rules fire.  Search now types equivariant Hom,
cartesian wiring, derived cyclicity, meridian words, motivic extension, and
analytic normalization.  It retains thirteen candidates, every proof path,
and every rejected cast.  The 192 answer-free heldouts cover twelve families,
and all 48 hostile lanes reject.  Manual adjudication records

\[
30\text{ accepted scoped},\quad10\text{ deferred open},\quad
19\text{ rejected casts}.
\]

Search makes relations visible; it is not proof authority.

## Theorem 128.K -- Independent, formal, and storage assurance

A standalone implementation using no campaign imports or panel reads
reconstructs the promoted finite headlines from their defining formulas.
Fifty-six Lean statements compile warning-free and formalize arithmetic
consequences plus strict type separators.  Append-only reconstruction reaches
2,716 grammar productions and an atlas with 3,504 nodes, 4,665 edges, 3,712
higher cells, 127,347 routes, and 1,840 residual signatures.  An in-memory
SQLite view agrees exactly; no database snapshot replaces canonical JSONL
deltas.

## Theorem 128.L -- Integrated scoped principle

Theory 128 supports the following common pattern:

\[
\boxed{\text{identify the action and wiring; recover the canonical quotient
or fold; close it cyclically only where structure permits; retain the first
residual as a typed search coordinate.}}
\]

This turns former numerical coincidences into either canonical maps
((M\dashv C_L)), exact separators ((N\not\cong M)), or sharply posed open
adapters.  It does not construct (N\to M), an object-visible rank-543
receiver, a Gorenstein dg algebra, a horizontal projector, an external cycle,
exact characteristic-zero response ranks, or an analytic object comparison.
Consequently it does not prove the unrestricted Hodge conjecture.

> **Freeze evidence, not ontology.**
