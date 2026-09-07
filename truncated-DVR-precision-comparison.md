# Valued hyperfields and truncated DVRs have a diagonal precision budget

Let `H_n` retain valuation and `n` angular digits, and let
`R_N=Z_3/(3^N)` retain an `N`-digit ring residue.  On valuation stratum `v`,
the residue contains only `N-v` normalized unit digits.  Therefore

\[
 \boxed{N\ge v+n}
\]

is necessary and sufficient in the finite coordinate panel for `R_N` to
recover the `H_n` shadow.

Both directions fail without this budget.

- `9` and `36` have valuation two and distinct `H_2` units `1` and `4`, but
  agree modulo `27`; modulo `81` separates them.
- `1` and `10` have the same `H_2` class but distinct residues modulo `27`.

The objects retain different structure.  `R_N` is a finite local ring with
single-valued addition and extension data.  `H_n` retains an unbounded
valuation coordinate and fixed angular precision, with relational addition.

This exact budget explains why Lee's comparison needs quantitative depth
hypotheses.  It is not itself that categorical theorem and does not discard
its completeness, ramification, or residue-field guards.

Evidence: [precision certificate](evidence/truncated-DVR-precision-comparison-v1.json).

> **Freeze evidence, not ontology.**
