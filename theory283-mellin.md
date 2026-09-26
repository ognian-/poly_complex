# Theory283 — two opposed families and direction-dependent pinching

Working proof for independent review; automatic_promotions=0. Initially
0<a,b<1/4 and |Im L|<2pi, define the actual upward separating integral

    H(a,b;L)=1/(2pi i) integral Gamma(s)^2 Gamma(a-s)
                                   Gamma(b-s) exp(-sL) ds,
    0<Re s<min(a,b).                                      (1)

Left poles are s=-n with multiplicity2; the two right families are a+n and
b+n. At a=0 or b=0 there is a genuine opposed collision. The right-right
diagonal a=b is not by itself a pinch away from those divisors.

## 1. Actual two-variable continuation, with the cancelled diagonal retained

Move to the fixed upward line Re s=1/2. For |a|,|b|<1/4 its integral
K(a,b;L) is jointly holomorphic, also in the stated L strip: the line
contains no poles and the four gamma factors give compact-uniform vertical
decay for all finite derivatives. The standard estimate is the same scoped
[DLMF5.11](https://dlmf.nist.gov/5.11) input as Theory282.
Crossing the two right poles gives the genuine continuation

    H=K+Gamma(b-a)F(a)+Gamma(a-b)F(b),
    F(u)=Gamma(u)^2 exp(-uL).                              (2)

It agrees with (1) in its open separating region and extends meromorphically
as a germ in two parameters. The signs follow from the negative residues
of Gamma(a-s) and the rightward shift, not an unsigned pole census.
Away from a=b each term is defined; on the diagonal their SUM has the limit

    H(a,a;L)=K(a,a;L)-F'(a)-2gamma F(a)
             =K+F(a)(L-2psi(a)-2gamma).                   (3)

Thus the apparent a=b divisor in the separated residue terms is removable.
For a=0 and fixed nonzero small b, the a-pole has order2: its leading
coefficient is Gamma(b), from the first term in (2). Similarly for b=0.
The meromorphic germ has only these two local polar divisors, generically
of order2. There is no globally native separating contour at their crossing.

## 2. A source-evaluated slice exposes cancellation invisible to pole counts

At L=0, Barnes' beta integral, with the actual separating vertical line,
gives

    H(a,b;0)=Gamma(a)^2 Gamma(b)^2 / Gamma(a+b).             (4)

See [DLMF5.13.3](https://dlmf.nist.gov/5.13.E3). Substituting the line
s=c+it gives four positive real parts c,c,a-c,b-c, precisely its stated
hypotheses. Identity of meromorphic continuations extends (4); it does not
extend the original separating contour through a pole collision.

Writing Gamma(u)=Gamma(1+u)/u gives the exact local factorization

    H(a,b;0)=(a+b)/(a^2 b^2) * V(a,b),
    V=Gamma(1+a)^2 Gamma(1+b)^2 / Gamma(1+a+b), V(0,0)=1.   (5)

V is holomorphic and nonzero in a sufficiently small bidisk. The polar
axes coexist with a genuine zero divisor a+b=0. A mere count of the four
colliding integrand occurrences does not recover that divisor or the
order along a chosen approach.

In the blowup chart a=t,b=lambda*t, lambda fixed nonzero, (5) yields
t^-3(1+lambda)/lambda^2 times a unit. The same leading coefficient holds
for general fixed L by (2): the exponentials are1+O(t). For lambda!=-1
the order is3, including lambda=1 by confluence. For lambda=-1 that
leading coefficient vanishes. At L=0 the restriction H(t,-t;0) vanishes
identically as a meromorphic continuation, for t!=0 sufficiently small.
It does NOT supply a separating contour or a native filler.

## 3. The logarithmic parameter reactivates a lower-order defect

On the same anti-diagonal with general L, (2) becomes

    H(t,-t;L)=K(t,-t;L)
       +Gamma(-2t)Gamma(t)^2 exp(-tL)
       +Gamma(2t)Gamma(-t)^2 exp(tL).                     (6)

The sum is even in t. Its possible cubic leading terms cancel, and its
complete negative Laurent part is

    H(t,-t;L)=L/t^2 + holomorphic in t.                    (7)

For proof, Gamma(t)^2=t^-2-2gamma/t+O(1),
Gamma(-2t)=-(2t)^-1-gamma+O(t). Their product has leading
-1/(2t^3) and zero t^-2 coefficient. Its exponential contributes L/(2t^2).
The opposite term contributes the same amount; evenness excludes t^-1.
K is holomorphic. Therefore (7) is exact, not a fitted asymptotic.

This provides three distinct observer outcomes for the SAME opposed-pole
configuration: generic direction has order3, anti-diagonal with L!=0 has
order2, and anti-diagonal L=0 has zero value. All fail the native separating
contour test at the intersection. The retained logarithmic sheet/parameter,
divisor direction, multiplicity and pole sides are all materially relevant.

No general multivariate Fox-H classification, global collision arrangement,
monodromy from meromorphic poles, or replacement of a native contour by a
renormalized scalar is claimed. The source formula supplies only the L=0
slice; (2),(3),(7) are the independent receiver-local continuation argument.
Finite Laurent algebra and quadratures below are companions, not proofs of
the analytic estimates or of global contour topology.
