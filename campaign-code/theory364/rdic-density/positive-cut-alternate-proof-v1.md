# An independent positive-cut law producer for the same original clock

This preserves an alternate complete analytic proof path prompted by the
actual returned primary2609.22952v1. Its Stieltjes/Laplace diagram is a
mechanism suggestion; every rate and branch below is computed for the actual
original Ψ, independently of the Gamma–Dirichlet proof. The finite-parameter
stable/BFRY source examples are not substituted for this clock.

## Boundary values of the exact logarithmic exponent

Extend Ψ(z) to C minus the nonpositive real axis by the principal logarithm:

    Ψ(z)=(1/2)∫_0∞ e^(−x)log(1+3z/(4x²))dx.

The integral is holomorphic there: near x=0 only the integrable logarithm
occurs, and compact subsets avoid its moving zero; the exponential tail
controls the rest. At z=−r+i0, r>0, let b=√(3r)/2. Its exact boundary is

    Ψ(−r+i0)=B(r)+(iπ/2)(1−exp(−b)),
    B(r)=(1/2)∫_0∞ e^(−x)log|1−b²/x²|dx.

The real singularity at x=b is logarithmic and integrable. If desired its
literal special-function evaluation is

    B(r)=log b+γ+(1/2)[exp(b)E1(b)−exp(−b)Ei(b)],

where E1(b)=∫_b∞exp(−x)dx/x and Ei(b) uses its real principal value.
To check this, split log|1−b²/x²| into log|x−b|+log(x+b)−2log x.
The two elementary integrations by parts give
∫exp(−x)log(x+b)dx=log b+exp(b)E1(b) and
∫exp(−x)log|x−b|dx=log b−exp(−b)Ei(b), with the same real principal
value in the latter. Their sum gives the displayed B. It is not a complex
Ei branch chosen opportunistically to force a positive answer.

For a clock time0<v<2 set β=v/2∈(0,1), L_v(z)=exp(−vΨ(z)) and

    κ_v(r)=−Im L_v(−r+i0)/π
      =(1/π)exp(−vB(r))
              sin[(vπ/2)(1−exp(−√(3r)/2))].

Its sine angle lies strictly between0 andπ, so κ_v(r)>0 for every r>0.
Near r=0, B(r) tends to0 and the imaginary exponent has the above explicit
linear b term; therefore

    κ_v(r) ~ (v√3/4)√r.

At infinity B(r)=(1/2)log r+(1/2)log(3/4)+γ+o(1), whence

    κ_v(r) ~ [C_v sin(πβ)/π]r^(−β),
    C_v=exp(−vγ)(4/3)^β.

The real large-r limit follows either from the E1/Ei formula by integration
by parts, or by splitting the original real logarithm at x=√r/2: its only
moving logarithmic singularity lies in an exponentially small tail.

## Stieltjes inversion with the contour bounds retained

On the same slit plane L_v(z)=O(|z|^(−β)) on large keyhole circles,
including their approaches to the cut. One way to verify uniformity is to
write the exponent as its constant plus(1/2)log z and split the residual
logarithm at x=(√3/4)√|z|. On the first part the residual is uniformly
bounded and tends to0 by dominated convergence on every fixed x interval.
The remaining exponentially small x tail contains at most a simple logarithmic
singularity in x; its absolute integral is bounded by an exponentially small
multiple of a polynomial in√|z| and log|z|, uniformly in the angle. This
also proves the claimed uniform decay. At small circles L_v is bounded and
tends to1; the original log integral has limit0 by rescaling x=O(√|z|).

Apply Cauchy's formula on a keyhole contour around the negative axis to
L_v(ζ)/(ζ−z), with z off the cut. The large-circle contribution is
O(R^(−β)) and the small-circle contribution is O(ε). Upper and lower
cut values are complex conjugates. Taking the limits, using the explicit
boundary estimates to dominate both tails, gives the exact identity

    L_v(z)=∫_0∞ κ_v(r)/(z+r)dr.

At z=s>0 this is a Stieltjes transform with a strictly positive density.
Monotone convergence as s decreases to0 shows

    ∫_0∞ κ_v(r)/r dr=L_v(0)=1.

Thus π_v(dr)=κ_v(r)dr/r is a literal normalized rate probability. Draw a
rate R from π_v and then an independent unit exponential E; the variable
E/R has the strictly positive ordinary density

    f_v(x)=∫_0∞ exp(−rx)κ_v(r)dr,       x>0.

Tonelli proves normalization and
∫exp(−sx)f_v(x)dx=∫κ_v(r)/(s+r)dr=L_v(s). This supplies the original
clock, including its state, without presupposing either a Dirichlet mean or
a density of a stable variable. Derivatives on x>0 are controlled by the
exponential r damping, so f_v is smooth and completely monotone there.

The endpoint estimates further give

    f_v(x) ~ C_v x^(β−1)/Γβ                 at x=0,
    f_v(x) ~ [v√(3π)/8]x^(−3/2)             at x=∞.

For the first relation rescale r=t/x using its large-r asymptotic; the
integral is Γ(1−β) and Euler's reflection identity supplies1/Γβ. For
the second use its small-r asymptotic and Γ(3/2)=√π/2. Dominated splitting
at a fixed cutoff justifies both Laplace endpoint limits. These are density
asymptotics for the thinner clock, not an unsupported general density-tail
claim inferred solely from a Laplace asymptotic.

## Every u>0, and the exact limit of the FoxH connection

For arbitrary u>0 choose integer n>u/2 and v=u/n<2. Sum n independent
copies of this positive rate-mixture variable. The density is the genuine
n-fold positive convolution f_v^(star n), smooth on(0,∞), normalized by
Tonelli, and its Laplace transform is

    L_v(s)^n=exp(−uΨ(s))=L_u(s).

Laplace uniqueness identifies it with μ_u. In particular positivity for
large u does not require pretending the sine in κ_u is positive: when u>2
that sine can change sign. The positive thinner-clock convolution is the
declared construction. The same finite Beta convolution integral gives the
all-u small-value asymptotic C_u x^(u/2−1)/Γ(u/2), consistent with the
independent Gamma–Dirichlet proof. That proof supplies the full all-u moment
strips and quantitative stick truncation without a delicate all-u tail
convolution argument.

Each rate component has the elementary positive FoxH kernel

    r exp(−rx)=r H_(0,1)^(1,0)(rx | bottom(0,1)),

equivalently the same elementary MeijerG kernel. Thus the literal clock is
a positive mixture of actual elementary FoxH kernels, followed by a finite
positive convolution for larger u. Its heat action is exactly
Q_u=∫_0∞ T_x f_u(x)dx on the SAME joint heat. All integrals have the
positive-real branch and probability normalization explicitly supplied.

This is an actual positive-heat mixture port at the written mathematical
level. It is not a claim that f_u itself is a single finite-parameter FoxH
function, that its Mellin transform is a finite Gamma quotient, or that an
existing native FoxH callable accepts this rate measure. Those comparison
and native realization operands remain pending. Retain the independent
Gamma–Dirichlet and positive-cut proof paths in the atlas proof forest.
