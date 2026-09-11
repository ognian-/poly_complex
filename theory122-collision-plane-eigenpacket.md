# Plane collision packet in vanishing cohomology

Status: native finite map with source-backed residue identification. Date: 2026-09-11.

## Theorem 122.7

Let `K_col=span(e_+-e_-)` be the kernel when the two colliding root labels are
identified. For every unchanged binary factor, Work 120's determinant map

\[
 q:A_d\longrightarrow \operatorname{Jac}(F)_{d-2}
\]

is an isomorphism: for `F=u^d+v^d` it is explicitly

\[
 q_a=d\sum_{j=0}^{d-2}a^{j+1}u^{d-2-j}v^j,qquad a^d=-1. \tag{122.8}
\]

Define

\[
 \iota:K_{col}\otimes A_d^{\otimes m}
 \longrightarrow \operatorname{Jac}(h),\qquad
 (e_+-e_-)\otimes(v_1\otimes\cdots\otimes v_m)
 \mapsto 1\otimes q(v_1)\otimes\cdots\otimes q(v_m).    \tag{122.9}
\]

Its image has multidegree `(d-2,...,d-2)`, spectral number `m-1/2`, and
monodromy eigenvalue `-1`. It is injective of rank `(d-1)^m`.

Over `F_29` at `d=7`, exact row reduction gives `rank(q)=6`, its displayed
root sum is the only relation, and for `m=1` both source and target `-1`
eigenspaces have dimension `6`. Thus (122.9) is an isomorphism in the first
nontrivial collision laboratory. The passage from the Jacobian spectral
piece to vanishing cohomology is source-backed; the map and ranks are exact.

> **Freeze evidence, not ontology.**

