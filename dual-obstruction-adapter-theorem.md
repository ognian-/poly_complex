# Guarded dual-obstruction adapter theorem

Status: proved for finite cone maps and finite-dimensional Hilbert operators.
Date: 2026-09-06.

Hall witnesses and analytic cokernel witnesses admit one useful *interface*,
but not one semantics.  The common packet is

\[
 \mathfrak O=(P,C,b;\lambda,\ P^*\lambda,
 \langle\lambda,b\rangle,\mu,\text{variance},\Gamma).
\tag{DO.1}
\]

The guard \(\Gamma\) determines how its fields are interpreted.

## Three modes

### Cone separation

For \(P(C)\), a witness satisfies

\[
 P^*\lambda\in C^\vee,qquad \langle\lambda,b\rangle<0.
\tag{DO.2}
\]

Its pullback is generally nonzero; positivity, not annihilation, is the
condition.

### Exact cokernel

For a linear operator \(D:X\to Y\), an exact cokernel witness satisfies

\[
 D^*\lambda=0,qquad\lambda\ne0.
\tag{DO.3}
\]

There is no cone or Hall cut unless one is supplied independently.

### Quantitative near cokernel

For \(\|\lambda\|=1\), put

\[
 \eta=\|D^*\lambda\|.
\tag{DO.4}
\]

If \(DQ=I_Y\), then

\[
 1=\|Q^*D^*\lambda\|\le\|Q\|\eta,
 \qquad\boxed{\|Q\|\ge\eta^{-1}.}
\tag{DO.5}
\]

A near-kernel vector for \(D\) is represented by the same packet only after
switching variance and viewing it as a near-cokernel witness for \(D^*\).

## Exact nonidentification

For the three-edge Hall control, the violated set is \(S=\{0\}\).  The
covector

\[
 \lambda=(-1,0;1,0)
\]

has target pairing \(-1/3\), while its edge pullback is

\[
 A_G^*\lambda=(0,1,0)\ge0.
\]

It is a valid cone separator and is visibly not a cokernel vector.  By
contrast, \(D=\operatorname{diag}(1,0)\) has exact cokernel vector \(e_2\),
but this datum contains no admissibility cone.

For \(D_n=\operatorname{diag}(1,1/n)\), \(e_2\) has residual \(1/n\), and
the exact inverse norm is \(n\), attaining (DO.5) for every
\(2\le n\le20\).

The adapter is therefore valuable for search: both phenomena can request a
dual covector, pullback residual, and quantitative strength.  A type checker
must still refuse these invalid conversions:

- nonnegative pullback \(\Rightarrow\) zero pullback;
- a Hall cut \(\Rightarrow\) Fredholm cokernel;
- a near-kernel \(\Rightarrow\) near-cokernel without adjoint/variance; or
- a finite matrix singular-value bound \(\Rightarrow\) a selected painted
  family estimate.

> **Freeze evidence, not ontology.**
