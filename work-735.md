# Work 735 — Independent higher-corank checker

Status: complete. Date: 2026-09-02.

All eleven reflective completions were rebuilt from raw rational definitions,
without importing the search module or reading its visibility scores.  The
checker is
[apoly/higher_corank_independent_checker.py](apoly/higher_corank_independent_checker.py),
with frozen output
[evidence/higher-corank-independent-checker-v1.json](evidence/higher-corank-independent-checker-v1.json).

The verdicts are four promotions, three deferrals, three split results, and
one rejection.

## Universal linear residual transfer

The strongest promoted theorem is a precise answer to the residual-transfer
question.  For composable linear maps

\[
V\xrightarrow{f}W\xrightarrow{g}U,
\]

restriction of \(f\) gives the short exact sequence

\[
\boxed{
0\longrightarrow\ker f
\longrightarrow\ker(gf)
\xrightarrow{\ f\ }
\ker g\cap\operatorname{im}f
\longrightarrow0.}
\tag{735.1}
\]

Surjectivity follows because every point in the intersection is \(f(x)\)
and is killed by \(g\); the kernel of the restricted map is exactly
\(\ker f\).  Thus residual transfer is universal in the linear category, but
only the part of the second residual reached by the first map transfers.  A
control has \(\dim\ker g=2\) and reached dimension one, ruling out the more
tempting replacement of the intersection by all of \(\ker g\).

## The hidden Koszul filler

The object bigrading exposes a stronger factorization bridge than reflection
stated.  Full affine wall rank gives coefficients \(\lambda_i\) with

\[
\sum_i\lambda_i h_i=1.
\tag{735.2}
\]

In the Koszul complex on the walls, let

\[
a=\sum_i\lambda_i e_i,
\qquad
z=\sum_i c_i e_i,
\qquad
d_Ka=1,quad d_Kz=0,
\]

where \(z\) is a four-wall cofactor circuit.  Then

\[
\boxed{d_K(a\wedge z)=z.}
\tag{735.3}
\]

Equation (735.3) gives an explicit factorization filler for all 446 flip
syzygies.  This sharply contrasts with Work 293's nonregular example, where
the constraint ideal did not contain one and the primitive syzygy was not a
Koszul boundary.

This promotes a contractible **internal Koszul direction**, not yet the whole
relative/internal double complex.  The latter still needs a declared relative
boundary map and a proof that it is a Koszul chain map.

## Promoted boundary and representation laws

Facet substitution is a ring homomorphism.  Consequently it commutes with
spectator multiplication and takes a wall syzygy to a boundary syzygy.  All
3,408 flip–facet squares in the six polygon fixtures commute exactly.  The
orientation of iterated residues remains a separate Koszul sign.

The independently reconstructed associahedral shells also support two new
declared ETP constructors:

- `decl/ETP/commuting-square-coherence:3/v1`;
- `decl/ETP/overlap-pentagon-coherence:3/v1`.

Their addressed boundaries are Work-732 constraint-syzygy cells, and every
square and pentagon shell in the panel validates.  Shared endpoints without a
declared shell remain inadmissible.

Guarded EML compilation also promotes cleanly to all finite jets.  If
\(f-g=0\) in the localized differential algebra on a common strong-real open
domain, every iterated derivation of \(f-g\) is zero.  The five pentagon
presentations agree through jet order four as an exact control; no raw EML
rewrite is used.

## Productive failures and deferrals

The higher-source-corank probe splits.  For a rank-\(q\) lift update,
Plücker determinants have degree at most \(q\), because no determinant term
can select more than \(q\) independent update columns.  But a genuine
target-corank-two fixture has fifteen genuinely quadratic Plücker divisors.
They are not rows of an affine wall matrix, so the old wall/Gale adapter does
not extend without a nonlinear divisor object.

The proposed Vandermonde simplex ladder is rejected by its smallest missing
case:

\[
\mathcal A_{5,2,2}\text{ has fiber }f=(1,4,4,1),
\]

a quadrilateral rather than a 2-simplex.  The tetrahedral
\(\mathcal A_{6,3,2}\) result is therefore special, not the next member of
that guessed ladder.

The all-polygon presentation-vertex pattern survives three fresh controls,
including the moment 9-gon with exactly 429 triangulation vertices, but still
lacks a universal proof.  It remains open.

A natural positive coefficient-level residue map is also deferred.  All five
pentagon presentations restrict to the same factored interval adjoint, but
five surviving monomial basis terms fail individual divisibility by the full
nonincident-wall product.  Restriction works after solving the affine
relations, not term by term in the chosen positive coordinates.

Finally, the residual Gram form transports by congruence when the ambient
metric is pulled back.  It changes if one silently resets the new coordinates
to a Euclidean metric.  This is a qualified transport law, not a canonical
metric.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import higher_corank_independent_checker as m; print(m.self_check())'

Frozen report digest:

    ca36097b8bb7868f2f537ff39a490edfe8bcf1a264742623a79cb964f01502d2

> **Freeze evidence, not ontology.**
