# Theory320 — closed transmission across regular and rank-changing interfaces

Baseline `07fb516882d521767740fe84b78531e2f5c42384`. The strict blind
packet `theory320-blind-rdic.md` was frozen before this construction.
Automatic promotions = 0. This is an actual closed Hilbert-complex
construction, not a smooth parallel connection through a rank jump and not
a transfer of the vertical module-trace cohomology to the spatial operator.

## 1. Fixed receiver and total differential

Use the exact Theory319 matrices J,S,P0,P1,K and the fixed standard metric:

    J=[[-1,1,-1],[-1,-3,3],[2,0,0],[-1,1,-1]],
    S=[[-1,0,0,1]],  SJ=0,
    P0=vv*/2, v=(0,1,1),  P1=hh*/38, h=(3,2,4,3),
    Q0=I-P0=KJ,  Q1=JK,  R1=S*S/2,
    P1+Q1+R1=I4.

Let F=pM_n(C), for an actual nonzero orthogonal projection p, with its
fixed finite Hilbert norm. The coefficient fibre is a right M_n-module;
its complex dimension is rank(p)*n. It is not the diffuse vertical module
trace dimension. Set I-=(-1,0), I+=(0,1), C^q=F^(3,4,1) for q=0,1,2.
All spatial derivatives have the increasing-x orientation on both sides.

For each side take a bounded vertical complex d and a maximal covariant
derivative nabla on zero-forms such that

    nabla_(q+1) d_q = d_q nabla_q

as a distributional identity, with d mapping maximal derivative domains
into maximal derivative domains. Set C^q=0 outside q=0,1,2. Total degree n
is the sum of an L2 zero-form a in C^n and an L2 one-form b dx in C^(n-1).
Then

    D_n(a,b) = (d_n a, (-1)^n nabla_n a + d_(n-1) b).

Only a has a derivative-domain condition; b is arbitrary L2. In particular
the top degree consists only of C^2-valued one-forms and has zero outgoing D.
The sign is by cochain degree, independent of trace rank or spatial dimension.
The ordinary spatial operator is not right-linear over arbitrary L-infinity
coefficients; the constant right M_n action is preserved.

## 2. The boundary-chain transmission theorem

Suppose each maximal derivative domain has a continuous interface trace
gamma^q_+/- into a finite-dimensional boundary space, with

    gamma^(q+1)_+/- (d_q a) = B^q_+/- gamma^q_+/- (a).

Choose degreewise linear maps T^q satisfying the boundary chain identities

    B^q_+ T^q = T^(q+1) B^q_-.

Define Dom(D_T,n) by the maximal derivative condition on a and the signed
matching relation

    gamma^n_+(a_+) - T^n gamma^n_-(a_-) = 0.

Leave outer endpoint values free. Then D_T is a densely defined closed
Hilbert complex, provided the trace relation is defined on these domains
and compactly supported smooth sections in the open strata lie in it.

Proof of closedness, including the possible cancellation in D: vertical
d is bounded on L2. Therefore the graph norm of D_n is equivalent to
the product norm

    ||a|| + ||nabla a|| + ||b||.

Indeed nabla a=(-1)^n(second component of D_n - d b), and the reverse
bound follows from the displayed expression for D_n. Maximal covariant
derivatives are closed: convergence of a and nabla a in L2 passes to
distributions on compact subsets, where their coefficients are smooth and
bounded. The trace relation is a closed kernel of a continuous map in this
graph norm. Hence D_T,n is closed. Compactly supported smooth a,b on the
open strata are dense in L2 and satisfy the homogeneous trace relation,
proving dense definition.

For domain invariance, the new zero-form is d a. It is in the next maximal
derivative domain by parallelism; its interface trace is matching by the
boundary chain identity. The remaining output is an L2 one-form, on which
the next domain imposes no derivative. The zero-form component of D² is
d²a=0; the one-form component is

    (-1)^(n+1) nabla(d a) + (-1)^n d(nabla a) + d² b = 0.

This proves D_T(Dom D_T) is contained in Dom D_T and D_T²=0. Thus the claim
is about unbounded operators with actual domains, not a formal cancellation.
The graph closure D_min of the invariant compact core is a restriction of
D_T. The maximal cut extension D_max has no interface constraints, and
D_min subset D_T subset D_max. No uniqueness of closed extension follows.

## 3. Regular interfaces: arbitrary supplied cochain maps

Take d0-=c_- J, d0+=c_+ J, d1-=d1+=S with c_-,c_+>0 constant; all
connections are ordinary derivatives. Maximal zero-form domains are H1 on
each interval, with ordinary interface traces. The minimal derivative has
domain H1_0 on each interval, zero at both its endpoints. Thus
B0-=c_-J, B0+=c_+J and B1-=B1+=S.

Every supplied finite cochain map T satisfying

    c_+ J T0 = T1 c_- J,       S T1 = T2 S

gives the theorem's closed transmission complex. Invertibility is not
required. An explicit invertible example is

    T0=P0+(c_-/c_+)Q0,  T1=I4, T2=I1.

For c_-=1,c_+=2 it scales the Q0 boundary channel by 1/2. This is a
cochain-compatible interface, not an isometry of the fixed metric.

The signed relation is compatible with the Green formula. For the scalar
degree-q derivative, its interface contribution is

    <a_-(0),v_-(0)> - <a_+(0),v_+(0)>.

Using a_+=Tq a_- makes this vanish exactly when
`v_-(0)=(Tq)*v_+(0)`; with free outer values the adjoint derivative also
requires v_-(-1)=v_+(1)=0. A global factor (-1)^q changes the adjoint
operator's sign, not this domain relation. This formula is only asserted
for the regular derivative; no singular adjoint classification is hidden
in it. Matching with the opposite unsigned sum would be a different T.

Cheapest chain hostile: if c_- differs from c_+, using T0=T1=T2=identity
fails the degree-zero equation. An arbitrary matching of ordinary H1
traces need not be a differential domain. Keeping T1=I but choosing T2=2
likewise fails the degree-one equation.

## 4. Singular logarithmic trace and the minimal domain

On I- take d0=0,d1=S and ordinary derivatives. On I+ take d0=wJ,d1=S,
where, for c>0 and a>0,

    w(x)=c*x^a,  or  w(x)=c*exp(-1/x^a).

Use nabla0=partial_x+(w'/w)Q0 and nabla1=nabla2=partial_x. These are
exactly the Theory319 stratum connections, now with a specified interface.
Their local parallelism persists. On Q0 write

    L_w u=u'+(w'/w)u=f,
    Dom L_max={u in L2: L_w u in L2 distributionally on (0,1)}.

Such u is locally absolutely continuous because w'/w is smooth locally.
Let h=w u. Then h'=w f, and w is bounded; hence h is in H1(0,1), with
continuous trace

    r(u)=h(0)=(wu)(0),
    |r(u)| <= C_w (||u||_L2+||L_w u||_L2).

This is the weighted residue trace; it is not the ordinary trace of u.
All assertions apply vectorwise in the fixed finite coefficient fibre.

The residue can be nonzero exactly when w^-1 is L2 near 0. Necessity:
if h(0) is nonzero, continuity bounds |h| below near 0, so integrability of
u=h/w forces integrability of w^-2. Sufficiency: choose u=r/w times a
smooth cutoff equal to one near 0 and zero before 1; L_w u is supported
away from 0, and r(u)=r. Consequently:

| Family | Nonzero residue in Dom L_max |
| --- | --- |
| power, 0<a<1/2 | possible, arbitrary Q0-valued r |
| power, a>=1/2 | impossible |
| flat, every a>0 | impossible |

For residue-zero u, integration from 0 gives

    u(x)=w(x)^-1 integral_0^x w(t) f(t) dt.

Since these w are increasing, Cauchy-Schwarz yields

    |u(x)| <= sqrt(x) ||f||_(0,x) -> 0.

Thus residue zero actually forces zero ordinary endpoint value in the
Q0 channel. Conversely any finite ordinary value of u forces residue zero
because w tends to zero, so that finite value must be zero. Nonzero
ordinary Q0 trace cannot survive this logarithmic domain. For subcritical
power weights, u=r/w has a legitimate nonzero weighted residue but diverges
in the ordinary endpoint coordinate.

There is also an exact minimal-domain classification:

    Dom L_min = {u in Dom L_max: r(u)=0 and u(1)=0}.

Necessity follows from continuous traces. For sufficiency, cut off a
residue-zero u near 0 with |chi_epsilon'|<=C/epsilon supported in
(epsilon,2epsilon). The error from the new derivative satisfies

    ||chi_epsilon' u||² <= C' ||f||²_(0,2epsilon) -> 0,

using the previous sqrt(x) estimate. Ordinary H1 cutoff works near 1,
where coefficients are regular and u(1)=0. Smooth approximation on the
remaining compact subinterval completes the graph-norm approximation.
This proves the classification without appealing to a spectral boundary
theorem. For supercritical power and all flat weights, r=0 is automatic;
one must not count it as a newly imposed endpoint constraint.

On P0 the maximal derivative remains ordinary H1, with its ordinary trace.
In degrees 1 and 2 all channels are ordinary H1. Thus define the full
right degree-zero boundary map by

    gamma0_+(u) = (P0 u)(0) + Q0*(wu)(0),

and use ordinary traces on the left and in degrees 1,2. The right boundary
arrows are B0+=J, B1+=S; the left ones B0-=0, B1-=S. Indeed
`(wJu)(0)=J r(u)`, while J annihilates P0. The amplitude c is already
included in r=(wu)(0), so there is no extra c in B0+.

## 5. A genuine rank-changing matched complex

The canonical boundary cochain map is

    T0=P0, T1=I4, T2=I1.

It satisfies JP0=0 and S I4=I1 S. The theorem gives a closed densely
defined D_T with D_T²=0 and explicit matching conditions:

    (P0 u_+)(0)=P0 u_-(0),    Q0*(w u_+)(0)=0,
    a1_+(0)=a1_-(0),          a2_+(0)=a2_-(0).

There is no condition on the left Q0 boundary value. On the right that
channel has ordinary value zero. For subcritical power weights, the
residue-zero condition removes an actual available trace; in the other
regimes it is automatic. For example u_+=e1/w with a<1/2 lies in the
maximal right degree-zero domain and has nonzero residue e1, but is
excluded from this matching extension: its d0 image has right trace Je1
whereas every left d0 image has trace zero.

The common harmonic channels P0 in degree 0 and P1 in degree 1 genuinely
glue across the cut. The degree-one Q1 channel can also have an arbitrary
matched ordinary trace even though it is vertically harmonic on the zero
side and vertically exact on the positive side. The unchanged S-acyclic
pair R1 -> C2 likewise has ordinary matching. Thus it would be incorrect
to claim that only harmonic channels can ever glue. The obstruction is
specifically to an invertible degree-zero boundary chain map: for every T
intertwining these boundary complexes, JT0=0, so im(T0) is contained in
P0 and rank(T0)<=1. No invertible three-dimensional T0 exists.

This is not a smooth rank-preserving transport. The vertical rank still
jumps from zero to two, so Theory319's obstruction to a smooth global
parallelizing connection remains valid. Domain matching and smooth
parallel transport are different constructions on the same fixed Hilbert
receiver. No metric was changed to obtain this matching.

## 6. Exact receiver, source challenge, and non-claims

`apoly/theory320_rdic.py` checks actual rational projection data, literal
J,S, orientation, fixed metric, coefficient fibre, outer domain, signed
totalization, constant versus singular weight regimes, and every boundary
chain equation for the actual supplied T. It admits general boundary
cochain maps, not only the examples. Outputs bind threshold formulas to
the exact parameters. Wrong T, changed domain, sign, orientation, source
coefficient, numeric syntax or extra asserted conclusion reject.
`tests/test_theory320_rdic.py` reconstructs the regular and singular
boundary equations, the signed mixed cancellation, finite weighted-residue
controls, and literal hostile rejection. These finite tests do not prove
closedness or approximate a singular domain by numerical samples.

Post-blind read-only source challenge: mirrored Fucci--Stanfill,
`2609.19322v1`, *The spectral zeta-function of Sturm--Liouville operators
with N generalized point potentials*, was screened and its local-source
lines 199–295 and 560–586 read. The paper defines maximal/minimal
Sturm--Liouville domains, assumes measurable positive p,r, real locally
integrable q and lower semibounded minimal operators, and uses generalized
boundary values at limit-circle endpoints. Its point interactions use
phase times SL(2,R) matching of a boundary-value pair. This is a useful
hostile reminder that singular traces are not ordinary traces. It does
not supply the first-order cochain-domain theorem above: no claim of
selfadjointness, zeta regularization, or its second-order boundary
classification is transferred. All analytic arguments here are direct.

Source provenance, read-only paths:

- `../poly-assist/sources/arxiv/2609.19322v1/source.tar`, SHA256
  `788b73d89940c9b3829fb401d3bf995249ff868226b67283eb4e3d026f6bd42a`.
- `../poly-assist/sources/arxiv/2609.19322v1/source/NPointsPotentials.tex`,
  SHA256 `132811b43f8821547676ec48a3b8c11319b9fe473c6f4f9dc72f3c6cd5faf7a2`.

The mirror was neither downloaded into nor edited. A broad initial text
screen produced irrelevant transmission hits; the narrowed metadata screen
and the two specified primary-source excerpts determined this source scope.

No total cohomology, total spectral gap, Fredholm theorem, selfadjoint
total Laplacian, arbitrary singular-weight classification, solid tensor
exchange, perfectoid realization, lattice action or building globalization
is asserted. The discrete-Lie and condensed-perfectoid standing hard gates
remain open. This is a new analytic-domain producer in the named RDIC
receiver, with an exact obstruction to invertible rank-changing boundary
transport. Its geometric or solid adapter remains a separate obligation.
