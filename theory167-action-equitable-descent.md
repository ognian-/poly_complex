# Symmetrized equitable descent

Claim 167.16.  Although individual named letters do not descend, their
primewise sums descend exactly as linear operators.  On exponent state
(mathbf a), the summed add and remove multiplicities in coordinate (i)
are

\[
   e_i-a_i,\qquad a_i,
\]

respectively.  For the uniform average over all (2k) named add/remove
letters, these become ((e_i-a_i)/(2k)) and (a_i/(2k)).

The reason is fibrewise and independent of labels: every subset of count
(a_i) omits exactly (e_i-a_i) named occurrences and contains exactly
(a_i).  Thus the total transition weight into every target count block is
constant on a source fibre.  With

\[
  m(\mathbf a)=\prod_i {e_i\choose a_i},
\]

the adjacent weights satisfy detailed balance

\[
 m(\mathbf a)(e_i-a_i)
 =m(\mathbf a+\epsilon_i)(a_i+1).
\]

This is equitable or lumpable **linear** descent.  It neither repairs the
failed definedness square for a named letter nor identifies labelled states.
The checker verifies it row by row for (12,18,30,36), retaining the prime
address of each coordinate.

> **Freeze evidence, not ontology.**
