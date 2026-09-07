# Shrinking transfers lost size into metric distortion

Status: exact metric law for the tame PL model. Date: 2026-09-07.

For Work 1737's map with (0<\delta<a<b), the derivative is piecewise
constant.  On the folded core and either collar it is

\[
 s_{\rm core}=\frac\delta a<1,qquad
 s_{\rm collar}=\frac{b-\delta}{b-a}>1.                    \tag{SMR.1}
\]

Thus shrinking the fibre does not destroy its metric information.  It moves
that information into the inverse Lipschitz cost and the collar stretch:

\[
 \operatorname{Lip}(h)=s_{\rm collar},\quad
 \operatorname{Lip}(h^{-1})=a/\delta,\quad
 \kappa(h)=s_{\rm collar}a/\delta.                         \tag{SMR.2}
\]

An exact strain observable is

\[
 \mathcal E(h)=2(b-a)(s_{\rm collar}-1)^2
              +2a(s_{\rm core}-1)^2.                       \tag{SMR.3}
\]

As the image diameter tends to zero, inverse distortion diverges.  This is a
fold residual: quotient topology forgets the original fibre diameter, while
the controlled realization records the price of forgetting it.

There is also a sharp obstruction.  An endpoint-fixing surjective
(1)-Lipschitz map (h:[-1,1]\to[-1,1]) is the identity: comparison with the
two endpoints gives (h(x)\le x) and (h(x)\ge x).  Consequently a nontrivial
interval shrink cannot be globally nonexpanding.  Hence

\[
 \boxed{\text{shrinkable}\not\Rightarrow
        \text{nonexpanding shrinking realization}.}        \tag{SMR.4}
\]

Bing's *Shrinking without lengthening*, Topology 27 (1988), 487--493,
[doi:10.1016/0040-9383(88)90027-4](https://doi.org/10.1016/0040-9383(88)90027-4),
is retained as a special geometric achievement for the Bing construction,
not converted into a general theorem about shrinkable decompositions.

Four exact scales verify (SMR.1--3).  This is the first explicit answer to the
project's earlier metric question: metric relations survive folding as a
distortion/energy residual even when literal length preservation fails.

> **Freeze evidence, not ontology.**
