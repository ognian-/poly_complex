# Stable direct-sum factorization has a proof fibre

Status: general type-A theorem, with an exact bounded audit at Work 2057.

For permutations `u in S_a` and `v in S_b`, the stable repair left open by
Work 1997 is exact:

\[
F_{u\oplus v}=F_uF_v.
\]

This is not inferred from the ordinary Schubert polynomial.  The simple
reflections in a reduced word for `u` have addresses below `a`; those for
`v`, shifted by `a`, have addresses above `a`.  The missing reflection `a`
separates the blocks, so the two alphabets commute.  Projecting a reduced word
of `u direct-sum v` onto the two alphabets recovers a pair of reduced words,
and every order-preserving shuffle gives the inverse.  The usual
P-partition/compatible-sequence shuffle lemma then multiplies their Stanley
symmetric-function enumerators.

The certificate constructs this addressed proof fibre on all 28 previously
studied `S2/S3` block pairs and independently checks the four-variable
truncations.  All factor.  At the same time, the 18 known ordinary Schubert
counterexamples—including `id_2 direct-sum 21`—remain counterexamples.  Thus
stabilization repairs the coefficient coordinates without pretending that
the flag-prefix coordinates factor.

The proof is general for symmetric groups; the computation is only its finite
audit.  No arbitrary-Coxeter extension is claimed.

Evidence: [proof-fibre certificate](evidence/Stanley-direct-sum-proof-fibration-v1.json).
