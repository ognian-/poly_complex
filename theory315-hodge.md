# Theory315 — supplied-map Hodge transport and actual degree-three loci

Baseline `6ad629b9e1cdc4e23a3ef273299922ff79f950f2`. The blind packet was frozen
as `theory315-blind-hodge-kahler.md`, SHA256
`92402ae80cf02b8bac58cf3043364fdbde78facce51cc166f19763779a2db8db`, before plan
or corpus exposure. `automatic_promotions=0`. This is a receiver-local written
proof plus exact computational companion, pending main-agent adjudication.

## 1. Result and scope

There are actual degree-three maps from six labelled smooth normalized curves

    J_u: y²=f(x)=x³+8x²+8(1+u)x

to the common smooth compact curve `E_i: R²=1+q⁴`. Their complete degree-three
kernel-coordinate locus has two irreducible components of degrees2 and4.
The six normalized u values give five distinct base squares `s²`, one being
196. Every map is supplied by coordinate functions, not equality of j-values.
The precise bounded completeness proof and boundary accounting are in
`theory315-finite.md`.

An exact receiver now accepts supplied rational-function maps over checked
number fields, including degrees1,2,3, checks their curve equation, nonzero
differential, degree, finite kernel divisor and common-target normalization,
and only then constructs the native cycle recipe. The previous labelled
root-only interface is not reinterpreted as such a checker.

For any two accepted maps of degrees d_s,d_t, the inherited native N2222
construction gives two rational codimension-two classes with Gram matrix

    4096 d_s d_t I_2.                                      (1)

They span the middle rational Hodge space of that rank-eight receiver on
the named pair of parameter fibres. Mixed old/new cases `(1,3),(2,3),(3,3)`
give scales12288,24576,36864 respectively. No ranks are added across fibres;
uniform10635 and complement4072 remain unchanged. The new degree-three base
squares are disjoint from the inherited degree-one/two base-square loci.

## 2. Derive the kernel and quotient from the group law

Let P=(r,t), with `t²=f(r) != 0`. The tangent slope is `f'(r)/(2t)`.
The condition that the double has x-coordinate r is

    f'(r)²-4 f(r)(8+3r) = -psi(r,u) = 0,
    psi=3r⁴+32r³+48(1+u)r²-64(1+u)².                    (2)

Since P is finite nonzero and has t!=0, `2P=P` is impossible. Thus (2) says
`2P=-P`, or 3P=0. Conversely any nonzero order-three point satisfies (2).
The two points ±P give the same kernel-coordinate r.

For Q=(x,y), the group law gives

    x(Q±P)=(y∓t)²/(x-r)²-8-x-r.

Taking `x(Q)+x(Q+P)+x(Q-P)-2r` and using `y²=f(x),t²=f(r)` gives

    A=2 f'(r)=6r²+32r+16(1+u), B=4f(r),
    z=V(x)=x+A/(x-r)+B/(x-r)²,
    Y=y V'(x),
    b'=8(1+u)-5A,
    c'=-32A-7(rA+B).                                    (3)

The target identity is completely explicit. Set

    H=3x³-9rx²+(3r²-32r-16u-16)x-3r³-16r²-32r(u+1).

Then exact rational-function expansion gives

    V'(x)² f(x) - [V(x)³+8V(x)²+b'V(x)+c']
        = -2 psi(r,u) H/(x-r)^4.                         (4)

Consequently (3) maps J_u to `Y²=z³+8z²+b'z+c'` whenever (2) holds.
The universal identity (4), not merely its six specializations, is checked
by the companion. Also `dz/Y=dx/y` identically on the curve's dense open.

## 3. Enforce and realize the common target

Depress the target cubic by `z=w-8/3`. Its constant term is zero precisely when

    C(r,u)=945r³+7560r²+4536ru+12600r+4320u+3808=0,       (5)

since `2*8³-9*8*b'+27*c'=-2C`. Solving (5) gives

    u(r)=-7(135r³+1080r²+1800r+544)/(216(21r+20)).       (6)

The denominator never vanishes on the locus; (5) has no solution when it
does vanish. Substituting into (2) yields

    psi(r,u(r)) = -8 F2(r) F4(r)/(729(21r+20)²),
    F2=9r²+30r-2,
    F4=43659r⁴+284256r³+504576r²+270336r-16384.           (7)

Both factors are irreducible over Q, and their product is squarefree.
Choose any complex embedding of either root field, and u by (6).
The exact gcd checks in `finite_audit` show

    u(u-1)(u+1) f(r) (b'-64/3) != 0.                    (8)

Write p=b'-64/3 and choose labelled roots

    k²=-p, l²=k, h²=2,
    x0=(z+8/3)/k, y0=Y/(k l),
    q=y0/(h x0), R=x0-q².                               (9)

Then `y0²=x0³-x0`, and the last map satisfies `R²=1+q⁴`.
Its inverse on dense opens is `x0=R+q²,y0=h q x0`; hence it extends to an
isomorphism of smooth compact genus-one curves. This is the same literal
quartic adapter used in the necessary Theory314 input, with its roots retained.
The complete map has

    b_u*(dq/R)=(l/h) dx/y != 0.                          (10)

Changing roots changes the labelled adapter; it is not silently identified
with a descended generator. A general accepted certificate with
`V'=lambda W` has `(lambda l/h) dx/y` instead of (10).

## 4. Extension, degree and the actual varying family

The source discriminant is nonzero for u!=±1, and the target discriminant is
`-4p³ != 0`. A rational map between these smooth projective curves extends
uniquely: the source local rings are DVRs and the target is proper. At source
infinity, V has pole order2. At each of ±P, x-r is a local uniformizer because
t!=0, and B!=0 gives V pole order2. There are no other poles. The target
x-coordinate z has polar divisor2[O], so the map has degree `(2+2+2)/2=3`.
Its infinity fibre is exactly `{O,P,-P}`. It preserves the cubic origins, so
is a degree-three isogeny. Equation(10) and characteristic0 imply separability;
Riemann–Hurwitz then gives ramification degree0.

The original varying factor is the inherited actual curve

    J_s^c: Y_J²=X_J(X_J²+8c X_J+8(c²+s)), c⁴=s²-4.

For any u in (7), set `s²=4u²/(u²-1)`, choose s, then `c²=s/u` and
`r_c²=c`. These equations give `c⁴=s²-4`. Normalization
`x=X_J/c,y=Y_J/(c r_c)` yields J_u and `dx/y=r_c dX_J/Y_J`.
Thus these are actual parameter fibres, not independent normalized curves
with an omitted family relation. The two inherited degree16 maps from C_s
to J_s^c compose with b_s to degree48 maps with ramification degree40.

The degree-three u locus is disjoint from the entire inherited degree-two
locus and the degree-one locus. Hence3 is the minimal map degree on these
normalized curves; this uses only the already proved bounded lower-degree
classifications, not an all-isogeny classification.

## 5. Certificate-parametric native transport

Retain the actual inherited surface orbit
`N={(2,2,2,2),(6,6,6,6)}`, its cycle Theta_N with
`Theta_N²=4096`, its orthogonal g translate, both degree16 curve channels,
the native order64 projector K, and resolved degree64 correspondence Psi.
These are necessary previously proved inputs from Theory313/314, not new
formalized assertions or replayed trust tests.

For either channel i, use the SAME accepted b_s after f_s^i. If its degree is
d_s, proper push-pull of finite curves gives

    e_s,i,* e_s,j* = 16 d_s delta_ij id_H1(E_i).          (11)

The H1 isogeny map is invertible over Q. Applying it equally to both channels
therefore preserves the multiplicity deck matrix `[[0,1],[-1,0]]`; it does
not make the plus channel alone deck-stable. The K projector selects the
same conjugate eigenlines as before, and each coordinate channel has nonzero
projection to them. The nonzero character exceptional-support exclusions in
the native resolution are unchanged. Thus

    Z_ij=K_average (e_s^i x e_t^j x id_T)* Theta_N,
    C_ij=(1/64) Gamma_Psi,* Z_ij,
    Gamma_Psi* [C_ij]=[Z_ij].                            (12)

These are signed rational Chow cycles on the named complex smooth projective
variety. Each selected conjugate channel contributes half of (11), so

    Z_++²=(8d_s)(8d_t)*4096=262144d_s d_t,
    C_++²=4096d_s d_t, C_++ . g*C_++=0.                 (13)

The channel relations remain `Z_-+=Z_+-=g*Z_++`, `Z_--=-Z_++` in
cohomology, not asserted in Chow. All eight translates span two directions.
The full32-dimensional rational tensor calculation checks these statements
and self-adjoint rank8 of K for all nine degree pairs1,2,3. The cup-dual
scaling is `1/(4096d_s d_t)`; do not reuse1/16384 for a mixed pair. An
equal scalar rational orthonormal rescaling exists only when d_s d_t is a
rational square; no more general rational congruence assertion is needed.

The Hodge profile remains `(1,2,2,2,1)`, hence these two independent actual
rational algebraic classes span the rank-two middle Hodge space on each
named receiver. The non-Tate surface factor and varying curve factors keep
this span outside the divisor-product/fixed sector. No global cycle-span or
filtered-period benchmark obligation is discharged.

## 6. Executable boundary and retained debt

`apoly/theory315_hodge.py` parses canonical rational coordinate arrays over
Q or a supplied monic irreducible number field of degree at most8. It rejects
floats, Booleans, evaluated strings, extra metadata, unreduced fractions,
wrong degrees, wrong kernels and forged derived receipts. It checks the
actual map and target coefficients. The field's labelled embeddings and
further roots in(9) remain symbolic; arbitrary complex numeric inputs are
not validated. The negative-y map with matching negative differential scalar
is an accepted changed map, demonstrating that validity is not a root-name
or j-value lookup. The native receiver rechecks both raw map certificates.

Fourteen tests pass under the pinned Sage wrapper; `theory315-hodge-v2.json` and
`theory315-finite.json` retain exact inputs and outputs. A first implementation
check caught the factor4 difference between eliminating with C and with -2C;
the resultant constant was corrected before evidence publication. No claimed
mathematics depended on that wrong constant. No historical test suite was run.

Independent review found that the first native output omitted its selected
channels despite validating them. The output now retains channels, beta, a
deep-copied full input and its digest; the indexed cycle word refers to them.
The added test separates channel/character inputs and checks copy isolation.
`theory315-hodge.json` remains the historical pre-hardening receipt; v2 is the
active exact evidence. This correction preserves mathematical normalization
but prevents losing which actual cycle was constructed.
The normalization result is also deep-copied out of its typed cache, so
altering one returned packet cannot contaminate the next checked recipe.
This hardening leaves the v2 evidence bytes unchanged.

Retained debt: absolute marked filtered periods, integral saturation,
individual generator descent, Chow-level channel identities, effectivity,
all-degree isogeny compilation and arbitrary Hodge-cycle production. The
blind descent question remains open. The strongest immediate successor is
to compute actual root-cover action on these certificate-parametric spans,
or accept a new low-degree supplied map while rechecking the same native
normalization and finite-parameter completeness boundary.
