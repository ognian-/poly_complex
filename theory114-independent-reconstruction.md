# Theory 114 independent reconstruction

Status: clean-room pass. Date: 2026-09-10.

The standard-library checker reimplements, without importing any Theory 114
computational module:

- polynomial arithmetic for both Hilbert--Burch syzygies, all three minors,
  and all three Koszul-boundary coordinates;
- Buchberger reduction of
  \((x^2,xy-t y^2)\) to the extra leading relation \(t^2y^3\), including
  the nonzero normal forms of \(y^3\) and \(ty^3\);
- the marked Smith presentation
  \(\mathbb Q[t]\oplus\mathbb Q[t]/(t^2)\);
- the unimodular Tamme K-matrix, its full kernel, and the missing-coordinate
  hostile control;
- the nodal alternating Tor pattern and the two order-two Hodge responses;
- all source hashes, every prior Theory 114 receipt and commit, the Lean
  gate, and byte-exact answer-blind search routes.

The reconstruction confirms the finite algebraic claims.  It does not
replace the cited category theorems, compute the open K-theory defect, or
promote the marked-object span to a category equivalence.

> **Freeze evidence, not ontology.**
