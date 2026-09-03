# Work 984 — the universal residual is a cofiber; metrics and norms realize it conditionally

Status: complete. Date: 2026-09-03.

The coefficient-sensitive experiment is
[apoly/cofiber_norm_tate_residual.py](apoly/cofiber_norm_tate_residual.py),
with frozen evidence in
[evidence/cofiber-norm-Tate-residual-v1.json](evidence/cofiber-norm-Tate-residual-v1.json).

## Result

The residual-Gram theorem has a clean module boundary. For a finite free
module with a declared symmetric pairing, an invertible restricted Gram
matrix gives a self-adjoint idempotent and realizes the quotient as an
orthogonal residual. Without split nondegeneracy, the cofiber remains
canonical but the orthogonal realization need not exist.

The example \(2\mathbb Z\subset\mathbb Z\) is decisive: its cofiber is
\(\mathbb Z/2\), while rationalizing and projecting onto the rational span
collapses the residual to zero. Conversely, a direct summand can still be
isotropic in characteristics two or five, so module splitting alone is not a
metric splitting.

For finite group actions the analogous residual is the kernel/cokernel of the
norm \(M_G\to M^G\). Fourteen exact panels show that this map is an
isomorphism when the group order is invertible. In bad characteristic the
Tate residual is nonzero for trivial modules but vanishes for regular modules.
Thus \(p\mid |G|\) marks a danger regime, not the complete obstruction;
projectivity and the actual action matter.

This gives the grammar a stronger production: preserve the cofiber first,
and add orthogonal or Reynolds realizations only when their guards are earned.
