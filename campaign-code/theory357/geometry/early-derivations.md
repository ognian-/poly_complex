# Theory357 geometry: receiver-local early derivations

These are advisory written constructions and exact companions, for root
adjudication. `automatic_promotions = 0`. The committed baseline is
`02a2c5802c5fcb364d11f53bdde9641db1547860`. My 20 original questions were
frozen in `original-questions-before-sources.json` before retrieval. The root's
64-question file appeared later; I then read its questions, missing producers
and proposed probes before further constructor choices. Its SHA256 is
`4fce8bb16d8e2a38d5a851adeeacfdc82dc2b4c182f13fc7941d5535d3ce9235`.
The early thimble, plane, triangle and Gale ideas preceded that later root
freeze and retain their separate prospective chronology.

## 1. An integral thimble for the stored sphere

Use the original **unramified** family
`x0*x1+x2^2=s*x3^2`. In its affine chart `x3=1`, the literal map

`Phi(a,b,c)=([a+i*b:a-i*b:c:1], s=a*a+b*b+c*c)`

embeds the closed real ball of radius `t0>0` in the total family. It obeys
the complex equation identically, its centre maps to the central vertex,
and its boundary is exactly the stored sphere in the fibre `s=t0^2`.
Orient the ball by `-da wedge db wedge dc`. The inherited first-factor
orientation of the graph sphere is negative outward orientation, so the
boundary orientation agrees, rather than differing by an unrecorded sign.

Here is a literal finite integral singular chain. Triangulate the octahedron
with vertices `+/-e1,+/-e2,+/-e3` by coning its eight oriented triangular
faces to its centre. The radial homeomorphism from that octahedron to the
unit ball is `q -> q*||q||_1/||q||_2` away from zero, extended by zero.
Compose the eight affine tetrahedra with this map, scaling by `t0`, then
with `Phi`. Their integral signs are negative outward facet signs. Every
interior face cancels literally; the boundary consists of precisely the
eight sphere triangles. No normalized-chain quotient or discarded constant
simplex is needed. The global ambient formula avoids artificial chart seams.
On the spherical boundary the inverse stored charts are
`z=(X-iY)/(1+Z)` and `xi=(X+iY)/(1-Z)`.

The source thimble passage `2609.26450/paper.tex:754-785` is a different
matching-thimble construction; it was retrieved before this check but is
not the authority for the ball. The necessary input is the stored exact
sphere in `theory355-geometry.md:236-269`.

This is a relative chain in the total family, not a chain filling delta
inside a smooth fibre: delta has self-square `-2` and is nonzero there.
On the ramified receiver `s=t^2`, the lift `t=||q||` is continuous at the
centre but not smooth there. Deck transport exchanges the two radial lifts.
If the negative lift is oriented to bound the stored `V_-t`, then
`deck_* T_+ = -T_-`. No Lagrangian three-fold, smooth central extension,
Floer object or ambient Fubini-Study transport is inferred.

## 2. A complete first Gale receiver with actual source divisors

The source proof passage is the coordinate-product construction at
`Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026/build/paper.tex:2810-2876`.
The following explicit instance and full action are independently reconstructed.

Take row planes

`P = [(1,1,1,1),(0,1,2,3)]`,
`Q = [(1,-2,1,0),(2,-3,0,1)]`.

Their bilinear pairing is zero and every two-column maximal minor of each
is nonzero. Their squared-coordinate covers are smooth elliptic curves

`E: x0^2-2*x1^2+x2^2=0, 2*x0^2-3*x1^2+x3^2=0`,
`E': sum(y_i^2)=0, y1^2+2*y2^2+3*y3^2=0`.

The diagonal pencil has four distinct discriminant points, so these smooth
complete intersections of two quadrics have genus one. A point on either
curve has at most one zero coordinate. Thus the products `z_i=x_i*y_i`
never all vanish. The actual morphism

`f:E x E' -> QF={sum(z_i^2)=0}`

is over Q and has a closed projective graph defined by the two source ideals,
the target equation and `z_i*x_j*y_j-z_j*x_i*y_i` for all pairs, with the
projective irrelevant ideals saturated. It does not require a square-root
selection or a set-theoretic replacement of the graph.

There is an actual isomorphism over Q(i)

`j:E -> E', [x] -> [x2:i*x3:i*x0:x1]`.

Both target equations vanish by the displayed source equations; the inverse
is a nonzero diagonal-permutation matrix. Its graph maps to the ruling
`L={z2=i*z0,z1=i*z3}`. On that graph the ruling coordinate is
`[x0*x2:x1*x3]`. These two quadratic sections have no common zero, so
the map to L has degree `deg O_E(2)=8`.

Let alpha and beta be the degree-one point classes pulled from E and E',
and write `h=L+L'`, `delta=L-L'=2L-h`. The map pulls back the hyperplane
line bundle to `O_E(1) exterior O_E'(1)`, so

`f*h=4alpha+4beta`, `(f*h)^2=32`, `deg f=32/h^2=16`.

It follows directly that `f_*alpha=f_*beta=2h`. The pushforward of the
actual graph is `8L`. Consequently the rational divisor

`(1/4)Graph(j) - (1/2)alpha`

pushes to the full primitive generator delta. This supplies actual source
cycles, rather than merely a cohomological rank assertion.

For the full action, the inverse image of L has two generically reduced
graph components: j and `j2=[x2:-i*x3:i*x0:-x1]`. To see this, on an open
source chart write `(x_i^2)=(t,t+1,t+2,t+3)` and
`(y_i^2)=(r+2s,-2r-3s,r,s)`. The ruling equations force
`r/s=-t/(t+1)` with nonzero linear coefficient for a general point.
The remaining signs yield exactly the two graphs, with multiplicity one.
The involution changing y1 and y3 signs has no fixed point: a fixed point
would have two zero coordinates. A fixed-point-free involution of an
elliptic curve is a translation, since a nonidentity linear part would
make `1-linear_part` a surjective isogeny and produce a fixed point.
It therefore acts trivially on H1. The two graphs have equal cohomology class.

Identify E' with E by j and choose positive symplectic bases `(a,b)` and
`(a',b')`. Then

`eta=Graph(j)-alpha-beta=ba'-ab'`,
`f*delta=4eta`, `eta^2=-2`.

In the full source basis `(alpha,aa',ab',ba',bb',beta)` and target basis
`(h,delta)`, the push and pull matrices are

```
push = [[2,0,0,0,0,2], [0,0,-2,2,0,0]]
pull = [[4,0], [0,0], [0,-4], [0,4], [0,0], [4,0]].
```

The projection formula holds against the full source/target Gram matrices,
and `push*pull=16I`. This is full rational H2 action for this first receiver.
It does not prove the source's all-parameter perfect tensor theorem,
cohomology generation in other dimensions, or rational Hodge conjectures.

## 3. A literal composite-cell elementary expansion

OAI312's cutoff/tree proof uses old and duplicated cells plus a joining
higher cell (`02-cutoffs-trees.tex:335-414`); its partial-cylinder section
retains two endpoint values and all lower common faces
(`03-partial-cylinders.tex:82-150,279-343`). Its general upper completion
can be infinite, so a finite native producer cannot simply cast that object.

For the concrete path `v0 --e01--> v1 --e12--> v2`, add a new edge e02 and
the oriented two-cell `F=-[012]`, with `dF=e02-e01-e12`. The retraction sends
e02 to `e01+e12`, F to zero, and fixes the old path. The chain homotopy
sends e02 to F and vanishes on the old edges. Thus
`dh+hd=id-inclusion*retraction` over Z in both nontrivial degrees.

This has a literal geometric realization. For barycentric coordinates
`lambda=(lambda0,lambda1,lambda2)`, put `m=min(lambda0,lambda2)` and

`H_t(lambda)=(lambda0-t*m,lambda1+2*t*m,lambda2-t*m)`.

It stays in the triangle, fixes the old two-edge path, and at t=1 retracts
onto that path. The third edge travels through the actual composite path.

The abstract integral companion for a specified old cell c adds b with
`db=dc` and w with `dw=b-c`. Set `r(b)=c,r(w)=0,h(b)=w`, fixing old cells.
This is an elementary expansion, not a method of filling an arbitrary old
cycle z. Since old homology is preserved, a nonzero old H4 or H6 class
cannot acquire a native five/seven filler through this mechanism. The
registered general ruling/ambient boundary and native realization maps
remain required. This preserves weak-globular, CW and singular-chain types.

## 4. A genuine non-permutation biquadratic CM instance

The source surface criterion is at
`The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/03-surface.tex:10-124`;
the switch combinatorics are at `02-tensors.tex:332-398`. The manuscript's
universal arithmetic/theta producer is not used here.

Let `K=Q(i,u)`, `u^2=2`, `j=i*u`, and take complete odd type functions
on the two conjugate pairs

`v1=(+,+), v2=(-,-), v3=(+,-), v4=(-,+)`.

They obey `v1+v2=v3+v4=0` and are a **non-permutation** switch.
The labels are exactly the source's `(1,1,c,c)`, not four identity labels.

Use actual elliptic curves

`Ei: y^2=x^3-x`, with `[i](x,y)=(-x,i*y)`,
`Ej: y^2=x^3+4*x^2+2*x`.

On Ej the degree-two quotient map to
`Ej': y^2=x^3-8*x^2+8*x` is
`(x,y) -> (x+4+2/x, y*(1-2/x^2))`.
The isomorphism Ej' to Ej is `(X,Y)->(-X/2,j*Y/4)`. Their composite rho
fixes the origin and pulls `dx/y` back to `j*dx/y`; hence `rho^2=[-2]`.
This gives an actual algebraic rational endomorphism, including its proper
extension at the exceptional points, rather than relying on a complex period.
For either curve let n=1 or2 and let rho denote its actual endomorphism
with differential sqrt(-n). Its rational Betti action has minimal polynomial
X^2+n. Choose a nonzero rational vector a and set b=-rho^*(a)/n. Then
`rho^*a=-n*b`, `rho^*b=a`, so the holomorphic eigenspace is generated
by `omega=a+sqrt(-n)*b`, up to a nonzero complex scalar. Put
`nu=integral_E a wedge b`; the holomorphic orientation gives nu>0 and
nu is rational. No Euclidean order, class number, integral marking, or
algebraicity of an analytic period is asserted. These are rational Betti
bases, not automatically symplectic integral bases.

Realize B1,B2 as Ei squared, and B3,B4 as Ej squared. On all four surfaces
u is the algebraic map `(P0,P1)->(P1,2P0)`. The i actions are respectively
`+[i],-[i],+rho*u/2,-rho*u/2` in End^0. They commute with u, obey the
field relations and make H1 a rank-one K-module. The product polarization
of degrees `(2,1)` makes u self-adjoint and i skew-adjoint; this retains a
positive polarization compatible with conjugation.

Let `S=Ei x Ej`. Each map `f_l:S->B_l` puts the matching elliptic factor
in the first copy and the origin in the second. These are actual algebraic
maps, whose pullbacks are rational Hodge maps. Identity-u eigenvectors
have copy weights `(1,1/u)`. With labels `(1,1,c,c)` their physical signs
are `(+,-,-,+)`. Their surface period is

`k=(-2i*nu_i)*(+2j*nu_j)=4u*nu_i*nu_j`, nonzero.

The executable exterior companion sets nu_i=nu_j=1 as a formal
normalization. The written geometric construction retains their actual
positive rational values; any analytic scalars used to name differential
forms cancel between the period and the tensor normalization.

This corrects the tentative early message's sign, which had not yet imposed
the two conjugate labels. The exact companion checks all i/u eigenlabels.

For an old/new pair of Ei define
`T=Delta-F1-F2`, `R=Graph([i])-F1-F2`.
For Ej instead use
`T=Delta-F1-F2`, `R=Graph(rho)-2F1-F2`.
Their entire classes are respectively
`T=(ba'-ab')/nu`, `R=(aa'+n*bb')/nu`, with n=1 or2. Thus
`nu*(R+epsilon*sqrt(-n)*T)=omega_epsilon*omega'_(-epsilon)`.
Here F1 is a point in the old factor and F2 a point in the new factor.
The graph rho has pure-factor components n*F1+F2, which are removed
before the displayed entire mixed class is used.
On each B_l x B_l' sum these actual divisor combinations over its four
old/new copy pairs with weights `c_r*c_s`, `c=(1,1/u)`. This gives the
entire opposite-label pure divisor class; no arbitrary Hodge projection
or universal divisor-supply claim is used.

For `A=product B_l` of dimension eight, the embedded surface image has
codimension six. Four actual divisor kernels have codimension four. Their
product has six Koszul swaps, hence positive sign. Proper pushforward to A'
has codimension `6+4-8=2` and exact class `k*t_beta`. Divide the actual
K-coefficient cycle by `k=4u*nu_i*nu_j`, then extract its four rational coefficient
parts in the basis `(1,i,u,iu)`. Each is an actual Q-coefficient Chow-cycle
combination on the fixed complex A', because every kernel term is a rational
divisor combination multiplied by a K scalar. The companion has 256 tensor
terms and four nonzero disjoint coefficient supports; these four rational
cycle classes are independent. The pure K tensor is not itself relabelled
a rational cycle. The curve maps and divisors are defined over C (in this
example algebraic number fields); Q-coefficient Chow means rational cycle
coefficients on that fixed complex variety, not descent of every map to Q.
General primitive CM types, all CM fields and the
Kuga-Satake receiver remain separate questions.

## 5. Cubic329: a useful producer criterion and a bounded plane obstruction

The exact cubic and its scroll Gram matrix are inherited pinned inputs,
not replayed smoothness claims. If an actual plane P lies on this smooth
cubic, then `h^2.P=1` and `P.P=3`: the normal exact sequence gives
`c(N_P/X)=(1+h)^3/(1+3h)=1+3h^2`. If `r=S.P` is integral, its enlarged
Gram determinant is

`det [[3,3,1],[3,7,r],[1,r,3]]=29+6r-3r^2 == 2 mod 3`.

It cannot vanish. Thus **any actual plane would enlarge V**; this does not
assert one exists or certify an additional rational Hodge vector.

For the full family of planes containing the retained directrix
`ell={x0=x1=x2=x5=0}`, substitute `(x0,x1,x2,x5)=t*(a,b,c,e)` and
`x3=u+t*d,x4=v+t*f`. The linear-t coefficients of `u^2,uv,v^2` are
`-b+2c, a-c-2e, -2a+b`. They force `a=c,b=2a,e=0`. If a=0 the third
vector lies in ell and does not span a plane. Normalize a=1 otherwise.
The coefficient of `t^2*u` is then 9, independent of d,f, so no such plane
is contained in X. This is an exact algebraic obstruction for the entire
plane-through-ell receiver, not a bounded numerical search or an obstruction
to all planes or other surface producers.

## 6. Boundary/building and actual point-prism intermediates

For the registered `g=diag(2,1,1)`, `A={a:a21,a31 even}`, and
`B={b:b12,b13 even}`, retain `phi(a)=g*a*g^-1`. On the **rational spherical
Tits building of SL3**, send every proper nonzero subspace W to gW and
every oriented flag to its image flag in increasing-dimension order.
This is an actual simplicial automorphism, commuting with every boundary
and augmentation, and is phi-equivariant. It preserves all stabilizers by
conjugation. On the real full-flag Furstenberg boundary the same map is a
smooth diffeomorphism, hence measurable and preserves the smooth measure
class. The old subgroup indices remain seven; they are not replaced by
vertex counts. The retained phase `sigma(a)=f(a)-h(phi(a)) mod 1` satisfies
`dsigma=mu-phi*omega`, so the geometric map can be equipped with the exact
old one-dimensional coefficient gauge. This does not identify g with an
automorphism of the integral lattice or prove new arithmetic rigidity.

For the prism choose `C=C_p`, a compatible cyclotomic epsilon,
`A_inf=W(O_C^flat)`, `xi=([epsilon]-1)/([epsilon^(1/p)]-1)` and
`xi_j=phi^-j(xi)`. On the **actual point** `Spf O_C`, the source diagram
(`2610.05892:172-230,551-567`) has `K=A_inf`, `N=xi^r A_inf` and divided
Frobenius denominator `phi(xi)^r`. Its finite matching conditions give
`E_(s,r)=(product xi_j)^r A_inf`; the cofiber is the two-term perfect
complex for that multiplication. Its filtration has s single-step factors.
Each generic completed branch has length r and crystalline specialization
`rho(xi_j)=p` gives `W(k)/(p^(sr))`, with length sr. For r=s=2 this is
`(2,2;4)` on a genuine named A_inf receiver, rather than a polynomial
ring being cast to A_inf. The point identification and standard prism
facts are source-premised; the finite matching and lengths are independently
reconstructed. Positive-dimensional derived cohomology, extra vertical
defect and completed tensor/infinite-limit exchange are not supplied.
