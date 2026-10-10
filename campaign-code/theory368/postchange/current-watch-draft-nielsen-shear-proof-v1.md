# Independent skeptical reconstruction of the Heisenberg Nielsen shear

Advisory receiver-local mathematics, independently reconstructed from the
literal group law and full tensor. Root is the only adjudicator. No Source,
index, native constructor, atlas or global publication was run or changed.
The polynomial receipt checks finite exact identities; it does not replace the
closed-form, functional-calculus or complex-geometry arguments below.

## Global descent retains a half-period connection change

Let G=R³ with multiplication

    (x,y,c)(u,v,w)=(x+u,y+v,c+w+xv),

and Γ=Z³ with that multiplication. The actual compact manifold is N=Γ\G,
with left deck action (a,b,C)·(x,y,c)=(x+a,y+b,c+C+ay).
Put f(x)=x(x+1)/2. The identity

    f(x+u)=f(x)+f(u)+xu

proves, for all real coordinates, that

    Φ(x,y,c)=(x,x+y,c+f(x))

is a group homomorphism. Its inverse is

    Φ⁻¹(X,Y,Z)=(X,Y−X,Z−f(X)).

For integer a, f(a) is integral because a(a+1) is even, including negative a.
Consequently Φ(Γ)=Γ, not merely an inclusion, and

    Φ((a,b,C)·g)=(a,a+b,C+f(a))·Φ(g).

Thus Φ descends to a smooth global diffeomorphism of the exact same N.
For A=(1,0,0), B=(0,1,0), C=(0,0,1), it sends A to AB=(1,1,1), fixes B
and fixes C. Its inverse sends A to AB⁻¹. The primitive period-one central
circle is fixed pointwise as a group parameter: Φ(g·(0,0,t))=Φ(g)·(0,0,t).
The central commutator [A,B]=C is retained. This is an actual integral
Heisenberg/loop automorphism, not a Fuchsian complexity theorem or a map of
an unspecified original81 chain receiver.

For α=dc−xdy, direct differentiation gives

    Φ*dx=dx,  Φ*dy=dx+dy,  Φ*α=α+dx/2=:α'.

Its curvature is unchanged: dα'=−dx∧dy. The connection itself changes.
On the original A-loop s↦[s,0,0], the integral of α is zero and the integral
of α' is 1/2. For the period-one unitary connection 2πiα this is a sign
change in holonomy. A circle-valued gauge over the identity base contributes
a closed differential with integral periods, so cannot remove the half-period.
Φ is not a strict contact selfmap of the old α or its old kernel; it is a
map between the explicitly pulled contact form α' and α.

The quadratic-only variant c+x²/2 fails: it sends A to (1,1,1/2), outside Γ.
The linear correction cannot be omitted because the real differential seems
more convenient. All of these assertions use the universal identities, not
a finite integer sample.

## Full tensor, inverse tensor and an explicit hostile

Write a=hℓ², b=hℓ⁻² and d=4/h, with h,ℓ>0. The admitted original metric is

    g=a dx²+b dy²+d α².

Its pulled metric is exactly

    g'=Φ*g=a dx²+b(dx+dy)²+d(α+dx/2)².

In the original coframe (dx,dy,α), its complete matrix is

    [ a+b+d/4   b   d/2 ]
    [ b         b    0  ]
    [ d/2       0    d  ].

In the coordinate coframe (dx,dy,dc), it is

    [ a+b+d/4   b−dx/2    d/2 ]
    [ b−dx/2    b+dx²    −dx  ]
    [ d/2       −dx        d  ].

Here products dx in the matrix entries mean the scalar product d·x, not a
one-form. Both determinants are abd=4h. The first matrix is Tᵀdiag(a,b,d)T
for T=[[1,0,0],[1,1,0],[1/2,0,1]], whose determinant is one; it is therefore
positive. Its inverse is

    [ 1/a     −1/a       −1/(2a)       ]
    [ −1/a    1/a+1/b     1/(2a)       ]
    [ −1/(2a) 1/(2a)      1/(4a)+1/d   ].

Let X=∂x, Y=∂y+x∂c, Z=∂c. Their pushforwards are

    Φ*_(tangent)X=X_target+Y_target+Z_target/2,
    Φ*_(tangent)Y=Y_target,  Φ*_(tangent)Z=Z_target.

The new heat operator in these actual source fields is consequently

    H_g'=−a⁻¹(X−Y−Z/2)²−b⁻¹Y²−d⁻¹Z².

All these fields have Haar divergence zero. Their noncommuting square means
the literal differential operator square; no commuting binomial expansion
is assumed. The inverse tensor and closed form give the same expression.

The constant coordinate Jacobian is one, and Φ preserves the quotient Haar
probability μ. Both metrics have Riemannian volume 2√h and normalized volume
μ. Those scalar facts would not supply an arrow by themselves: the full
pullback and actual map above do. In particular g' is not any metric of the
old fixed diagonal coframe family, since b>0 and d/2>0 give nonzero cross
entries.

There is an exact fixed-diagonal heat hostile. For f=e^(2πiy), H_g f=4π²b⁻¹f,
whereas U f=f∘Φ=e^(2πi(x+y)) and

    H_g(Uf)=4π²(a⁻¹+b⁻¹)Uf ≠ U(H_g f).

Thus U fails to self-intertwine the original fixed diagonal H_g. Since Ψ is
strictly increasing, it fails to self-intertwine that fixed-diagonal original
Gamma generator and channel as well. No comparison between old ℓ endpoints
follows from determinant, period or a Nielsen word alone.

## Closed domains and the actual original-Gamma intertwiner

Define U:L²(N,μ)_target→L²(N,μ)_source by Uf=f∘Φ. Haar preservation and the
inverse diffeomorphism make it unitary. Composition is also a normal unital
trace-preserving *isomorphism of the scalar L∞ algebra. Constants and its
actual scalar expectation E f=∫f dμ are preserved: EU=UE. Entrywise finite
matrix amplification preserves this geometric *isomorphism; it does not
identify an unspecified original81 expectation or supply missing analytic
estimates.

For a smooth target f, the full pullback tensor gives pointwise

    |d(Uf)|²_(g' inverse)=|df|²_(g inverse)∘Φ.

Integration gives equality of Dirichlet forms q_g'(Uf,Uk)=q_g(f,k).
Smooth functions are a common core, and smooth diffeomorphism composition on
the compact manifold carries the H¹ form domains bijectively. Taking closed
forms therefore gives the same identity on their whole domains, not only on
polynomial or Fourier examples. The characterization of the associated
self-adjoint positive generators by these forms yields

    U D(H_g)=D(H_g'),   H_g' U=U H_g.

Equivalently H_g'=U H_g U⁻¹. The spectral projection measures conjugate, so
for every Borel F the corresponding functional-calculus domains obey

    U D(F(H_g))=D(F(H_g')),  F(H_g')U=U F(H_g).

In particular this applies to the unchanged positive-real original exponent

    Ψ(s)=1/2 ∫₀∞e^(−z)log(1+3s/(4z²)) dz

and to every bounded channel multiplier exp(−uΨ), u≥0. Hence

    exp(−uΨ(H_g'))U=U exp(−uΨ(H_g)).

The absolute heat units, normalized probability state and primitive fibre
are explicit. No (2π)⁻² rescaling, sampler, Fox-H substitution or changed law
is introduced. Every fixed-metric spectrum, exact gap, singular-value trace
and all already proved generator-domain statements transport along this
unitary. In particular the existing full Hilbert trace-class threshold u>3
is preserved for each fixed h,ℓ>0. That follows from unitary equivalence to
the previously proved full spectrum, not from counting determinant data or
repeating its computation. It remains a Hilbert trace threshold, distinct
from τ(1)=1. Global weak-star analytic bounds remain unproved if they were
unproved at the target.

## The entire Ricci family pulls back, with two clocks still separate

For h(t)=(1+12t)^(1/3), the admitted g_ℓ(t) solves ∂t g=−2Ric(g) for all finite
t≥0. The fixed map Φ is independent of t. Pullback of the Levi-Civita
connection is torsion-free and compatible with Φ*g; uniqueness of that
connection identifies it with the source Levi-Civita connection. Curvature
and its tensor trace consequently pull back, so

    ∂t(Φ*g_ℓ(t))=Φ*(∂t g_ℓ(t))=−2Ric(Φ*g_ℓ(t)).

This proves another all-time smooth intrinsic Ricci solution with its actual
changed initial tensor. For every fixed geometric t, the same U gives the
heat/Gamma conjugacy above. Channel time u and Ricci time t remain separate.
Nothing supplies a nonautonomous Gamma law, a time-uniform ellipticity bound
at t=∞ or an intertwiner between unrelated original diagonal endpoints.

## A precise pulled carrier, and why the old holomorphic map still fails

This paragraph constructs an additional advisory receiver change. It does
not reinterpret the old fixed complex carrier retrospectively. Let q=ℓ⁻²,
τ=iq and use the previously constructed line L=O_E(p), p=(1+τ)/2, over
E=C/(Z+τZ), with unitary circle N and compact ruled carrier S. On its
punctured bundle use

    z=x+iqy,
    v=exp(s+πx²/q+2πic),  s=log||v||.

The original holomorphic multipliers are
v↦v exp(2πaz/q+πa²/q) for an integer deck a in x, with the y-period
multiplier trivial. These are the existing carrier conventions.

The unitary-circle-equivariant Φ has a global radial smooth extension Φ̃
with s fixed. In a smooth unitary local line frame this is a fibre-linear
unitary map covering (x,y)↦(x,x+y), so it extends smoothly across zero;
the reciprocal fibre frame proves extension across infinity. Thus Φ̃ is a
global smooth diffeomorphism of the underlying ruled surface, fixing both
sections as sets. It commutes with the fibre circle action.

It is not holomorphic for the old J. Its base coordinate is

    z'=x+iq(x+y)=(1+iq/2)z+(iq/2)bar(z),

whose antiholomorphic derivative is iq/2≠0. The same real shear is not
holomorphic between any two rectangular source and target complex structures:
the antiholomorphic coefficient has nonzero imaginary part q_target/2.
Changing a basis label of the old fixed J cannot cure this real obstruction.

An actual pulled complex structure J'=Φ̃*J can nevertheless be specified by
explicit local charts

    z'=x+iq(x+y),  w=v exp(πi x(x+1)).

For integer deck (a,b,C), these transform as

    z'↦z'+a+iq(a+b),
    w↦w exp(2πaz'/q+πa²/q).

The extra factor exp(πia(a+1)) is one for all integers. These transitions
are holomorphic, including the zero and reciprocal infinity charts. They
prove integrability of J' directly and make Φ̃:(S,J')→(S,J) a biholomorphism
by the definition of these explicit coordinates. This is a newly typed
pulled source, not a holomorphic selfmap of the old fixed J.

In normalized source base coordinate ζ=z'/(1+τ), the periods are

    1,  τ'=τ/(1+τ).

The target map is ζ↦(1+τ)ζ. It is a complex isomorphism because
(1+τ)(Z+τ'Z)=(1+τ)Z+τZ=Z+τZ. Its pulled divisor is ζ=1/2. The default
standard theta divisor for that source marking would instead be
(1+τ')/2. Their difference −τ'/2 is a nontrivial two-torsion point, because
τ'/2 is not in Z+τ'Z. Thus an adapter which rebuilds the source with the
default theta line discards an actual flat/Picard choice. The source line
here is exactly the pullback of O_E(p), or O_(E_τ')(1/2), with the displayed
pulled Chern connection α'.

The existing admitted projective model of the target may be transported
through this biholomorphism to define a new projective realization of the
pulled carrier over C. This uses the already retained elliptic/divisor-line
foundations; it asserts no rational coordinate formula on the OLD J carrier,
no descent over Q and no new Hodge cycle. Root must adjudicate this new source
realization and its retained marking/line before adding a typed atlas arrow.

For every h≥1 the actual Kähler extension also pulls back:

    ω'_h=(h−F_h(s))dx∧dy+F'_h(s)ds∧(α+dx/2),
    F_h(s)=2 tanh(s)/(πh).

It is a compact positive Kähler form for J', by pullback and the explicit
charts. Its restriction is g'_ℓ(h), its moment is still F_h(s), and its
circle action is the same primitive central action. It is not generally of
type(1,1) for the old J. The ambient metric has no new ambient Ricci-flow or
intrinsic-to-ambient heat claim. Nonspin persists under the diffeomorphism,
so the existing closed-spin Floer theorem obstruction survives. Transporting
these explicit geometry data does not supply branes, counts, Hodge tensors,
original smooth recorder, native chains or original81 RDIC expectations.

## Successor commitment and precise tests

Retain the whole original Nielsen lead and all its broader parent completion
tests. The new mathematical producer is the actual full-tensor unitary U,
together with its changed connection/marking. On the actual N construct a
marked integral chain/cochain map for A↦AB, B↦B, C↦C and track the connection
half-period; do not cast it to the unrelated original signed81 receiver.
For fold/history, test an actual retained prefix observer under this U and
its inverse; endpoint equality cannot replace prefixwise equivariance.

For the geometric compiler, compare the explicit pulled carrier
(E_τ', O(1/2), J', α', ω'_h) with the default
(E_τ', O((1+τ')/2), α_default). Determine the exact two-torsion line bridge
or preserve its obstruction, and supply the marked algebraic/analytic
realization map before reusing any native original receiver. A literal
half-period connection test, the antiholomorphic derivative and the fixed
diagonal base eigenfunction above are independent falsifiers of the most
likely illegal shortcuts. Every missing original map remains pending; none
of the local constructions closes a broader standing parent.

A further exact old-complex hostile sharpens the preceding qualification.
For the old independent (1,0) forms η=ds+2πiα and dz=dx+iqdy,

    ω'_h−ω_h=(F'_h/2)ds∧dx
             =(F'_h/8)(η+barη)∧(dz+dbarz).

Its (2,0) component is (F'_h/8)η∧dz, nonzero throughout the punctured bundle
for finite s and h≥1. Thus the pulled Kähler form is explicitly not of
type(1,1) for the old fixed J. The old carrier cannot be retained while only
its metric or divisor metadata is renamed.

The next line-choice probe has an explicit candidate operand. On the new
normalized modulus τ', standard theta3 has divisor (1+τ')/2, whereas theta2
has divisor1/2 and an additional minus sign under the first base period.
Their squared meromorphic ratio is a candidate exact line-square bridge.
Verify its whole transition/divisor normalization before using it. Even a
successful bridge identifies only squared lines: a fibre-square construction
has central degree2 and cannot preserve the original primitive fibre or the
already proved unitary full-tensor map. This bridge remains a pending
successor probe here; no actual bridge receipt or broader closure is claimed.
