# Shifted actual-AF zeta and bounded meromorphic evaluation

Root research awaiting independent review and public admission. The question
was frozen in the full396 successor scope: evaluate the actual ordered
interleaving spectrum, preserving its finite kernel and PF/Hilbert distinction.
The actual395 path construction supplies kernel dimension104436, an additional
positive eigenspace of dimension314568 at eigenvalue4, and eigenvalues

    b_n=(26*6^n-6)/5, multiplicity419004*3*36^n,
    t_n=(46*6^n-6)/5, multiplicity419004*32*36^n, n>=0.

The following results consume that spectrum; they do not infer it from an
abstract A3 tensor tower. Every Hilbert heat trace subtracts104436. The
normalized nontracial PF state is a different functional.

Set delta=6/5, a=26/5, c=46/5 and

    F_u(s)=sum_(n>=0)36^n (u*6^n-delta)^(-s).
    Z(s)=314568*4^(-s)+419004*(3F_a(s)+32F_c(s)).

The positive real eigenvalues specify the branch. Absolute convergence is
exactly Re(s)>2. Expanding the positive-ratio binomial series and summing the
geometric n-series in that half-plane gives

    F_u(s)=u^(-s) sum_(j>=0)
       (s)_j/j! * (delta/u)^j / (1-6^(2-s-j)).

Absolute convergence justifies exchanging the sums: delta/u<1 and the
n-series has ratio36*6^(-Re(s))<1. On any compact s-set away from the
displayed denominator zeros, the binomial coefficients have a uniform
polynomial majorant and the j-series is normally convergent. This formula
therefore gives the meromorphic continuation to C. In Re(s)>2, Tonelli
followed by absolute complex integration gives the genuine Mellin identity

    integral_0^infinity t^(s-1)(Tr_H exp(-tS)-104436)dt = Gamma(s) Z(s).

Outside that half-plane Gamma(s)Z(s) is its meromorphic continuation, not
an assertion that the original integral converges.

## Complete zeta pole set

Write s_jk=2-j+2*pi*i*k/log6 for j>=0 and integer k. At each such point
only denominator j vanishes. Its derivative is log6. Thus the putative
residue of Z is

    419004/log6 * (s_jk)_j/j! * delta^j
       * (3*a^(-2-2*pi*i*k/log6)+32*c^(-2-2*pi*i*k/log6)).

For k=0,j>=2, the rising factorial has a simple zero, so the singularity
is removable. For k=0,j=0,1 the residues are nonzero, giving real poles
at2 and1. For k!=0 the rising factorial never vanishes. The two remaining
terms cannot cancel: their absolute values are3/a² and32/c², which are
unequal (the latter is larger). Every nonreal s_jk is consequently an
actual simple pole. This classifies the pole set, including cancellations,
rather than merely listing possible denominators.

For m>=0, the removable real value has the finite formula

    Z(-m)=314568*4^m +419004 sum_(u=a,c) mult(u) * [
      sum_(j=0)^m (-m)_j/j! *delta^j*u^(m-j)/(1-6^(2+m-j))
      +(-1)^m*delta^(m+2)/((m+1)(m+2)*u²*log6) ].

Indeed only j<=m survive directly; j=m+1 vanishes; j=m+2 has a removable
0/0, whose numerator derivative is(-1)^m*m!/(m+2)!, and all later terms
vanish. Normal convergence near -m justifies termwise specialization.
This written formula is broader than the first bounded evaluator, which
explicitly excludes unresolved or removable denominator points.

## Certified finite evaluator

`shifted_af_zeta_v1.py` fixes Re(s) in[-1,4], |Im(s)|<=8, hence |s|<9.
It uses exact rational arguments and384-bit complex balls. For j>=12,

    |(s)_j/j!| <= binomial(j+8,8),
    |1-6^(2-s-j)| >= 1-6^(-9) > 1/2,
    u^(-Re(s)) <=46/5, delta/u<=3/13.

For a truncation before J>=12, the ratio of consecutive positive majorant
terms is at most q_J=(3/13)(J+9)/(J+1)<1. Consequently an absolute error
bound for the full Z tail is

    419004*35*2*(46/5)*binomial(J+8,8)*(3/13)^J/(1-q_J).

The code selects J<=192 so this rational majorant is below2^(-bits-80),
then encloses every finite exponential, denominator and sum by Arb balls.
It rejects a denominator containing0. After adding the proved tail radius,
it optionally multiplies by the rigorously enclosed Gamma(s). It returns
only when both final real/imaginary interval widths are below2^(-bits),
for requested24..80 bits. Gamma singularities or excessive near-pole
uncertainty give a bounded rejection; no approximate value is promoted.

Five changed values were evaluated, including -1+i, an actual nonreal
pole neighbourhood at2+(175337/50000)i, and a Gamma-product value. Two
Re(s)=3 values were independently reconstructed from72 levels of the
original spectrum. Since u*6^n-delta >=(u-delta)*6^n, their direct-tail
bound is

    419004*(3/4³+32/8³)*6^(-72)/(1-1/6).

Both independent enclosures overlap the continued-series enclosures.
Four controls reject the real pole2, the currently excluded removable
point0, an out-of-budget argument and replacement of Hilbert trace by PF
state. These controls distinguish actual negative mathematical values from
invalid requests. The callable/public integration and skeptical reconstruction
remain outstanding; this file does not itself admit a native constructor,
original physical generator, canonical Pearson–Bellissard operator or
benchmark completion.
