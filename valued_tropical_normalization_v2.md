# Valued tropical normalization v2

Status: specified and exactly implemented. Date: 2026-09-07.

A valued term is a quadruple

\[
 (\alpha,c,\nu(c),\bar c),                                  \tag{VTN.1}
\]

where \(\alpha\in\mathbb Z_{\ge0}^n\), \(c\) is an exact
coefficient when available, \(\nu(c)\in\mathbb Q\), and \(\bar c\ne0\) is
its residue after removing the valuation.  Terms of equal exponent are
collected before their valuation and residue are trusted.

For integer polynomials used in Newton factorization tests, v2 additionally:

1. rejects the zero polynomial as factorization evidence;
2. removes the positive gcd of coefficients;
3. removes the coordinatewise common monomial factor;
4. retains the removed content, monomial, coefficient signs, and variable
   order in the certificate.

Only the resulting primitive Laurent-normalized support may feed the safe
one-way statement "Minkowski indecomposable obstructs a nonmonomial
factorization."  Constants and monomials are classified separately.

This version leaves `apoly/tropical.py` and the exact trivial-valuation class
in `apoly/newton.py` unchanged.  It adds coefficient valuation and residue
data rather than retroactively changing old semantics.

> **Freeze evidence, not ontology.**
