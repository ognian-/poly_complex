# Theory 239 synthesis: the split-family Hodge bridge and its wall

Theory 239 does not prove the classical Hodge conjecture. It does make the
split-octic result substantially more geometric and identifies the first
global obstruction exactly.

On the smooth ordered-root separated-variable octic family, the 343
difference-of-plane cycles are relative algebraic cycles. Their Betti classes
are locally constant, their algebraic de Rham classes are horizontal, and
their Gram form is

\[
64(I_7+J_7)^{\otimes 3}.
\]

The resulting rank-343 lattice descends equivariantly through the
\(S_8^3\) root action to the unordered split family. It does **not** become a
global labelled basis: the triple augmentation representation has no nonzero
\(S_8^3\)-invariant, and the full root monodromy recorded in Theory 233 makes
this the vanishing of \(H^0(B_{\mathrm{unord}},L_\mathbb Q)\). On a
very-general complex split fibre, however, the named
same-object cycle-class map

\[
\mathrm{CH}^2_{\mathrm{explicit}}(X)_\mathbb Q
\longrightarrow H^4_{\mathrm{prim}}(X,\mathbb Q(2))
\]

is an isomorphism between two 343-dimensional spaces. Its comparison is
\(H_B^4(X,\mathbb Q(2))\otimes_\mathbb Q\mathbb C\cong
H_{\mathrm{dR}}^4(X/\mathbb C)\), with the \((2\pi i)^2\) normalization
retained, and commutes generatorwise. Adding \(h^2\) gives the 344-dimensional
full middle rational Hodge span on this restricted locus.

This target-exhaustion step has **mixed exact/source authority**. Theory 233
and Theory 239 compute the nonzero Gram determinant and hence the injection of
the 343 named plane-cycle classes. The pinned primary-source corollary in
arXiv:2609.03784v1 supplies primitive rational Hodge rank 343 on the same
very-general split fibre. This campaign does not independently reconstruct
that paper's Hodge-locus and reduced-Burau proof.

The obstruction is equally concrete. A fixed plane imposes 45 independent
linear conditions on an octic form, while \(\operatorname{Gr}(3,6)\) has
dimension 9. Hence octics containing a plane occupy a locus of codimension at
least

\[
1286-((1287-45-1)+9)=36.
\]

Thus the literal 512 plane supports cannot simply be carried to a generic
octic. This does not refute other algebraic cycles. It says that the next
global step must manufacture replacement cycles, a proper relative
correspondence, or a different Hodge-locus mechanism.

The 32-paper corpus added guarded machinery around that boundary: a
normal-function rank wall, coefficient-compatible derived Bott--Chern blow-up
comparison, local nearby traces, restricted transposition monodromy, Schubert
mixed-Hodge-module formulas, flag Hodge atoms, an intrinsic span cokernel, and
an effective-but-nonmovable separator. None supplies the missing nonsplit
octic cycle. The bounded search consequently exposes four honest holes:

- `RelativeChowSpecialization`;
- `GlobalOrlovFamily`;
- `AdmissibleHigherChowCycle`;
- `ProperRelativeCycleCorrespondence`.

All 49 retained routes and three macro proposals were adjudicated. Ten Lean
theorems and a separate reconstruction certify the finite arithmetic kernels,
not the source-level geometry. The benchmark result is therefore three strict
but bounded advances, zero hard discharges, and zero automatic promotions.

The detailed machine-readable statement is
[theory239-synthesis.json](theory239-synthesis.json), and the authority audit
is [theory239-review.json](theory239-review.json).
