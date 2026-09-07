# Independent reconstruction of the multi-level search

Status: native review complete. Date: 2026-09-07.

The checker imports no campaign mathematics.  It reconstructs the
rank-six action matrices, modular kernels, rank-two coefficient arithmetic,
orbit and trace fibres, groupoid degrees, divided logarithm/exponential,
EML translations, and coefficient connecting class from scratch.

## 1. A fourth coefficient level extends the laws

At modulus 81 the subgroup-fixed counts are

\[
 |A_2^{C_2}|=531441,
 \quad|A_2^{C_3}|=59049,
 \quad|A_2^{C_6}|=243.                                 \tag{1913.1}
\]

The scalar `C3` action on `A1` has 2,189 orbits.  Its relational trace has
1,643 singleton fibres and 546 cyclic triple fibres.  Reduction `81 -> 27`
has coarse fibre counts `3,5,9`, but stabilizer weighting again gives uniform
degree nine.  The coloured-chain ranks consequently become

\[
 \operatorname{rk}C_N=2189,qquad
 \operatorname{rk}C_{Tr}=3281,qquad
 \operatorname{rk}\partial_{\mathbb Q}=1092.           \tag{1913.2}
\]

Every cyclic relative cell still carries order-three `H0` and `H1`.

## 2. Response depth grows with precision

On the 729 principal units modulo 81, compatible divided-log prefixes have
image sizes

\[
 1,9,81,729.                                           \tag{1913.3}
\]

The first reconstructive order is three.  Truncated log and exp are mutual
inverses, including the fourth exponential term needed modulo 81.  Their
typed EML lift has 729-element bijective left and right translations and a
right identity.  This independently extends the Work 1893 quasigroup by one
coefficient level.

## 3. Carry and Bockstein share a source, not an identity

For the scalar extension `0 -> F3 -> Z/9 -> F3 -> 0`, the standard digit
section has carry `c(2,2)=1`.  In the relative-chain complex, choosing the
cycle `(1,2)` gives divided boundary `(2,2)`, whose chosen cokernel coordinate
is also one.  Thus the two constructions represent the same universal
coefficient generator after choosing a digit coordinate and chain-cycle
generator.  There is no canonical identification before those choices.

## 4. Search verdict

All 24 sealed predictions match the native outcomes, including refusals when
guards are missing.  All 30 hostile implications are rejected.  Of eight
bridge bundles, the log/exp response attachment, typed finite EML fold, and
two-precision response compatibility are exact; carry/Bockstein has the
choice-dependent comparison above; chain Mackey coherence, external dual
targets, global EML–Tambara completeness, and cross-coefficient pro
realization remain partial or open.

This successful deck measures useful candidate visibility, not search
completeness.

Evidence: [independent certificate](evidence/multilevel-independent-reconstruction-v1.json).

> **Freeze evidence, not ontology.**

