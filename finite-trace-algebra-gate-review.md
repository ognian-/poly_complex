# Finite trace-algebra gate review

Status: gate closed. Date: 2026-09-07.

## 1. Stable transfer packet

For a monic finite-free algebra, the gate validates the packet

\[
 (\eta,\operatorname{Tr},N,
  \text{projection},\text{base change},\text{composition},
  \text{quotient witnesses}).                             \tag{1838.1}
\]

The rank-two and biquadratic laboratories establish:

- `Tr eta=d` and the coefficient obstruction when `d` is not invertible;
- coefficient trace equals base trace tensor the identity;
- trace, norm, and multiplication commute with the tested base changes;
- direct and nested trace agree through a common-source comparison;
- trace can descend relationally before a target quotient makes it
  functional; and
- trace and norm form a two-colour ETP signature coupled by polarization and
  the characteristic relation.

## 2. New metric relation

Multiplication also defines the trace pairing

\[
 \langle x,y\rangle_{\rm tr}=\operatorname{Tr}(xy).       \tag{1838.2}
\]

In the basis `(1,t)` of `A[t]/(t^2-d)`, its Gram matrix is

\[
 G_{\rm tr}=\begin{pmatrix}2&0\\0&2d\end{pmatrix},
 \qquad\det G_{\rm tr}=4d.                                \tag{1838.3}
\]

The determinant is the discriminant of the displayed basis.  This is a
metric/residual observer of base change: modulo two in the `d=2` laboratory,
the observer squares still commute but the trace pairing vanishes and the
algebra gains a nonzero nilpotent.

Thus

\[
 \boxed{\text{value-level base change}
 \ne\text{nondegenerate residual geometry}.}              \tag{1838.4}
\]

## 3. Stacky handoff

The next gate will retain the maps, the two routes around a base-change
square, their comparison witness, isotropy acting on that witness, and the
failure of strict composition.  The finite algebra gives strict native
cells; it does not strictify the paper's possibly noncanonical homotopies.

