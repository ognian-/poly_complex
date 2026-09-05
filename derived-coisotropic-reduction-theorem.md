# Derived coisotropic reduction theorem

Status: proved for finite-dimensional Lagrangian relations over fields.
Date: 2026-09-05.

Let (R\subset T^*(U\oplus W)) be Lagrangian. Folding away (W) imposes
zero current on (W). Write

\[
d_W:R\longrightarrow W^*,\qquad
d_W(u,w;j_U,j_W)=j_W.
\tag{1}
\]

The derived reduction complex is

\[
C_W(R)=[R\xrightarrow{d_W}W^*].
\tag{2}
\]

Its degree-zero cycles are the trajectory space

\[
T_W=\ker d_W.
\]

Projection to retained coordinates has image the ordinary coisotropic
reduction (R_U) and kernel

\[
E_W=R\cap(W\oplus0),
\]

where (W) is embedded as forgotten potential with every other coordinate
zero. Hence

\[
0\to E_W\to H^0(C_W(R))\to R_U\to0.
\tag{3}
\]

Lagrangian isotropy identifies

\[
H^1(C_W(R))=\operatorname{coker}d_W\cong E_W^*.
\tag{4}
\]

Thus trajectory excess occurs as a dual pair: invisible potential cycles in
the trajectory projection and unsatisfied current constraints in degree one.
In particular,

\[
\dim E_W=\dim\operatorname{coker}d_W.
\tag{5}
\]

## Proof

The descriptions of (T_W), (R_U), and (E_W) follow directly from the
constraint and projection. A forgotten potential (w\in W) lies in (E_W)
exactly when ((0,w;0,0)\in R). Isotropy then says

\[
\langle j_W,w\rangle=0
\]

for every relation vector, so (E_W\subset(\operatorname{im}d_W)^\perp).
Conversely, the Lagrangian dimension formula gives

\[
\dim E_W=\dim W-\operatorname{rank}d_W,
\]

which is the dimension of that annihilator. Hence equality holds, and perfect
field duality proves (4).

The fold is transverse precisely when both groups vanish. Ordinary exterior
contraction sees only this transverse face; the derived complex retains the
paired obstruction when contraction is zero but the endpoint relation
survives.

Over rings, (E_W^*\cong\operatorname{coker}d_W) requires projectivity and
saturation. Tor and Ext corrections are deferred rather than suppressed.

> **Freeze evidence, not ontology.**
