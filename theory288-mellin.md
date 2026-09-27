# Theory288 — shifted Gamma families with canceled pole lattice

For integers N,r>=1, real a and a supplied logarithm ell=u+i theta with
delta=r*pi-|theta|>0, consider the inverse Mellin integrand

    G(s)=Gamma(s+a)^r Gamma(N-s-a)^r exp(-s ell).

Write z=s+a, q_N(z)=product_(j=1)^(N-1)(j-z), D=r(N-1).
Gamma recurrence and reflection give EXACTLY

    G(s)=exp(a ell) q_N(z)^r (pi/sin(pi z))^r exp(-z ell). (1)

We use two upward vertical lines z=1/2 and z=N+1/2. The apparent poles
at z=1,...,N-1 cancel: the ORIGINAL two Gamma arguments are positive
integers there. The first genuine intervening pole is z=N, of order r.
This is an analytic receiver, not only a formal residue identity.

## Explicit convergence certificate

For x between the two lines, |q_N(x+iy)|^r <= (N+|y|)^D.
On either vertical line |sin(pi(x+iy))|=cosh(pi y)>=exp(pi|y|)/2.
For T>=1 the total normalized tail outside [-T,T] on z=c+iy is at most

    (2pi)^r/pi * exp((a-c)u-delta T)
      * sum_(k=0)^D binom(D,k)(N+T)^(D-k) k!/delta^(k+1). (2)

This follows by expanding (N+T+v)^D and integrating v^k exp(-delta v).
On the two horizontal caps, |sin(pi(x+iT))|>=sinh(pi T), so their
total normalized integral is bounded by

    N(2pi)^r/[pi(1-exp(-2pi))^r] * (N+T)^D
      * exp(a u) max(exp(-u/2),exp(-(N+1/2)u)) exp(-delta T). (3)

Both tend to zero. Residue theorem with RIGHT upward minus LEFT upward
therefore gives the native contour-transfer law

    H_right(ell)-H_left(ell)
       =exp((a-N)ell)(-1)^(Nr)
          [h^(r-1)] q_N(N+h)^r (pi h/sin(pi h))^r exp(-ell h). (4)

The orientation, strict sector and canceled lattice cannot be erased.
Multiplicity requires the (r-1)-jet. The polynomial factor increases
the tail budget even though it cancels intermediate poles.

## A finite differential operator gives the actual value

Let H_r be Theory287's paired-Gamma receiver on z=1/2. Absolute
exponential decay, uniformly on compact substrips, justifies all finitely
many derivatives under the integral. Hence

    H_left(ell)=exp(a ell) product_(j=1)^(N-1)(j+partial_ell)^r H_r(ell),
    H_r(ell)=P_(r-1)(ell)/(1-(-1)^r exp(ell)).             (5)

For r=1 this simplifies to (N-1)! exp(a ell)/(1+exp(ell))^N.
At apparent removable denominator zeros we first cancel the simple
zero and differentiate the resulting analytic series, rather than
differentiate undefined values. In the bounded implementation r<=3,
P_0=1, P_1=-ell, P_2=(ell^2+pi^2)/2. These recover Theory287 at N=1
and supply genuinely shifted/factored N=2,3 receivers.

The written theorem holds for every positive integer N,r. The supplied
native executor is deliberately bounded to N,r in 1..3 and rational
parameters under the inherited parser bounds. It computes symbolic
values, canceled pole addresses, exact residue polynomials, derivative
requirements and positive tail certificates. It performs no numerical
contour quadrature and makes no general Fox H convergence assertion.

## Authority, checks and next frontier

Gamma recurrence, reflection and beta identity were checked against
[DLMF recurrence](https://dlmf.nist.gov/5.5.E1),
[DLMF reflection](https://dlmf.nist.gov/5.5.E3), and
[DLMF beta function](https://dlmf.nist.gov/5.12.E1).
The new contour bounds and receiver composition are derived above.
The executable companion independently checks the finite differential
operator's r=1 beta specialization, N=1 parent reduction, multiplicity,
removable values and strict parser/sector hostiles. This is not a
kernel-checked proof of contour integration.

Unequal Gamma powers, noninteger relative shifts and arbitrary slopes
remain outside this receiver. Their uncanceled pole families cannot be
handled by silently reusing the polynomial q_N or this tail bound.
The next analytic target is unequal multiplicities with an explicit
new pole separation and vertical decay estimate.
