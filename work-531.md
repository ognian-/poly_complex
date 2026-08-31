# Work 531 — Polynomial fillers and the computed 2-type

Status: complete. Date: 2026-08-31.

A 2-cell basis change replaces `B` by `Sigma=A-B`.  The pair `(x,A)` then
cancels, proving

\[
X_{open}\simeq S^1\vee S^2.
\]

Attaching a 3-cell along `Sigma` cancels the remaining spherical pair, so

\[
X_{filled}\simeq S^1.
\]

This is a genuine change of 2-type, not merely a Betti-number change:

\[
(\pi_1,\pi_2,k)_{open}=(\mathbb Z,R,0),\qquad
(\pi_1,\pi_2,k)_{filled}=(\mathbb Z,0,0),
\]

where `R=Z[z,z^-1]`.  The `k`-invariant vanishes because the infinite
cyclic group has cohomological dimension one.

More generally, a cell attached along `p(z) Sigma` gives

\[
\boxed{\pi_2\cong R/(p),\qquad H_3(\widetilde X)=\operatorname{ann}_R(p).}
\]

Thus every nonzero `p` has cover `H3=0`, while Laurent units kill `pi2`
completely.  Nonunits retain structured alternatives:

- `p=2` gives `R/(2)`;
- `p=z-1` gives an integer class with trivial `z` action;
- `p=z+1` gives an integer class with sign action;
- powers such as `(z-1)^2` retain higher-order action information.

This is the first direct factorization-to-2-type bridge in the unified line.

There is also a sharp base-change warning.  For `p=z-1`, cover `H3` is
zero, but augmentation `z->1` makes the ordinary `d3` column zero and
creates ordinary `H3=Z`.  Tensoring coefficients does not preserve the
kernel, so ordinary homology cannot reconstruct the Laurent 2-type.

> **Freeze evidence, not ontology.**
