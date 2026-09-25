# Theory268 — independent audit of the interior construction

Advisory mathematical reconstruction plus exact finite checks. No atlas or
grammar writes; no Hodge-conjecture claim; `automatic_promotions=0`.
The proposal was reconstructed before reading its new implementation. The
companion JSON freezes the reviewed artifact versions and source inputs.

## Verdict and scope

The construction gives a projective semistable modification of the specified
line-interior open of the actual ramified split octic, including its 128
simple-coefficient-zero points, once the explicit Cartier-divisor gluing
argument below is included. No local counterexample was found under the
stated guards. The all-m proof and the bounded exact audit are distinct
evidence, not independent training examples.

This is not a resolution through the eight endpoints, a computation of the
joined cycle's central boundary, or a test of its survival after contraction.

## Independent chart reconstruction

Start with `UV-z^(2m)-w^(2m)+R^(2m)C(eta)=0`, over characteristic zero,
`m>=1`, and a smooth eta parameter open with no common zero of `C,C'`.
Use the normalized weighted modification of the transverse coordinates with
weights `(m,m,1,1,1)` and take the strict transform.

The z chart has equation
`uv-1-a^(2m)+b^(2m)C=0`, with `R=s*b` and s absent from the equation.
A total critical point has `u=v=a=0`; its b derivative forces
`b^(2m)C=0`, contradicting the equation. On `b=0`, a critical point would
again force `u=v=a=0`, contradicting the constant term. Thus the two central
components `s=0` and `b=0` are smooth and transverse. The w chart is symmetric.

The R chart is `uv-a^(2m)-b^(2m)+C(eta)=0`, with `R=s`. Criticality forces
`u=v=a=b=0`, then `C=C'=0`, excluded by hypothesis. In particular a simple
zero of C is harmless because differentiation in eta is required. The
counterexample `C=eta^2` genuinely leaves a singular point, so that guard
cannot be silently removed.

The U chart cover is `U=t^m,V=t^m*v,z=t*a,w=t*b,R=t*c`.
Eliminating v leaves affine coordinates `(t,a,b,c,eta)` modulo
`mu_m` with weights `(1,-1,-1,-1,0)`. The invariant base function is exactly
`R=t*c`. Every nonidentity element has no eigenvalue 1 on the first four
coordinates, so for `m>1` the quotient singular locus is their common
origin times eta. For `m=1` the chart is already smooth. The V chart is
symmetric. Their singular sections do not meet: on the U/V overlap,
`v=a^(2m)+b^(2m)-c^(2m)C` is invertible, while at the U singular section it
is zero. Likewise, an overlap with a weight-one chart forces at least one
of a,b,c nonzero.

## Fan proof, not just a determinant census

Let `e_t,e_a,e_b,e_c` be the coordinate rays in
`N=Z^4+(1/m)(1,-1,-1,-1)Z`, and put
`v_k=(k,m-k,m-k,m-k)/m`, with `v_m=e_t`.
The initial cone has normalized index m because the covolume of N is `1/m`.
In the cone `(v_(k+1),e_a,e_b,e_c)`,

```
v_k = k/(k+1) v_(k+1) + (e_a+e_b+e_c)/(k+1).
```

Every coefficient is positive: this is an interior star subdivision and
does not subdivide any old proper face. The cone of index `k+1` becomes
three cones of index one and one cone of index k. Induction produces the
final residual cone `(v_1,e_a,e_b,e_c)` and, for every `1<=k<m`, the three
side cones `(v_k,v_(k+1),e_i,e_j)` with `{i,j,l}={a,b,c}`. Their total is
`1+3(m-1)=3m-2`, all unimodular.

The integral character `chi_R=(1,0,0,1)` has value one on every new ray,
and values one,zero,zero,one on the original rays. The new rays are
therefore primitive. On every regular toric chart, R is a monomial with
exponents zero or one, giving a reduced SNC central divisor. Some final
charts have three central components; the earlier two-component statement
applies only to the unrefined smooth weight-one charts.

## Explicit projectivity and gluing

Assign standard-ray heights zero and `h(v_k)=-k(m-k)`. The supporting forms
are

```
ell_0 = -m(m-1) x_t;
ell_(k,l) = -(m-k)(m-k-1) x_t - k(k+1) x_l.
```

Each belongs to the quotient dual lattice: the two relevant coefficients
differ by `m(2k+1-m)`. At every v_j,

```
h(v_j)-ell_(k,l)(v_j) = (j-k)(j-k-1) >= 0;
h(v_j)-ell_0(v_j) = j(j-1) >= 0.
```

The inequalities on coordinate rays follow from the nonpositive
coefficients. Equalities select exactly the cones above. Thus the maximum
of these integral forms is the desired convex support function, with a
strict bend across each internal wall for `m>1`.

This function is zero on the old boundary faces. Its Cartier divisor is
supported only on the exceptional divisors over the closed quotient section.
The U- and V-chart constructions are identities away from their disjoint
sections, so they glue with the unchanged smooth-chart complement. Extend
the two exceptional Cartier divisors by zero and add them. The resulting
global line bundle is relatively ample on each target chart, hence relatively
ample; together with properness this proves projectivity of the glued
modification. This line-bundle argument is the needed replacement for an
unqualified local-projectivity assertion. Composition with the projective
normalized weighted blowup stays projective.

## One actual-octic open, not unrelated formal germs

Keep the existing smooth ramified base
`B={R^8=1-t^2/4, t+2!=0}`. On `x1=1`, `eta=x4!=0`, `x0*x3!=0`, set

```
A=x0^4+t/2;  Bq=x3^4-(t/2)*eta^4;
U=A+i*Bq;  V=A-i*Bq;  z=x2;  w=x5.
```

The inverse equations are
`x0^4=(U+V)/2-t/2` and
`x3^4=(U-V)/(2i)+(t/2)*eta^4`.
Their derivatives `4*x0^3`, `4*x3^3` are invertible on the named open.
Thus this is one étale map to the universal m=4 model after base change to B.
Pull back its single projective modification. The central point `t=2,R=0`
is unramified over the R coordinate; away from `R=0` the family is smooth.
The resulting model is semistable over B and covers all sixteen line
interiors. Its `C=1+eta^8` has eight simple roots on each interior. The
endpoint exclusion is essential because the quartic derivative vanishes
there. This does not assert an extension through those endpoints.

## Exact checks and implementation boundary

A fresh standard-library `Fraction` audit checked every final cone for
`1<=m<=100`: 14,950 cones, each of normalized determinant one. It also checked
all R pairings, every barycentric recurrence and every displayed integral
support inequality. The polynomial guard for `1+eta^8` is exact: its
derivative is `8*eta^7`, with no common root in characteristic zero.

The implementation accepts only integer `1<=m<=32`, explicitly rejects
booleans and other types, and uses exact SymPy rational arithmetic. Its
native inputs are m and the fixed fan construction, not an arbitrary
user-supplied fan or global geometric family. The finite certificate checks
strict-transform polynomial identities and the repeated-root hostile case;
it does not compute a Chow class, prove endpoint gluing, or formalize the
all-m argument in a proof assistant. Exact input versions and test execution
status are in the companion JSON.
