# The finite Frobenius–projection defect is exactly discarded support

Status: exact Laurent-polynomial defect theorem. Date: 2026-09-07.

Use exponent Frobenius `phi_p` and the rank-skipping projection `rho_p=tau_p`
from Work 1825.  Their two composites are

\[
 \rho_p\varphi_p=\operatorname{id},
 \qquad
 \varphi_p\rho_p=P_{p\mathbb Z}.                          \tag{1842.1}
\]

Therefore their commutator defect is

\[
 \Delta_p:=\rho_p\varphi_p-\varphi_p\rho_p
 =\operatorname{id}-P_{p\mathbb Z}                       \tag{1842.2}
\]

after identifying the two finite exponent charts.  It is precisely the
projection onto nondivisible exponent cells.  In particular,

\[
 \Delta_p^2=\Delta_p,
 \qquad \rho_p\Delta_p=0,
 \qquad \Delta_p\varphi_p=0.                              \tag{1842.3}
\]

For `p=3`, the monomial `q` is the smallest witness:
`rho phi(q)=q` while `phi rho(q)=0`.

This turns failed commutation into an explicitly retained residual rather
than a Boolean failure.  It is a finite exponent shadow of the source
paper's warning that `rho_n` does not commute with cyclotomic Frobenius.  The
spectral maps have additional actions, levels, and Tate structure and are not
identified with this model.

