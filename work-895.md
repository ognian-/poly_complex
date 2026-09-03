# Work 895 — Clean-room reconstruction admits two guarded bridges

Status: complete. Date: 2026-09-03.

The independent reconstruction is
[apoly/stratified_cleanroom_reconstruction.py](apoly/stratified_cleanroom_reconstruction.py),
with evidence in
[evidence/stratified-cleanroom-reconstruction-v1.json](evidence/stratified-cleanroom-reconstruction-v1.json).

## Linearized finite ramification

For a finite map (q:W\to O) and a field (k), let

\[
k[q]:k[W]\longrightarrow k[O],\qquad e_w\longmapsto e_{q(w)}.
\]

The target-indexed decomposition of this map proves

\[
\boxed{
\dim\ker k[q]=A(q),\qquad
\dim\operatorname{coker} k[q]=V(q).
}
\]

Indeed, a nonempty fibre of size (c) contributes the summation row
(k^c\to k), hence (c-1) kernel dimensions; an empty fibre contributes
one cokernel dimension.  Consequently the finite ramification receipt is
the Euler index

\[
A(q)-V(q)=\dim k[W]-\dim k[O].
\]

This is not merely a shared number: it is a canonical adapter from the
finite-observer lineage to an object-per-dimension two-term complex.  The
clean-room census verifies all 5,699 maps at sizes at most five over
(\mathbf F_2,\mathbf F_3,\mathbf F_5), for 17,097 exact field panels.
Weighted, zero-column, or non-field maps lie outside the theorem.

## Torsor descent through pullback

If (p:X\to B) has a fibrewise free transitive (G)-action, then for every
(f:B'\to B),

\[
X\times_B B'\longrightarrow B'
\]

is again a (G)-torsor, with
(g\cdot(x,b')=(g\cdot x,b')).  Each new fibre is literally the old fibre
over (f(b')).  The result is formal once the action, invariance, freeness,
and transitivity are supplied; uniform fibre cardinality alone is not
enough.  An exhaustive 2,964-panel cyclic census checks the construction.

This one theorem has three guarded realizations:

- Lozenge inner-curvature fibres are torsors under central translation for
  supplied full-matrix curvature candidates;
- (\mathbf F_2[t]/(t^M)\to\mathbf F_2[t]/(t^N)) fibres are torsors under
  the additive truncation kernel;
- logarithm sheets are local (\mathbf Z)-torsors, while nonzero cycle
  holonomy still blocks a global EML branch.

Thus a common structure really crosses Lozenge, the (t)-adic fold, and
EML—but only locally and only where the group action is explicit.

## Released attacks and admissions

All 26 withheld attacks are released and caught.  Of twelve blind requests,
two become new theorems, one becomes a guarded adapter, three recover
already established source laws, one remains a coefficient-sensitive sieve,
and five are held because no native comparison map exists.  In particular,
shared Euler numbers, fibre sizes, or exponent patterns do not identify
lineages by themselves.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m stratified_cleanroom_reconstruction
```

Frozen archive SHA-256:
`d83d4a310d77e2f22f9e0413f6def1b412d6362967ef1437e14f36ce3bd5e921`.
Frozen report digest:
`1daf327da8236c45bd8668bce2e52e49f34fd48dbee58e86068562e83a6cea2d`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
