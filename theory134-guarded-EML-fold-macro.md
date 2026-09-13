# Guarded EML macro for a real fold

Claim 134.57. On the real line with the nonnegative square-root branch,
\[
\sqrt{x^2}=|x|.
\]
The identity passes 81 exact integer checks and exposes \(x=0\) as both discriminant and fold ramification, where the sheets \(x,-x\) coalesce. It is false as a cast to complex modulus: for \(x=i\), principal \(\sqrt{x^2}=i\ne1=|i|\).

The established EML square-root macro can therefore implement the fold only with real-domain and branch guards. It does not prove classic Hodge.

> **Freeze evidence, not ontology.**
