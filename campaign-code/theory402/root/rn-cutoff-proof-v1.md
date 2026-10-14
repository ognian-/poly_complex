# Sharp cutoff defect on the actual boundary

Let X be the boundary of F2 with uniform reduced-word cylinder measure,
nu([w])=1/(4*3^(|w|-1)) for nonempty w. Take s=a and b a different generator.
The canonical RN unitary is U_g f(x)=sqrt(r_g(x))f(g^-1 x). For g=a^n,
r_g(x)=3^(2ell-n), where ell is the common-prefix length of a^n and x.
These are the actual source conventions pinned by the402 finite checks.

For every m,n>=1 put
f=1_[a^(m-1)b]-1_[a^(m-1)b^-1]. Then f is a nonzero level-m Haar detail.
There is no cancellation in either a^n cylinder image. U_g f is exactly
3^(n/2) times the analogous difference at level m+n. Its two cylinders have
equal measure and share a parent, so E_m U_g f=0 while E_m f=f.
The source and image norms agree, with square2/(4*3^(m-1)). Thus the norm
of [E_m,U_g] is at least1. For any orthogonal projection E and unitary U,
the commutator is off-diagonal relative to E: its two blocks are E U(1-E)
and -(1-E)U E. Their norms are at most1 and they have orthogonal domains
and ranges, giving the upper bound1. Consequently the norm is exactly1
for every positive cutoff and positive power, without an asymptotic limit.

This proof also applies to E_m tensor1 with an x-independent unitary fibre
action V_g: use f tensor xi and retain V_g xi. It makes no assertion about
a coupled fibre heat generator.

For the scalar hierarchical L=sum_(j>=1)b^j D_j, b>=9, the same vector
gives the heat-commutator lower bound
exp(-t*b^m)-exp(-t*b^(m+n)). Given0<t<=1/b, choose m>=1 so that
u=t*b^m is in[1/b,1]. The function exp(-u)-exp(-b^n*u) has one maximum,
so its minimum on that interval is attained at an endpoint. At the left
endpoint its value is at least exp(-1/b)-exp(-1), strictly greater than
1/2-1/b>=7/18. At the right endpoint it is at least exp(-1)-exp(-b),
strictly greater than1/3-1/(1+b+b²/2)>=1/3-2/101>1/4. The elementary
inequalities used are2<e<3, exp(-x)>=1-x and exp(x)>1+x+x²/2 for x>0.
Hence the heat commutator stays above1/4 as t decreases to zero even for
the fixed generator a. This is compatible with strong convergence to the
identity; it excludes these norm-approximate-equivariance routes.

The exceptional m=0 projection has the earlier rank-one formula strictly
below1. Normalized algebra traces, the stationary UCP average, relative
fibre gauges and arbitrary changed heat generators are different receivers.
This argument does not exclude strong/weak approximation or a new geometric
representation. Original state/core/clock maps remain pending.
