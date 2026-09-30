# Theory331 — native boundary-flux gluing on the actual A1 domain

Baseline `0a9383c1ad20cd315671ee4c04470e5b1becb870`, completed Theory330.
This is a **reused, conditioned/nonblind specialist** lane, not a new blind
benchmark or independent corpus reader. The campaign's fresh all-four blind
packet was frozen before this work. `automatic_promotions=0`; root owns
adjudication and authoritative publication. The proofs here are receiver-local
written functional analysis, not kernel-checked analysis or numerical PDE
solutions. No new external source theorem is asserted by this lane.

## 1. Same native domain, actual coefficients and the internal interface

Retain Theory330's marked A1 chart `(u,v)=(x+iy,p+iq)`, its actual coefficient
matrix `W=D*G^-1`, density `D`, and positive operator
`Delta_g=-D^-1*div(W*grad)`. Put `e=x^2+y^2`, `r=p^2+q^2`,
`0<R<=1/16`, `a=R^4/128`, and

```text
Omega={e<a,r<1},
Omega_minus=Omega intersect {x<0}, Omega_plus=Omega intersect {x>0},
Gamma={x=0,y^2<a,p^2+q^2<1}.
```

These are actual product-disk and product-half-disk Lipschitz domains; corners
do not require an H2 or classical normal-derivative assertion. All lie inside
the inherited metric's exact A1 region, as already proved in Theory330. The
exceptional curve `u=0` remains inside the whole domain; putting it on an
internal interface does not remove it or make it an outer geometric puncture.

Write `M=4+5a`, `Dmax=1+6a`, `c=1/(4M)`, and `C2=CP^2=16a*M*Dmax`.
The inherited native inequalities are

```text
1/4<=D<=Dmax, c*Id<=W<=M*Id,
||v||_g^2<=C2*E(v) for v in V=H0^1(Omega),
E(v)=B(v,v), B(v,w)=integral_Omega grad(v)^T W grad(w) dxdy dpdq.
```

Thus B is a Hilbert inner product on V, equivalent to its Euclidean gradient
norm. Restricting to either full-zero-trace patch space has the same supported
Poincare inequality by zero extension. Graph connectivity is not a coercivity
premise: the bounds above and the actual outer zero trace are the premises.

On Gamma the outward normals are `n_minus=+e_x`, `n_plus=-e_x`. In particular,
with `kappa=1+2r`, the actual coordinate flux for a smooth minus-side field is

```text
q_minus=d*u_x-y*q*kappa*u_p+y*p*kappa*u_q,
d=y^2*(1+4r)+(1+r)^-2;
q_plus=-(d*u_x-y*q*kappa*u_p+y*p*kappa*u_q)
```

for its own plus-side field. Tangential metric terms are not discarded.
Two outward fluxes must **add** to zero; two identically oriented derivatives
are not two outward conormals.

## 2. Admissible trace quotient and actual variational harmonic lifting

The Sobolev trace on the flat interface, taken from either Lipschitz half,
defines a continuous map `gamma:V->H^(1/2)(Gamma)` into its admissible image.
Let `V0=ker(gamma)`. The matching-trace gluing and zero-extension facts give

```text
V0=zero_extend(H0^1(Omega_minus)) direct-sum
   zero_extend(H0^1(Omega_plus)).
```

Here both patch traces vanish on their entire boundary, including Gamma. For
clarity, the gluing fact can be read distributionally: piecewise H1 functions
have an interface jump term in their distributional first derivatives; equal
traces remove that term. Their weak derivatives are then the two L2 patch
derivatives. Zero outer trace gives membership in H0^1(Omega). Conversely a
whole-domain H1 function has matching traces. If the common trace is zero,
each restriction has zero trace on its full Lipschitz boundary, hence is in
the corresponding H0^1 patch space. No uncontrolled interface-edge value is
being imposed by pointwise evaluation.

Define the real Hilbert trace space `T=V/V0`, identified with `gamma(V)`, with
the **quotient** energy norm. It is not silently replaced by every element
of an unrestricted H^(1/2)(Gamma) space: the interface meets the outer
boundary, and the admissible edge/outer-zero condition must remain present.
Because V0 is closed, every class t has a unique B-orthogonal representative

```text
H(t) in V0^perp, gamma(H(t))=t,
||t||_T^2=inf_{gamma(v)=t} E(v)=E(H(t)).
```

Indeed decompose any representative v by orthogonal projection onto V0 and
take H(t) as the remaining summand. This proves existence, independence of
representative, uniqueness, linearity, minimum energy and isometry. Its
restrictions H_minus(t), H_plus(t) have the same trace, zero outer trace, and
are variationally harmonic: `B_plus/minus(H_plus/minus(t),w)=0` for every
`w in H0^1(Omega_plus/minus)`. Conversely these local conditions characterize
the lift, since those test spaces sum to V0. This supplies the native harmonic
producer rather than merely naming harmonic ambiguity.

Also define `||t||_grad^2=inf_{gamma(v)=t} integral |grad(v)|^2`. The actual
coefficient inequalities and the two minimizations prove

`c*||t||_grad^2 <= ||t||_T^2 <= M*||t||_grad^2`. (1)

These are explicitly normalized trace quotients; no unstated uniform bound
in a different standard H^(1/2) norm follows.

## 3. Supplied forcing, patch solves, conormal residual and Schur equation

Take any genuinely supplied real `f in L2(Omega,dV_g)` and retain
`L_f(v)=integral f*v*D`. The bounded runtime uses Theory330's polynomial or
smooth-bump encodings, but the proof is not confined to those encodings.
Lax--Milgram on each full-zero-trace patch gives unique u_minus^0 and u_plus^0.
Their zero-trace gluing `u0 in V0` satisfies `B(u0,w)=L_f(w)` on V0.

For t,s in T define the actual weak DtN forms

```text
<N_minus*t,s>=B_minus(H_minus(t),H_minus(s)),
<N_plus*t,s>=B_plus(H_plus(t),H_plus(s)), S=N_minus+N_plus.
```

Thus `<S*t,s>=B(H(t),H(s))` is exactly the T inner product: S is its
positive, selfadjoint Riesz isomorphism, and both S and S^-1 have operator
norm1 between T and its energy dual. By (1), in the Euclidean-gradient trace
quotient its boundedness constant is M and its coercivity constant is c;
the inverse bound is `1/c=4M`. This is a native Schur operator, not a sampled
matrix declared equal to the analytic DtN map.

Each individual DtN has the optional actual lower bound
`<N_plus/minus*t,t> >= ||t||_T^2/(1+M/c)`. To see this, reflect H_plus(t)
geometrically across x=0 to obtain an admissible minus-side competitor with
the same trace and zero outer trace. Reflection preserves Euclidean gradient
integrals, not necessarily the metric. Its minus energy is at most M/c times
the plus energy. Minimality bounds the actual minus harmonic energy by that
competitor energy. Adding the two energies proves the claim; reverse the
sides for the other claim. An assumed metric reflection isometry is unnecessary.

The generalized outward interface flux of a patch solution is defined by

```text
<q_plus/minus,s>=B_plus/minus(u_plus/minus,H_plus/minus(s))
               -L_f_plus/minus(H_plus/minus(s)).
```

Changing the lift by a full-zero-trace patch test changes the right side by
zero. Moreover `F_plus/minus=W*grad(u_plus/minus)` is in H(div), since its
distributional divergence is `-D*f_plus/minus in L2(dx)`. The displayed
functional therefore is the actual generalized normal trace tested through
admissible interface data. It avoids an unjustified unrestricted restriction
of a boundary distribution at interface edges.

For the zero-interface solutions, harmonic orthogonality gives

```text
q_plus/minus^0(s)=-L_f_plus/minus(H_plus/minus(s)),
g=q_minus^0+q_plus^0, g(s)=-L_f(H(s)).
```

The necessary compensating trace is constructed, uniquely, by
`t=-S^-1*g`. Put `u_plus/minus=u_plus/minus^0+H_plus/minus(t)`.
Their traces match, and their actual fluxes satisfy

`q_minus+q_plus=g+S*t=0 in T dual`. (2)

This is the exact internal residual and its native correction.

## 4. Matching trace plus opposite conormal flux iff the whole-domain solve

Suppose patch fields have zero outer trace and solve their local weak equations.
If their interface traces match, the gluing fact places the assembled field
u in V. For an arbitrary v in V, decompose `v=w0+H(s)`, `w0 in V0`.
Local weak equations imply `B(u,w0)=L_f(w0)`; the interface residual gives
`B(u,H(s))-L_f(H(s))=<q_minus+q_plus,s>`. Thus cancellation of the two
outward fluxes gives the weak equation on every v in V.

Conversely a whole-domain weak solution has matching traces and zero outer
trace, solves each local equation by tests supported in that patch, and
satisfies (2) by testing H(s). This proves the iff statement with all local
PDE premises retained. Matching traces alone and graph connectivity alone
are not sufficient. The resulting whole-domain solution is exactly the
unique Theory330 weak solution on **Omega**, not a Green solution on the
entire compact Kummer surface.

Orthogonality yields `E(u)=E(u0)+E(H(t))`. Testing the whole-domain equation
by u and using the actual CP inequality gives

```text
||g||_Tdual <= CP*||f||_g, ||t||_T=||g||_Tdual,
E(u0)<=C2*||f||_g^2, E(H(t))<=C2*||f||_g^2,
E(u)<=C2*||f||_g^2, ||u||_g<=C2*||f||_g,
integral |grad(H(t))|^2 <= (C2/c)*||f||_g^2.
```

The estimate on total energy is not obtained by adding two upper bounds:
it follows from the assembled weak equation. Applying the same argument to
f-h proves linear bounded inverse and forcing-stability estimates. All native
constants are those of the unchanged actual metric, not graph or flat-torus
spectral constants.

## 5. Independent constant forcing forces a nonzero internal defect

Set f=1, independently of every potential. Let
`b(s)=exp(-1/(1-s))` for s<1 and zero otherwise, and choose the smooth,
nonnegative interior function `v_b=b(2e/a)*b(2r)`. Its support lies strictly
inside Omega, and its trace `t_b=gamma(v_b)` is nonnegative and nonzero.

The negative part of H(t_b) has zero trace on Gamma and on the outer boundary,
so it belongs to V0. Testing harmonic orthogonality by this negative part
gives its energy zero. Hence H(t_b)>=0 almost everywhere. The nonzero trace
prevents H(t_b) from vanishing in V. Since D>0,

`g(t_b)=-integral_Omega H(t_b)*D <0`. (3)

This is a native, infinite-dimensional strict separator. Consequently the
two patch zero-interface Dirichlet solutions, despite matching zero trace,
cannot glue to the whole-domain weak solution for f=1. Their interface flux
sum is nonzero, and the compensating harmonic trace is nonzero. A nonzero
constant c simply multiplies (3) and reverses its sign when c<0. For general
nonconstant f the runtime retains g without claiming that it is nonzero.
No numerical flux value, solution function, or strong maximum principle is
needed for this proof.

## 6. The outer flux and global Kummer debt remain

After (2) cancels the artificial internal interface, the native solution still
has its outer conormal flux q_outer. In the weak normal-trace sense,

```text
<q_outer,1>=-integral_Omega f*dV_g,
<q_outer,trace(x)>=-integral_Omega x*f*dV_g,
-div(1_Omega*W*grad(u))=1_Omega*D*f+q_outer on the outer boundary.
```

The second identity uses the inherited actual column-divergence cancellation,
so x is harmonic on this chart and `B(u,x)=0` by u's outer zero trace.
In the distributional identity the boundary term is **added** with the
outward-flux sign; it is often negative for positive forcing. Internal
cancellation does not erase this term. The independent f=1 has positive
mass and nonzero total outer flux. The inherited mean-zero x-moment bump
retains its nonzero outer harmonic-moment flux. Neither is retroactively
changed into a compact-support inverse or an unrestricted global Green solve.

No evaluated outer-flux function, smooth-corner regularity, global gap,
Kahler/Ricci-flat realization, or arbitrary-cover PDE gluing is asserted.

## 7. Exact executable companion, guards and authority

`apoly/theory331_metric.py` exports strict `fixture`, `receive_packet` and
`certificate` interfaces. Native mode is `boundary-flux-gluing`: supplied
forcing, same metric/domain, x=0 split, opposite normals, quotient trace,
variational Schur construction, exact functional residual and rational energy
bounds. It defines the native mathematical receiver, not a solution function.
The old forcing degree/term/128-bit rational and marked-patch/radius/scale
guards are retained. Unknown fields and changed coefficients, metric,
boundary, mean, trace space, puncture or orientation are rejected.

The separate `finite-schur-companion` has one interior variable per patch and
one common interface variable, symmetric positive-definite rational two-by-two
patch forms, and independently supplied interior/interface loads. It exactly
eliminates interiors, adds outward residuals, solves the scalar Schur equation,
and checks the full assembled equation and orthogonal energy identity. Entries
have magnitude<=16 and the inherited canonical 128-bit rational guard.
The asymmetric default gives uncorrected defect -7/6, trace7/19, corrected
fluxes1/19 and -1/19. Incorrectly subtracting those fluxes gives2/19, not0.
Connected singular forms are rejected. These exact finite identities are
companions of the proof, not evidence that this finite model is the native
DtN operator or that functional analysis has been formally verified.

Validation: the current launcher
`/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python`
runs `-m unittest discover -s /home/ogi-agent/github/poly_complex/tests -p
test_theory331_metric.py -v`; all17 tests passed. The deterministic companion
`theory331-metric.json` is regenerated from `certificate()` and checked for
exact replay. Tests cover inherited actual coefficients/CP, the trace guard,
tangential conormal terms and opposite normals, the constant/negative/zero
forcing distinctions, nonconstant abstention, outer debt, literal/resource
and mutation guards, independent finite loads, exact Schur/energy signs, and
the connected-but-singular hostile. These checks do not prove Sobolev analysis.
The specialist makes no
authoritative atlas/grammar/manifests or campaign-policy changes. Root owns
the recurrent lanes, unchanged benchmark receipts, source intake and final
integration. The strongest successor is a supplied neighboring native
outer-boundary receiver with controlled flux compensation, or an effective
approximation of this actual Schur operator preserving its trace and signs;
naming a global Green object is not that producer.
