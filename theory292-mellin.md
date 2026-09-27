# Theory292 — a genuine unequal-slope Mellin–Barnes receiver

Let a,beta,b>0 and p,q,M be positive integers. For a supplied logarithm
ell=u+i theta, set G(s)=Gamma(a s)^p Gamma(b-beta s)^q exp(-s ell).
Take c=b/(2 beta) and d=(b+M-1/2)/beta. If

    delta=(p a+q beta)pi/2-|theta|>0,

both upward integrals converge absolutely. Their normalized difference,
right minus left, is the sum of residues at s_n=(b+n)/beta, 0<=n<M.
Each pole has order q. This changes the relative pole spacings; it is not
a common translation of the inherited family.

Writing h=s-s_n, the regular leading factor is
(-1)^((n+1)q) Gamma(a s_n)^p/(n! beta)^q. Its logarithmic jet has

    a1=p a psi(a s_n)+q beta(gamma-H_n)-ell,
    aj=p a^j psi^(j-1)(a s_n)/j! +q beta^j(zeta(j)+(-1)^j H_n^(j))/j.

Multiply that leading factor by exp(-s_n ell) and the h^(q-1)
coefficient of exp(sum a_j h^j). The factor beta^(-q) and the beta^j
jets cannot be erased by folding the pole family.

## Uniform analytic proof

Apply the inherited beta-integral/half-integer bound to Gamma(a s) on
[a c,a d], and to Gamma(b-beta s+M) on [1/2,M+b/2]. Recurrence divides
the latter by M factors of modulus at least beta |t|. For
|t|>=T>=max(1,1/beta), discarding these denominators is safe.
The half-integer polynomial factors obey
N+1+a|t|<=max(1,a)(N+1+|t|), and likewise for beta.
Thus, with the explicitly recorded C,A,D,

    |G(x+it)|<=C exp(-xu)(A+|t|)^D exp(-delta |t|)

uniformly for c<=x<=d. Integrating this polynomial/exponential majorant
gives the two vertical tails; multiplying by rectangle width gives the
horizontal cap bound. Both tend to zero. Counterclockwise orientation
is right upward minus left upward, so the residue theorem proves the
transfer. The pole separation follows from c>0, d between consecutive
right poles, and the left poles lying in the nonpositive real axis.

The native pilot has slopes2 and1/2, q=2 and two crossed poles. The code
retains exact symbolic Gamma constants and supplies bounds, not individual
contour values. Eighteen independent direct Taylor products test the
residues; the unit-slope slice agrees with the necessary parent input.
Six branch/slope/sector/truncation controls reject. The bounded executor
does not claim arbitrary Fox-H completeness.

Primary identities rechecked at [DLMF5.7.E3](https://dlmf.nist.gov/5.7.E3),
[5.12.E1](https://dlmf.nist.gov/5.12.E1), and
[5.4.E4](https://dlmf.nist.gov/5.4.E4). The scaled contour theorem and
uniform constants are the local argument above. Automatic promotions=0.
