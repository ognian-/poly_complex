# Work 535 — Constructive identity-module boundary attacks

Status: complete. Date: 2026-08-31.

More than fifty attacks cover based-word errors, failed crossed-module
witnesses, cycles, basepoint and orientation mistakes, torsion, multiple
fillers, nonflat coefficients, Jordan multiplicity, observer collisions,
nonunits, disconnectedness, and serialization drift.  No theorem IM2-1
through IM2-5 fails inside its hypotheses.

## Positive discoveries

Two attacks open useful extensions.

First, contracting `g` before `f` gives the same bare typed quotient as the
declared order, provided the order of arrows inside paths is retained.  The
transport theorem can plausibly be broadened from one contraction order to
arbitrary orders on the same acyclic forest.  Coefficient composition must
still be checked before promotion.

Second, multiple fillers immediately expose the next resolution level:

\[
(\Sigma,z\Sigma):R^2\to R\Sigma
\]

is surjective but has the syzygy `(-z,1)`.  Two unit fillers therefore kill
`pi2` while creating nonzero cover `H3`.  General fillers `p_i Sigma`
replace the principal quotient by `R/(p_1,...,p_n)` and introduce the
syzygy module among the `p_i`.

## Format reopenings

The mathematical null-filler control cannot be serialized by v3 because an
empty polynomial is rejected.  This is safe but incomplete: a future
additive format should distinguish an absent cell from an explicit cell with
a nullhomotopic attaching map.

Also, v3 accepts different orders of the same Laurent support.  Semantics is
unchanged but the seal is presentation-sensitive.  A future format may
canonicalize term order; frozen v3 evidence remains untouched.

Every attack has a constructive reopening.  Cyclic forests, singular
transports, multiple fillers, and noncommutative residual groups remain
live adjacent programs, not dead ends.

> **Freeze evidence, not ontology.**
