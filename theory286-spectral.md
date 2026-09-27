# Theory286 — two-time spectral transport with quantitative error

Keep Theory285's operator Delta=B*B, B=[[L,cU],[0,L]],
L=4-x-x^-1-y-y^-1, U=alpha*w, |alpha|=1, c>0 and the named matrix frame.
One may use M=(4+2sqrt(3)+c)^2 as an upper norm bound; the companion uses
the simpler rational M=(8+c)^2. No finite quotient replaces this operator.

## From heat or resolvent to first response

For t>0 set A_H(t)=(I-exp(-tDelta))/t and
A_R(t)=(I-(I+tDelta)^-1)/t. Positive spectral calculus gives

    ||A_H(t)-Delta|| <= t M²/2,
    ||A_R(t)-Delta|| <= t M².

For the two-time response R_F(t)=2 A_F(t/2)-A_F(t), cancellation improves
the estimates to

    ||R_H(t)-Delta|| <= t² M³/12,
    ||R_R(t)-Delta|| <= t² M³/2.                   (1)

Here are all-scalar proofs, so these are not extrapolated matrix experiments.
For a>=0 the heat numerator after subtracting a is
g(a)=3-4exp(-a/2)+exp(-a)-a, with
g'(a)=-(1-exp(-a/2))² and g(0)=0. Since0<=1-exp(-s/2)<=s/2,
|g(a)|<=a³/12. For the resolvent the exact scalar remainder is

    2x/(1+tx/2)-x/(1+tx)-x
       = -t²x³/[2(1+tx/2)(1+tx)].

Denominators are positive and at least1; functional calculus yields(1).
This is a receiver-local quantitative adapter, not an altered Laplacian.

## Word and phase from noisy inserted observations

For each addressed v, apply tau(v^-1 (-)12), a norm-contracting functional.
Suppose raw heat or resolvent entries at BOTH times are each known to absolute
error eta. Their two-time combination has observation error at most5eta/t:
the coefficients are -4/t and1/t. Including (1), the uniform error from
b(v)=tau(v^-1 Delta12) is at most

    delta_H=t²M³/12+5eta/t,
    delta_R=t²M³/2+5eta/t.                        (2)

If |w|<=R is supplied, query the entire addressed ball of radiusR+1,
which has2*3^(R+1)-1 elements. Theory285 gives4c alpha at w, -c alpha at
its four distinct left neighbors and0 elsewhere. If delta<3c/2, w is the
UNIQUE largest-modulus measured coefficient, since4c-delta>c+delta.
Dividing that coefficient by4c estimates alpha with error at mostdelta/(4c).
This is a finite-window sufficient theorem with explicit cost and noise,
not a constant-query search for unbounded unknown support. A phase estimate
need not itself have modulus1 until normalized, which needs its own error.

For heat, minimizing (2) without external time constraints gives
t³=30eta/M³ and error proportional to M eta^(2/3); first-order bias/noise
balance gives error proportional to M sqrt(eta). These asymptotic comparisons
assume the same raw error model, and two-time data costs twice as many samples.
They are not claims about a physical measurement device or runtime speedup.

## Exact polynomial controls and finite tails

For positive Delta the degree-N heat Taylor remainder has norm at most
(tM)^(N+1)/(N+1)!, and a finite resolvent geometric truncation has remainder
at most(tM)^(N+1), by the exact identity with (I+tDelta)^-1 norm<=1.
Divide these by t when approximating A_F. This certifies polynomial
approximants without inferring infinite convergence from finite matrices.
The degree-two polynomial Richardson combination equals Delta exactly;
the uncomputed analytic tail remains bounded by(1), not magically zero.

Heat and resolvent responses are generally nonlocal. Unlike the exact
first-response theorem, this packet does NOT assert exact zero at distant
insertions for finite positive t. Erasing v-addresses still prevents
recovering w from the five-point limit's histogram. A supplied length bound
and verified eta are essential additional inputs to (2).

## Relation to the atlas

Moment order, insertion radius, time resolution and observation accuracy
are distinct resource axes. A collision can be addressed by a new observer
or by two-time cancellation, rather than merely extending a moment census.
This strengthens spectral/fold/RDIC metric transport on this named receiver.
It proves neither group-action rigidity nor the global benchmark obligations.
