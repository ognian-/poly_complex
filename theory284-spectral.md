# Theory284 — first framed response recovers unbounded word distance

Working proof for independent review. Keep the Theory283 receiver in
N(F2), L=4-x-x^-1-y-y^-1, c>0, and fixed matrix units. Put

    U=alpha*x^m, m>=0, |alpha|=1,
    Delta=[[L^2,cLU],[cU*L,L^2+c^2]],
    a_n=(id tensor tau)(Delta^n)12.

This is a theorem about this declared family, not reconstruction of arbitrary
unitaries, arbitrary graphs or the full ambient noncommutative law. The
trace is the canonical regular trace; the off-diagonal expectation has no
extra factor1/2. The scalar trace normalization remains as in Theory283.

## 1. All-m first-response theorem

Let N=floor(m/2)+1. Then

    a_0=...=a_(N-1)=0,
    a_N=alpha*c*(-N)                  if m=2N-1,
    a_N=alpha*c*4N(2N-1)             if m=2N-2.             (1)

In particular a_N is nonzero. To prove this expand a matrix-word path from
slot1 to slot2 in Delta^n. It uses an odd number k of off-diagonal factors,
alternately U and U*, and hence has net x exponent m from those factors
and scalar phase alpha. Each off-diagonal factor contributes one L, each
diagonal choice contributes either two L's or, in slot2, the scalar c².
Thus its total L degree is at most2n-k<=2n-1.

Every letter from an L factor changes the abelian x exponent by at most1.
For the regular trace to survive, those letters must cancel the exponent m.
Therefore m>2n-1 forces every term's trace to vanish. This argument does
not commute U past L and does not replace the regular trace by an abelian
trace: abelian exponent is used only as a NECESSARY condition for identity.

At n=N, terms with k>=3 or any scalar c² diagonal choice have L degree
at most2N-3<m, so their traces vanish. Only the N paths with exactly one
off-diagonal transition and all other factors L² survive. By trace cyclicity
each has coefficient alpha*c*tau(x^m L^(2N-1)). Consequently

    a_N=N*alpha*c*tau(x^m L^(2N-1)).                       (2)

For odd m=2N-1, every L factor must choose -x^-1: the coefficient is-1.
For even m=2N-2, exactly one of the2N-1 factors chooses the scalar4 and
all others choose -x^-1. A y letter cannot survive: its single occurrence
cannot cancel; positive x also leaves an exponent deficit. The coefficient
is4(2N-1). These arguments prove (1), including m=0,N=1. Coefficients from
free reduction cannot introduce further terms satisfying the extremal
exponent and length conditions. No interpolation in m is used.

## 2. Exact reconstruction and a bounded-observation obstruction

For known positive c and the stated family, the first nonzero index N and
the magnitude |a_N| determine m. The two possible magnitudes are Nc and
4N(2N-1)c, and are unequal. Dividing by the corresponding signed coefficient
recovers alpha. Thus the COMPLETE fixed-frame moment sequence determines
(m,alpha), although finite low scalar/corner observers do not.

No fixed finite prefix uniformly detects phase. For any requested depth d,
take m>=2d. Formula(1)'s vanishing argument gives a_n=0 for0<=n<=d.
Replacing U by -U conjugates Delta by diag(1,-1), so diagonal entries of
every moment agree and off-diagonal ones change sign. Up to d the FULL
matrix moment sequences agree; at N>d their off-diagonal moments differ.
This is an exact pair of finite-prefix-indistinguishable receivers for
every d, not a numerical near-collision or equality of complete measures.

Conversely, if m<=M is supplied, depth floor(M/2)+1 suffices within this
family. This is a guarded observer-depth bound that can guide an adaptive
search: increase the moment depth when the family parameter allows delayed
response; do not classify zero low-order response as absent coupling.
It says nothing about a universal optimal search schedule.

## 3. Heat and resolvent transport preserve the response delay

Theory283 gives a common compact positive spectral interval for Delta.
Consequently matrix functional calculus allows norm-convergent series:

    (id tensor tau)(exp(-t Delta))12
       =sum_(n>=0) (-t)^n a_n/n!,
    (id tensor tau)((z-Delta)^-1)12
       =sum_(n>=0) a_n/z^(n+1), |z|>||Delta||.

Their first nonzero terms are (-1)^N a_N*t^N/N! and a_N/z^(N+1).
These are genuine off-diagonal heat/resolvent observers with the same
delayed information. A scalar heat trace or diagonal-only fold cannot
recover alpha. Matrix-frame covariance remains necessary: an allowed
diagonal phase change conjugates these entries, so alpha is not an invariant
of the unframed operator's unitary class.

The inherited spectral gap and Fuglede--Kadison determinant729/64 remain
unchanged for this family. That invariance is supplied by Theory283's
infinite operator proof, not recomputed from the finite companion. No exact
spectral edge, finite Fox-H packet, arbitrary-deck approximation theorem or
higher-rank rigidity statement is inferred.

## 4. Receiver-local contribution to the atlas

This connects fold, RDIC/spectral, word factorization and reflective search
through a concrete residual: a bounded observer can erase a response whose
first possible degree is known exactly. Integer moment order, word length,
and von Neumann trace are different types; none is called a fractional cell
degree. Finite companions reconstruct group words; the all-m theorem and
analytic series above carry the unbounded conclusions.
