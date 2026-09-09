# Why metric excess is not a global residual

Status: exact obstruction at Work 2230.

Take two coordinate systems

\[
f=(x,y),\qquad g=(x+y^2,y)
\]

with equal positive weights \((1,1)\).  They retain the same partial
coordinate class \([y]\), and their log-ratio clip and metric excess are both
identical.  Yet their valuations of the ambient polynomial \(x\) differ.

In the standard chart, \(x=f_1\), hence \(\nu_f(x)=-1\).  In the shear
chart, \(x=g_1-g_2^2\), hence

\[
\nu_g(x)=-\max(1,2)=-2.
\]

Therefore no function of

\[
(\text{retained coset face},\text{clipped weights},\text{metric excess})
\]

can reconstruct a valuation on the union of these apartments.  The missing
coordinate complement--equivalently an apartment/fibre address modulo its
stabilizer--is indispensable.

This is the desired sharp negative result.  The local theorem of Work 2229
is correct, but its address hypothesis cannot simply be deleted.  A global
residual must be groupoid-valued:

\[
R=(\text{metric excess},\text{apartment transition},\text{stabilizer data}).
\]

