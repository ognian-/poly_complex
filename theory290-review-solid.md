# Theory290 independent review — native second conormal and finite checker

Reviewer: Hodge lane, at root's explicit request. Reviewed
`theory290-solid.md`, `apoly/theory290_search.py`, finite companions
`apoly/theory290_solid.py`, and `apoly/test_theory290_solid.py`, against
the inherited native laws in Theory288–289. No author files were edited.
Verdict: PASS within the written ordinary-algebraic scope. All14 tests
pass under the audited absolute launcher. No automatic promotion.

## 1. Native product reconstructed from the actual normal form

The input is the inherited ACTUAL normal form `A=L tensor_F T`, section
Psi, and isomorphism `kappa((L/F) tensor_F(T/F))=I`, not a finite rational
fixture. Its one-sided laws are
`Psi(h)ell=Psi(h ell)` and `Psi(u)Psi(h)=Psi(uh)` for ell in L,u in T.

With ux=b+a, uy=d+e and ay=r+w as in the manuscript,

    Psi(u)kappa(y,v)
      =Psi(uy)Psi(v)-Psi(uyv)
      =(d+Psi(e))Psi(v)-Psi(dv+ev)
      =d Psi(v)-Psi(dv)=kappa(d,v).

Also `kappa(x,u)=x Psi(u)-b-Psi(a)`, hence its product with kappa(y,v)
is `x kappa(d,v)-b kappa(y,v)-kappa(r,v)`. Let P:A->V be the actual
normal-tensor projection. Split dv=p+q and yv=f+g. Then

    P(x kappa(d,v))=bar(xd) tensor bar(v)-bar(x) tensor bar(q),
    P(b kappa(y,v))=bar(by) tensor bar(v)-bar(b) tensor bar(g),
    P(kappa(r,v))=bar(r) tensor bar(v).

Combining these proves EXACTLY the displayed R formula, including both
correction signs. In particular the final plus bar(b) tensor bar(g)
must not be lost. Because the intermediate product is actual and kappa
is injective, this proves independence of all field-splitting choices;
it is not an assertion that arbitrary splitting tables satisfy the laws.

For the quotient presentation, expansion of finite sums proves
`kappa(W2)=I^2` and `kappa(W3)=I^3` in both directions. Associativity
identifies left- and right-nested triple spans. Thus W3 is a genuine
stable subspace and the quotient statements follow from the isomorphism,
without an effective basis or a native nonvanishing claim.

I also independently checked the four native action formulas. Left
multiplication by ell projects x Psi(u)-Psi(xu) after splitting xu;
left multiplication by Psi(v) gives kappa(d,u) after vx=d+e. Right
multiplication by ell gives kappa(x,g) after uell=f+g. Right multiplication
by Psi(v) projects to bar(x) tensor bar(uv)-bar(b) tensor bar(v).
These agree with all four formulas in the manuscript.

If h=l+t,k=m+u, expansion of `(l+Psi(t))(m+Psi(u))` shows
`Psi(h)Psi(k)-Psi(hk)=kappa(l,u)`. Changing either decomposition by
an F-scalar does not change bar(l) tensor bar(u). This verifies f0
and all terms in the explicit H plus V/W3 multiplication. Its map to
A/I^3 is therefore a bijective algebra map, not merely an additive
normal form. The middle balancing of mu2 follows from multiplication
with an actual lift of h; changing that lift adds only I^3.

## 2. Mixed associativity signs and their hypotheses

Use associator `(xy)z-x(yz)` and keep outer actions distinct. The N
components of the four nontrivial shapes are:

    HHJ: lambda(ab,m)+mu(f(a,b),m)
                       -a lambda(b,m)-lambda(a,bm),
    JHH: rho(ma,b)+rho(m,a)b-rho(m,ab)-mu(m,f(a,b)),
    HJH: rho(am,b)+lambda(a,m)b-a rho(m,b)-lambda(a,mb),
    HHH: rho(f(a,b),c)-lambda(a,f(b,c))-delta g(a,b,c).

Setting these to zero gives exactly the manuscript's signs. One H and
two J entries give respectively the left, right, and middle H-linearity
of mu; the N/H cases give the stipulated bimodule laws. The remaining
shapes either give retained base/first-cocycle laws or vanish. Therefore
all27 shapes, normalization and bilinearity prove sufficiency, not only
necessity. The implementation checks the full multiplication on every
basis triple rather than relying on these labels alone.

The generation condition in the obstruction is essential. If lambda=0,
HHJ gives `mu(f(a,b),m)=0`. For any generator h f(a,b) k of J,

    mu(h f(a,b) k,m)=h mu(f(a,b),k m)=0.

Thus mu vanishes everywhere; its surjectivity forces N=0. For rho=0,
use JHH and `mu(m,h f(a,b) k)=mu(mh,f(a,b)) k`. These steps use the
BALANCED middle and both outer module actions, not centrality. The
inherited Theory289 identification proves generation for the retained
native cocycle beta=d_T a tensor d_L b. Its explicit elimination of a
middle coefficient shows why these values generate as an H-bimodule.

Scope clarification sent to root: the native conclusion uses that fixed
Psi/beta data, or another cocycle for which the same generation property
has actually been proved. It is not a theorem about an arbitrary
re-chosen H-section with unchecked cocycle generation. The manuscript
fixes Psi at the outset. UT3, where f=0 does not generate J, correctly
prevents dropping this hypothesis; its nonzero second layer with zero
action corrections is not a counterexample to the stated theorem.

## 3. Native representation and coefficient obstruction

For D=A/I^3, L injects since L intersect I=0. D is a RIGHT L-vector
space even though L is not central in D. Associativity gives
`a(d ell)=(ad)ell`, so left multiplication by a really belongs to
End_L(D_L). Composition has the correct order and the unit acts as the
identity. Evaluation at 1 shows its kernel is exactly I^3; conversely
I^3 kills D by definition. No finite L-dimension or splitting is used.

The finite-Q separator is also valid for nonunital maps. A nonzero map
has nonzero idempotent e=f(1) and factors unital into eBe. Restricting
to the embedded Q2 is injective, and rational scalars map to their
multiples of e. Hence this is a Q-linear injection from the uncountable,
infinite-dimensional Q-vector space Q2 into a finite-dimensional one,
which is impossible. Noncentrality of the Q2 image does not evade the
dimension argument. This leaves the infinite-dimensional right-L
regular receiver intact and does not establish W2/W3 nonzero.

## 4. Independent small associator and explicit dual inconsistency

In Q[t]/t^6 with I=(t^2), delete both action corrections but retain
the first cocycle and mu. Directly, `(t*t)*t^2=t^4`, whereas
`t*(t*t^2)=t*t^3=0` in the defective table. The associator is exactly
the basis vector t^4. I recomputed it independently through the literal
product routine, not just the returned first-associator label. No g can
affect this HHJ triple since N times J is zero.

For the finite nonintegrable example, H=Q[x,y]/(x,y)^2, J=N=H,
mu is H multiplication, and f(x,y)=x. The normalized radical-pair f
is a cocycle. Taking lambda=rho=f makes each mixed equation a direct
copy of that cocycle law. The remaining HHH target is
`f(f(a,b),c)-f(a,f(b,c))`.

For (a,b,c)=(x,y,y), its x-coordinate is1 and delta g has x-coordinate
`g(y,y)_1`, the scalar coefficient of g(y,y). For (y,y,x), the target
is0 and the same coordinate of delta g is `-g(y,y)_1`. Thus addition
gives the explicit contradiction0=1 independently of elimination.

In the actual returned linear system these are zero-based rows52 and76,
with labels `['HHH',1,2,2,1]` and `['HHH',2,2,1,1]`. The first row has
exactly one nonzero coefficient, +1 in column24; the second has -1
there and no others. Their right-hand sides are1 and0. Therefore a
dual vector with entries1 in these two positions and zero elsewhere
satisfies yA=0,yb=1. I checked these literal rows with Fraction arithmetic;
this does not rely on the solver's selected dual vector or a rank claim.

The solver's four coefficient terms were also inspected independently:
they are left action on g(b,c), minus g(ab,c), plus g(a,bc), and minus
right action on g(a,b), respectively. Its target is rho(f(a,b),c)
minus lambda(a,f(b,c)); its unit rows enforce both normalizations.
Checking mixed shapes before solving is sound because g cannot occur
in any mixed associator. A solved g is subsequently checked by full
associativity; coefficients outside the literal budget are separately
reported rather than silently accepted as executable input.

## 5. Execution, pins, and nonclaims

Executed without optimization:

    /home/ogi-agent/.local/bin/glibc-local-run \
      /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python \
      /home/ogi-agent/github/poly_complex/apoly/test_theory290_solid.py

Result:14 tests passed, reported runtime0.832s. Independent Fraction
checks returned the row52+76 dual and associator t^4 described above.
The companion also checks genuinely noncentral UT3 actions, right-action
opposite variance, no phantom second layer, invalid first cocycles,
literal rational normalization, source binding and no input mutation.

The tests certify their finite supplied tables; they do not evaluate
the actual infinite native fields. The native R presentation is supported
by the reconstruction in Section1, not by identifying a rational fixture
with A. No effective W3 membership oracle, survival of old c^2 moduloI^3,
completed/solid realization, global hard-gate solution, or automatic
atlas admission is implied. Main remains the only adjudicator.
