# Quadratic stationary-fold theorem

Status: proved for diagonal quadratic forms over odd prime fields.
Date: 2026-09-05.

Let $A$ be diagonal symmetric on $X=\mathbb F_q^n$, let $b\in X^*$, and
fix a nontrivial additive character $\psi$.  Then

\[
Z(A,b)=\sum_{x\in X}\psi\!\left(\tfrac12x^TAx+b^Tx\right).
\tag{1}
\]

Write $E=\ker A$.  If $b|_E\ne0$, summing along an $E$-direction is a
nontrivial character sum and $Z(A,b)=0$.  If $b|_E=0$, the phase descends to
$X/E$ and

\[
Z(A,b)=q^{\dim E}Z(\bar A,\bar b).
\tag{2}
\]

Thus the zero-mode space is exactly trajectory excess, and $q^{-\dim E}$ is
the forced unit-pushforward normalization.  For $b=0$ and nondegenerate
$\bar A$, the remaining Gauss phase is governed by the square class of
$\det\bar A$.

This is the first exact stationary-phase pressure test on the derived fold,
but it also finds a strict residual.  Two forms with the same determinant and
excess can have different $b$ and hence different phase.  The carrier needed
for oscillatory semantics is therefore

\[
(\text{derived critical complex},\det,\psi,b,\text{measure}),
\]

not determinant and excess alone.  No continuum measure, infinite-dimensional
path integral, or asymptotic stationary-phase theorem is claimed.

> **Freeze evidence, not ontology.**
