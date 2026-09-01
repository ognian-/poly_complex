# Work 601 — Candidate-free CRT orientation census

Status: complete. Date: 2026-09-01.

The local/global search universe is frozen before testing its target
property. It consists of:

- rank \(d=1\);
- every modulus \(2\le N\le30\);
- every ordered pair \((a,b)\) of units in \(\mathbb Z/N\);
- restriction to every maximal prime-power CRT component of \(N\);
- quotienting only by pair exchange and simultaneous global negation.

The last clause is essential. Independent negation on separate prime-power
components is the phenomenon to be tested later, not a symmetry of the
global problem.

For a pair \((a,b)\), its frozen orbit is

\[
\{(a,b),(b,a),(-a,-b),(-b,-a)\}.
\]

The archive records every canonical orbit representative and the raw
residues of both actions on every prime-power component. It does not compute
whether those residues agree up to sign.

The census contains:

~~~text
moduli                    29
raw ordered pairs         3889
quotient objects          1111
candidate                 none
score                     none
local orientation signs   not computed
~~~

This preserves the discovery contract. Work 602 may inspect the frozen
objects using a separately declared property-only tournament, but it cannot
alter the grammar after seeing a result.

> **Freeze evidence, not ontology.**
