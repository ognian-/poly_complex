# Derived nested-excess sequence theorem

Status: proved for finite-dimensional Lagrangian relations over fields.
Date: 2026-09-05.

Let

\[
B\subset C\subset D
\]

be a boundary flag. Put (W_1=D\setminus C), (W_2=C\setminus B), and
let (E_{D,C},E_{C,B},E_{D,B}) be the invisible-potential excess spaces of
the corresponding coisotropic reductions.

## Theorem

Projection from the original boundary to (C) gives a natural short exact
sequence

\[
0\longrightarrow E_{D,C}\longrightarrow E_{D,B}
\longrightarrow E_{C,B}\longrightarrow0.
\tag{1}
\]

Dualizing gives the degree-one obstruction sequence

\[
0\longrightarrow E_{C,B}^*\longrightarrow E_{D,B}^*
\longrightarrow E_{D,C}^*\longrightarrow0.
\tag{2}
\]

Thus the familiar dimension law

\[
e_{D,B}=e_{D,C}+e_{C,B}
\tag{3}
\]

is the rank shadow of an actual extension, not an isolated count. The
determinant functor supplies the canonical ordered associator

\[
\det E_{D,B}\cong
\det E_{D,C}\otimes\det E_{C,B}.
\tag{4}
\]

## Proof

An element of (E_{D,B}) is a vector of the original relation supported
only on potentials in (W_1\oplus W_2), with every current zero. Its
projection to (C) is supported only on (W_2) potentials and hence lies in
(E_{C,B}). The kernel consists precisely of vectors supported only on
(W_1), which is (E_{D,C}).

For surjectivity, take an element of (E_{C,B}). By definition it has a lift
through the first trajectory space. That lift has zero currents on (W_1),
and its projected currents and retained coordinates are all zero; therefore
it is supported only on (W_1\oplus W_2) potentials and lies in (E_{D,B}).
This proves (1). Equation (2) uses finite-dimensional field duality, and
(3)--(4) follow from exactness.

The extension need not split canonically. A chosen splitting is an
elimination history; the exact sequence and determinant isomorphism do not
choose one. Over a ring, dual exactness and determinant functoriality require
perfectness and projectivity, with Tor retained at base change.

> **Freeze evidence, not ontology.**
