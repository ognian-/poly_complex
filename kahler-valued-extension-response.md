# Valued off-diagonal extensions and harmonic reduction

Status: developing bounded-theorem notebook. Date: 2026-09-06.

## 1. Two-step extensions admit harmonic norms over the original field

Let \(K\) be any non-Archimedean field and \(Q\) a finite quiver. Consider
an exact sequence of finite-dimensional representations

\[
 0\longrightarrow A\longrightarrow E\longrightarrow B\longrightarrow0
\tag{VER.1}
\]

whose factors have harmonic diagonalizable norms and whose reductions are
semistable of the same phase. Choose any linear splitting at the vertices.
Every arrow of \(E\) then has block form

\[
 \rho_E(a)=
 \begin{pmatrix}\rho_A(a)&N_a\\0&\rho_B(a)\end{pmatrix}.
\tag{VER.2}
\]

Give \(E=A\oplus B\) the max norm

\[
 \|(u,v)\|_s=\max\{s\|u\|_A,\|v\|_B\}.
\tag{VER.3}
\]

The diagonal blocks remain non-expanding. The norm of the off-diagonal
block becomes \(s\|N_a\|\). Since there are finitely many arrows, choose

\[
 0<s\leq\min\left(1,\min_{N_a\ne0}\|N_a\|^{-1}\right).
\tag{VER.4}
\]

Then every arrow is non-expanding. Reduction of (VER.2) is still an
extension

\[
 0\longrightarrow\operatorname{Core}(A)\longrightarrow
 \operatorname{Core}(E)\longrightarrow
 \operatorname{Core}(B)\longrightarrow0.
\tag{VER.5}
\]

The semistable objects of a fixed phase in an abelian stability category
are extension-closed. Hence `Core(E)` is semistable and (VER.3) is harmonic
in the source's Definition 7.3.

### Theorem 2 (two-step nonsplit harmonic extension)

Every extension (VER.1) of two representations already carrying harmonic
norms of the same phase admits a harmonic diagonalizable norm directly over
\(K\). No spherical completeness and no splitting as representations is
required.

This is stronger than the split-polystable theorem of Work 1577: the
reduced extension need only be semistable, not polystable. It does not cover
extensions across distinct phases, infinite filtrations, or factors for
which a harmonic norm has not already been constructed.

The off-diagonal coordinate is not simply deleted. If every
\(s\|N_a\|<1\), it disappears in reduction. At equality, its initial form
survives and records a possibly nonsplit extension. Thus `Core` has a sharp
visibility wall while harmonicity persists on both sides.

> **Freeze evidence, not ontology.**

## 2. Finite extension towers form a polyhedral scaling chamber

Let

\[
 0=E_0\subset E_1\subset\cdots\subset E_r=E
\tag{VER.6}
\]

be a finite filtration by subrepresentations. Suppose every
\(F_i=E_i/E_{i-1}\) has a harmonic diagonalizable norm and all `Core(F_i)`
are semistable of one phase. Choose vector-space splittings. Arrow matrices
are block upper triangular, with blocks \(N_{ij}\colon F_j\to F_i\) for
\(i<j\).

Choose \(s_r=1\) and recursively

\[
 s_i=\min\left(1,
       \min_{j>i,\,N_{ij}\ne0}\frac{s_j}{\|N_{ij}\|}\right).
\tag{VER.7}
\]

For the norm \(\|v\|=\max_i s_i\|v_i\|_i\), every off-diagonal operator
has norm at most one. Its Core retains the filtration and has the semistable
cores of the \(F_i\) as successive quotients. Repeated extension closure
makes the full Core semistable.

### Theorem 3 (finite filtered harmonic extension)

Every finite iterated extension of already harmonic same-phase factors has a
harmonic diagonalizable norm over the original field. This includes every
finite iterated extension of the thin strongly connected blocks covered by
Work 998, and strictly contains the split sums of Work 1577.

The full set of permissible logarithmic scales is the polyhedron

\[
 \mathscr S_N=
 \{(u_i):u_i-u_j+\log\|N_{ij}\|\leq0\text{ for every }i<j\}.
\tag{VER.8}
\]

After quotienting the common scaling line, this chamber is nonempty and
contractible. Its open faces kill the corresponding off-diagonal initial
forms; an equality wall retains them in Core. Thus the valued response is
piecewise constant on faces, not a derivative. The face-labelled extension
quiver is the reconstructive residual of the fold to the underlying
semistable object.

This theorem remains conditional on harmonic norms for the factors and on a
finite same-phase filtration. It does not prove Question 6.24 for arbitrary
polystable representations by itself.

> **Freeze evidence, not ontology.**
