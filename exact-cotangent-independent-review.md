# Exact cotangent Floer independent review

Status: clean-room reconstruction complete. Date: 2026-09-05.

The clean-room checker imports no campaign mathematics and no heuristic-search
code. It pins only the primary-source transfer contract and the final atlas and
grammar serializations. Analytic existence is not simulated. The checker
reconstructs the finite spine directly from

\[
 f(x,y)=\cos x+\cos y,
 \qquad L_t=\operatorname{graph}(t\,df),
\]

the product orientation convention, cubical boundary formulas, degree
arithmetic, and exact-graph action formulas.

## Independent reconstruction

The four critical points have value/index profile

\[
 (M,X,Y,m):\qquad (2,2),(0,1),(0,1),(-2,0).
\]

The two oriented circle arcs on each of the four adjacent critical-point
pairs give eight rigid trajectories. Their signed pairs cancel, hence the
Morse differential—and its guarded small-graph Floer image—is zero. The
product square supplies four oriented compactified one-manifold boundaries;
each has two oppositely signed broken routes and total action drop (4|t|).

Applying the boundary formula independently reconstructs twelve parameter
squares and four six-faced compactified-moduli cubes. Every second boundary
vanishes. Removing any one face leaves the negative of that face's boundary:
all 72 deletion attacks fail. Erasing the orientation signs breaks all 16
carriers.

For the four graph branes, the checker derives six pairwise differences,
four critical generators per pair, and the degree profile

\[
 (1,2,1)\quad\text{in degrees }0,1,2.
\]

Degree arithmetic alone then gives 60 rigid triangle ports, 56 rigid
(q_3) ports, and 28 one-dimensional (K_4) relation ports. The two boundary
species each have aggregate multiplicity 44, but disagree pointwise at 16 of
the 28 ports. This independently confirms that signed oriented moduli counts,
not degree incidence, carry the (A_\infty) relation.

The equality of chain and homology ranks forces every pairwise (q_1) to
vanish. Under the pinned oriented polygon comparison, the signed boundary of
the compactified one-manifold therefore yields scoped strict (q_2)
associativity. It does not determine (q_3): two records can have the same
strict (q_2) shadow while retaining different (q_3) data. All 56 endpoint
deletions and 28 sign erasures are detected.

## A strengthened scale corollary

If a primitive is written (tf+C), then the action has the form

\[
 \mathcal A_t(p)=t f(p)+C.
\]

Consequently, for labeled critical points (p,q) with (f(p)\ne f(q)),

\[
 \boxed{
 t=\frac{\mathcal A_t(p)-\mathcal A_t(q)}{f(p)-f(q)}.
 }
\]

For the torus maximum and minimum this is

\[
 t=\frac{\mathcal A_t(M)-\mathcal A_t(m)}4.
\]

Thus the action route is invariant under a common primitive shift. The second
route remains independent: a certified adjacent strip gives (2|t|), while
the Maslov degree of the labeled maximum gives the sign. Eighteen positive and
negative integral scales pass both reconstructions. Energy alone, unfiltered
ranks, and the *unlabeled* action multiset all retain a sign residual.

## Scope boundary

The reconstruction does not construct a pseudoholomorphic strip, prove
regularity or compactness, select the generic four-brane perturbation, or
compute an individual polygon coefficient. Those assertions remain attached
to the declared primary-source hypotheses: compact base, exact differential
graphs, generic functions, the Sasaki-type almost complex structure, and
sufficiently small scale. Exactness is not silently treated as a no-escape
proof.

Eighteen hostile guard deletions are rejected, including analytic-guard,
orientation, face, endpoint, authority, (q_3), filtration, and labeling
attacks. The final atlas is independently checked as a connected typed object
with (258) nodes, (508) edges, (139) higher cells, and (118) residuals;
the grammar retains (271) productions, with search, candidate, source
transfer, and proof authority still distinct.

> **Freeze evidence, not ontology.**
