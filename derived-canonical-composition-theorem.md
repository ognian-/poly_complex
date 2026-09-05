# Derived canonical composition theorem

Status: proved for finite-dimensional linear symplectic spaces over fields.
Date: 2026-09-05.

Let (V_0,V_1,V_2) be finite-dimensional symplectic vector spaces and let

\[
L_{01}\subset\overline V_0\oplus V_1,
\qquad
L_{12}\subset\overline V_1\oplus V_2
\]

be Lagrangian linear relations. Define the mismatch map

\[
d:L_{01}\oplus L_{12}\longrightarrow V_1,
\qquad
d((x_0,y),(y',x_2))=y-y'.
\tag{1}
\]

## Theorem

The derived composition complex

\[
C(L_{01},L_{12})=[L_{01}\oplus L_{12}\xrightarrow d V_1]
\tag{2}
\]

has trajectory space (T=H^0(C)=\ker d). Endpoint projection gives

\[
0\longrightarrow E\longrightarrow T\longrightarrow
L_{12}\circ L_{01}\longrightarrow0,
\tag{3}
\]

where (E) is the space of invisible matched intermediate states. Moreover,

\[
H^1(C)=\operatorname{coker}d\cong E^*
\tag{4}
\]

through the symplectic form of (V_1). The ordinary composite is a
Lagrangian relation, while (2)--(4) retain the derived nontransversality that
its endpoint forgets.

## Proof

The kernel and endpoint sequence are definitions. An element (e\in E) is
an intermediate vector with ((0,e)\in L_{01}) and
((e,0)\in L_{12}). Lagrangian isotropy makes it symplectically orthogonal
to both intermediate projections, hence to (operatorname{im}d). Conversely,
the standard dimension formula for a pair of Lagrangian subspaces gives

\[
E=(\operatorname{im}d)^{\omega_1}.
\]

The symplectic form therefore identifies (E) with
((V_1/\operatorname{im}d)^*), proving (4). Isotropy of the endpoint follows
by adding the two Lagrangian isotropy identities; the dimension formula using
(3)--(4) makes it Lagrangian.

Coisotropic boundary folding is the special case in which (L_{12}) imposes
zero forgotten current and forgets its conjugate potential. Thus Work 1323
is not a network-only accident.

For nonlinear canonical relations, clean intersection and tangent-complex
hypotheses become substantive. No shifted-symplectic or microlocal theorem is
claimed by this linear result.

> **Freeze evidence, not ontology.**
