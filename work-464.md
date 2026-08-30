# Work 464 — the stable-choice resolution theorem

Status: complete. Date: 2026-08-30.

## Outcome

The campaign earns an attractor-fold theorem, but its intrinsic name is the
**stable-choice resolution criterion**.

Let `K` be a nonempty finite cellular choice fiber.  Its vertices are declared
representations, proofs, or choices of one semantic object; its higher cells
are declared comparisons and coherences.  Over the rational cellular chains,
send every vertex to the semantic point:

\[
\epsilon:C_*(K;\mathbb Q)\longrightarrow\mathbb Q.
\]

Then

\[
\boxed{
\epsilon\text{ is a quasi-isomorphism and admits a special deformation
retract}
\iff
\widetilde H_*(K;\mathbb Q)=0.}
\]

The forward direction is immediate from homology invariance.  For the reverse
direction, finite-dimensional rational chain groups split as

\[
C_n=B_n\oplus H_n\oplus L_n,
\qquad d:L_n\stackrel{\sim}{\longrightarrow}B_{n-1}.
\]

The inverse on each boundary summand is the contraction; it is zero on the
homology and lifting summands.  This gives

\[
d h+h d=1-i\epsilon,qquad
\epsilon i=1,qquad h i=0,qquad h^2=0.
\]

The executable constructs this split contraction exactly over `Q` for every
eligible panel rather than merely checking Betti numbers.

## Obstruction dictionary

The reduced homology records exactly where semantic normalization lacks a
coherent choice resolution:

| obstruction | meaning |
|---|---|
| `H~0` | disconnected, uncompared stable alternatives |
| `H1` | a loop of alternative paths without a comparison filler |
| `H2` | parallel comparison fillers without a coherence between them |
| higher `Hn` | the corresponding unresolved coherence degree |

The exact campaign panels verify the dictionary:

~~~text
two disconnected choices                   H~ = (1)
open directed cycle                        H~ = (0,1)
cycle + one declared 2-cell                H~ = (0,0,0)
two parallel 2-cell fillers                H~ = (0,0,1)
fillers + one declared 3-cell              H~ = (0,0,0,0)
pairwise-only choice nerve                 H~ = (0,1)
jointly filled nerve                       H~ = (0,0,0).
~~~

The same sequence is independently realized by the ETP proof fiber.  A
`rewrite:2` kills the degree-one proof-path obstruction; a `rewrite:3` kills
the degree-two filler obstruction.  Equality of endpoints creates neither.

## Nested attractor fold

Suppose a supplied transient basin retracts onto the choice fiber by
`(q,j,H_q)`, and the choice fiber passes the criterion with contraction
`(r,s,h)`.  Then the semantic release is the nested fold

\[
P=rq,qquad I=js,qquad H=H_q+j h q.
\]

The executable fixture collapses a transient leaf onto the Work2-style
compatible-choice `V`, then collapses that `V` to the semantic point.  It
checks every special-retract equation and the degreewise split

\[
\ker(rq)=\ker q\oplus j(\ker r).
\]

Thus transient history and stable-choice ambiguity remain distinguishable
even after both are contracted.

## Consequences and boundaries

- The Work2 local `child -> joint <- parent` fiber is contractible and passes
  the criterion.  The global Work2 result remains undecided because its
  cross-frame incidence was not exported.
- Five isolated EML terminal implementations have a four-dimensional
  reduced `H0` obstruction.  Restoring their certified common-source compiler
  arrows makes a five-armed tree and supplies an explicit semantic
  contraction.  Policy still chooses an implementation; semantic folding
  merely retains the proof that all came from the same operation.
- The cycle, disk, and two-face panels have the same directed one-skeleton
  and terminal SCC but different obstruction degrees.  SCCs cannot certify
  the fold.
- Weighted paths are not automatically a same-semantic choice fiber: their
  individual Boolean, tropical, probability, or amplitude contributions may
  differ and are combined by a typed fold.
- Equal zeta functions or spectra likewise do not infer a comparison cell;
  the Work 463 `RS/SR` factorization is the supplied adapter evidence.

No Conley index is promoted.  Dynamics alone supplies neither the comparison
cells nor the basin contraction.  What is promoted is the rational
stable-choice resolution pattern: declared cells expose a graded obstruction,
and supplied contractions compose by the already established nested-fold
law.

~~~text
report  Coh_poly/work464-stable-choice-resolution-theorem/v1
digest  2e0a23aff83f458f99ad0229d157b3f9267d5353d954469af23497575eb92bd2
~~~

> **Freeze evidence, not ontology.**
