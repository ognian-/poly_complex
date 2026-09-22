# Selected anti-plane second response on a signed-Fermat octic

On the smooth signed-Fermat fourfold
\[
F=x^8-y^8+s^8-u^8+t^8-w^8=0\subset\mathbf P^5,
\]
let \(P_\pm=(x=\pm y,s=u,t=w)\) and \(\alpha=[P_+]-[P_-]\).
This is a smooth member of the Theory 240 split-octic collision family after
constant complex rescaling of the two untouched binary pairs. The calculation
varies the *octic moduli*, not the collision parameter.

The three directions \(v_h=x^5y h(s,t)\),
\(h\in W=\operatorname{Sym}^2\langle s,t\rangle\), lie in the anti-class
first-IVHS kernel and are independent modulo the ordered pair-plane
incidence tangent. The latter assertion follows by restricting to either
plane: \(v_h|_{P_\pm}=\pm y^6h(s,t)\), which cannot be produced by motion of
the three linear equations of the plane. Theory 241 computes the tangent
excess to be three-dimensional, so these give a complement *on this fibre*.

Five pole-two period sections, indexed by \(a=0,\ldots,4\), have numerators
\(P_a=(x^2-y^2)s^{6-a}t^{a+2}\). Their first derivatives vanish for every
ambient octic direction because the associated polynomial \(P_\alpha\)
satisfies \(P_\alpha P_a=0\) in the fixed Jacobian ring. The second
derivative must nevertheless be evaluated using Griffiths pole reduction,
not by multiplying in that fixed quotient. After a common nonzero primitive
period normalization \(C\), exact reduction gives
\[
\partial_{v_h}\partial_{v_k}f_a=512C\,[s^at^{4-a}](hk).
\]
For columns \((s^2,s^2),(s^2,st),(s^2,t^2),(st,st),(st,t^2),(t^2,t^2)\),
the matrix divided by \(512C\) is
\[
\begin{pmatrix}
0&0&0&0&0&1\\
0&0&0&0&1&0\\
0&0&1&1&0&0\\
0&1&0&0&0&0\\
1&0&0&0&0&0
\end{pmatrix},
\]
of rank five. Its only symmetric-tensor kernel is the Veronese relation
\((s^2)\odot(t^2)-(st)\odot(st)\). On diagonal inputs
\(h=A s^2+B st+C t^2\), the five independent quadratic obstructions form
\[
I_2=(A^2,AB,B^2+2AC,BC,C^2).
\]
The radical is \((A,B,C)\). The *pure-complement quadratic model* has
quotient basis \(1,A,B,C,AC\), length five and Hilbert function \((1,3,1)\).
Every nonzero pure \(W\) direction is therefore obstructed to second
order, even allowing arbitrary second-order acceleration in ambient octic
moduli: all five test sections annihilate first-order corrections.

This is a receiver-local theorem, not a determination of the full Hodge
scheme. In particular, mixed Hessian terms between \(W\) and the fourteen
pair-incidence tangent directions have not been calculated. A vector with
a nonzero \(W\) component plus an incidence component is *not* covered by
the pure-direction conclusion. The length-five model is not asserted to be
the complete local ring of the Hodge locus.

The hand reconstruction, exact rational checker, and hostile controls are
in [the staged proof packet](theory242-hessian-candidate.md) and
[checker](theory242-hessian-candidate.py). The independent geometric control
is the *sum* of planes: \(g_6h\) produces an actual moving quadric on their
common \(\mathbf P^3\), and its corresponding second response vanishes.
The fixed-Jacobian false-zero test is also explicit in the checker.

**Authority:** the displayed selected-fibre second-response calculation is
proved by Griffiths reduction and independently checked over \(\mathbb Q\).
Its period normalization is deliberately not fixed. No arbitrary Hodge
class, replacement cycle, global smooth-family transport, or proof of the
classical Hodge conjecture follows.
