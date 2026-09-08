# Nonlinear EML transitions form a graded jet tower

Status: exact formal Taylor calculation through total order four at Work 2082.

For the branch-addressed nonlinear macro

\[
N_n(x,y)=e^x-\Log(e^x-\log y-2\pi i n),
\]

write

\[
g^{(r)}_{n,t}=j^rN_{n+t}-j^rN_n.
\]

The transition germs form an action cocycle at every tested level:

\[
g^{(r)}_{n,t}+g^{(r)}_{n+t,u}=g^{(r)}_{n,t+u},
\qquad 0\le r\le4.
\tag{EJ.82.1}
\]

Moreover the truncations commute with transition.  Thus there is a genuine
residual tower

\[
j^4\longrightarrow j^3\longrightarrow j^2\longrightarrow j^1
\longrightarrow j^0,
\tag{EJ.82.2}
\]

whose successive kernel has the `r+1` bivariate coefficients of homogeneous
degree `r`.  The fundamental deck step is visible in every homogeneous layer
through degree four, rather than only in the value, gradient, and Hessian.

The audit uses a truncated bivariate Taylor algebra, not finite differences.
It checks 900 orderwise cocycle equations on 180 guarded composition panels.
In doing so it finds and repairs one local sign error in the earlier closed
two-jet display.  With

\[
A=e^x-\log y-2\pi i n,
\]

the correct coordinate is

\[
\partial_{yy}N_n=-\frac1{y^2A}+\frac1{y^2A^2},
\tag{EJ.82.3}
\]

not the earlier expression with two minus signs.  The other five coordinates
agree exactly.  This does not affect the old nonlinear-seam conclusion or
the telescoping cocycle theorem, both of which have unchanged witnesses, but
the old `yy` values are superseded by (EJ.82.3).

This strengthens EML as a compositional response object: the higher layers
are coherent residuals of one transition germ.  It does **not** turn a finite
jet into a global scalar branch, nor does it assert convergence of the
infinite Taylor tower.

Evidence: [higher-jet certificate](evidence/nonlinear-EML-higher-jet-tower-v1.json).
