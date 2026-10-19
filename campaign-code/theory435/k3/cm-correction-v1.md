# Explicit CM-fibre correction to the rank-four projector

This is an additional advisory consequence of the written all-fibre Chow identity
in `derivation-v1.md`, with an independently checked rational isogeny. It is not
an assertion that matrix checks prove the geometric identity.

At `a=3`, `c=2`, the actual elliptic quotient is
`Eplus_3:N^2=U^3-30U+253/4`. There is a degree-three isogeny

\[
 E_0:y^2=x^3+1/4\longrightarrow E_{+,3},\qquad
 U=x+\frac6{x+1}-\frac3{(x+1)^2},\quad
 N=y\left(1-\frac6{(x+1)^2}+\frac6{(x+1)^3}\right).       \tag{7}
\]

The equation and `dU/N=dx/y` hold exactly. The map sends infinity to infinity,
so it is a homomorphism; its `U` coordinate has rational-function degree3 in
`x`, giving map degree3. Its kernel is infinity and
`(-1,±sqrt(-3)/2)`. It can also be derived by summing the two translated points
in the elliptic addition formula. This supplies an explicit witness for the
CM isogeny indicated by `j=-12288000`, without using the j-table as a substitute
for a map. For `beta^6=-1/4`, the isomorphism
`(X,Y)->(beta^2 X,beta^3 Y)` carries `Eomega` to `E0`. Composing gives a concrete
degree-three map `psi:Eomega->Eplus_3` over `Q(beta)`.

Let `alpha(X,Y)=(zeta3 X,Y)`, and let `Gamma0,Gamma1` be the graphs of `psi` and
`psi alpha` in `A_3=Eplus_3 x Eomega`, with the source in the second factor.
Put `F1={0} x Eomega`, `F2=Eplus x {0}`, and

\[
 D_i=[\Gamma_i]-F_1-3F_2=\Pi_*[\Gamma_i]\in CH^1(A_3)_\mathbf Q.
\]

For the exact equality with `Pi`, use pointed graphs and the elliptic projectors;
it can also be read in Picard groups. There is no ambiguity from `Pic0` on the
K3 after pushing to it. A graph has square0, meets `F1` in degree3 and `F2` in
degree1. The graphs intersect in `ker(psi(1-alpha))`, of order `3*3=9`, with
transverse tangent spaces. Hence their mixed Gram is

\[
 ((D_i,D_j))=\begin{pmatrix}-6&3\\3&-6\end{pmatrix}.
\]

Define actual divisor classes `L_i=C^t_*D_i` on `S_3`. From `CC^t=12Pi`,
projection formula and the self-adjoint Chow projector give

\[
 G=((L_i,L_j))=\begin{pmatrix}-72&36\\36&-72\end{pmatrix},\qquad
 PL_i=L_i,\qquad
 G^{-1}=\begin{pmatrix}-1/54&-1/108\\-1/108&-1/54\end{pmatrix}.
\]

Thus

\[
 e_{alg}=\sum_{i,j}(G^{-1})_{ij}\,[L_i\times L_j],\qquad
 P_T=P-e_{alg}                                                    \tag{8}
\]

are Chow idempotents. Indeed composition of the product divisors contracts their
middle intersection to `G`; this proves `e_alg^2=e_alg`. Since `P` is self-adjoint
and fixes each `L_i`, `Pe_alg=e_algP=e_alg`, proving the second idempotence.
The classes `L0,L1` span the two algebraic directions of the rank-four summand,
so `P_T` realizes the rank-two transcendental projector on this actual CM fibre.
This is a rational Chow construction; its displayed negative coefficients are
not effective cycles, and it supplies no integral primitive basis.

More generally, an explicit isogeny `psi:Eomega->Eplus_a` of degree `n` supplies
the same construction with mixed Gram `n*[[-2,1],[1,-2]]`, K3 Gram multiplied
by12, and inverse `1/(36n)*[[-2,-1],[-1,-2]]`. At `a=1/3` a degree-one isomorphism
is available after adjoining `lambda` with `lambda^6=27/4`, from
`(X,Y)->(lambda^2 X,lambda^3 Y)` to `N^2=U^3-27/4`. The all-fibre projector
therefore has an explicit algebraic correction at both tested jumping fibres.

The executable `cm_isogeny_v1.py` checks (7), a wrong-constant hostile control,
the Gram arithmetic and the matrix contraction in (8). It does not decide
global Chow identities on its own.
