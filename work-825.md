# Work 825 — EML branches form a based winding lattice

Status: complete. Date: 2026-09-02.

[apoly/eml_vector_branch_lattice.py](apoly/eml_vector_branch_lattice.py)
lifts the single winding witness to a finite-rank integer lattice and projects
it through presentation constraints. Canonical evidence is in
[evidence/EML-vector-branch-lattice-v1.json](evidence/EML-vector-branch-lattice-v1.json).

## The EML–ETP bridge becomes a lattice map

For a based winding vector `w`, modulus `N`, and abelian presentation matrix
`A`, branch filling is

\[
A(w\bmod N)=0\pmod N.
\]

All 4,851 bounded winding projections commute with this map, and direct
fundamental-domain counts agree with the Smith formula through modulus 24.
Rational-power phases recover the one-dimensional annihilator law.

The projection is deliberately lossy. Distinct based windings occupy the
same finite-character fibre, and exponentiation forgets every integral
`2 pi i` logarithm shift. The empty and commutator relators also induce the
same abelian branch constraint. Consequently the common EML–ETP object is
the modular winding kernel—not the full attaching word and not the twisted
Fox complex.

This yields a useful depth separation: based branch provenance projects to
value-level character filling; specialized Fox data can then retain cellular
linearization invisible at value level. It is not automatically the ordinary
analytic Jacobian of the EML expression.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m eml_vector_branch_lattice
```

All 13 checks pass across 4,851 based winding projections and 23 complete
finite-character domains. Archive SHA-256:
`cfd23defa943f3b3e11494ad51df6232bc3361240166a5c5fecdb3f5592408aa`.
Report digest:
`ea1200a530157189007d145afcf98bf25ceab2d2e5b671acc98d9372bb39d558`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
