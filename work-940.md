# Work 940 — the braided branch reaches a genuine 3-complex

Status: complete. Date: 2026-09-03.

The exact construction is [apoly/q_n_complex.py](apoly/q_n_complex.py),
with frozen evidence in [evidence/q-N-complex-v1.json](evidence/q-N-complex-v1.json).

## Result

Over

\[
\mathbf Q[q]/(q^2+q+1),
\]

take the three-step graded shift `d(e_i)=e_(i+1)` and the braided tensor
differential

\[
D(e_i\otimes e_j)=d e_i\otimes e_j+q^i e_i\otimes d e_j.
\]

The resulting nine-dimensional object satisfies

\[
D^3=0\qquad\text{but}\qquad D^2\ne0.
\]

Both amplitude quotients `ker(D^a)/im(D^(3-a))` are computed exactly over
the cyclotomic field.  This realizes the rank-skip idea as actual algebra,
not as terminology borrowed from chain complexes.

Three controls delimit the discovery.  The ordinary two-step Koszul tensor
still has `D^2=0`; removing the q-braiding makes the length-three tensor have
`D^3 != 0`; and a four-step local shift shows that `q^3=1` alone does not
force nilpotence.  The ordinary chain and braided N-complex branches are
therefore adjacent but must remain typed separately.

This follows the q-homological direction introduced by Kapranov's
[On the q-analog of homological algebra](https://arxiv.org/abs/q-alg/9611005),
while the finite witness and its negative controls are checked here from
first principles.

> **Freeze evidence, not ontology.**
