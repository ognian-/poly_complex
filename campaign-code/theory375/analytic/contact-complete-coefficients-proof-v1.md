# Complete contact heat coefficients and a retained central conditional law

Advisory reconstruction on the actual compact contact family. The baseline
complete spectrum in Theory368 and its Theory369/370 asymptotic comparisons are
inputs. In particular Theory370 already proves a full moving two-sector law and
critical crossover. The current paper/source action38 has been read at the actual
primary `../poly-assist/sources/arxiv/2609.28380/source/main.tex`, lines303–435;
its leading derivative terms are source-scoped. The new calculation supplies
FULL heat coefficients from the actual complete spectrum, and separately finer
fixedu4 central-conditioned data. It does not relabel the old toral weak limit.

The actual metric is g_{ell,h}=h ell² dx²+h ell^{-2}dy²+4h^{-1}(dc-xdy)²,
with geometric volume2sqrt(h), positive Laplace-Beltrami units, fixedell>0,h>0.
Its toral eigenvalues are4pi²(ell^{-2}p²+ell²q²)/h, p,q inZ. Its central
eigenvalues are pi²h n²+(2pi|n|/h)(2j+1), n!=0,j>=0, with |n| copies in each
sign sector. These complete signed multiplicities are essential.

## Full local heat coefficients, including the previously omitted terms

At base heat timet>0, summing EVERY Hermite level gives central trace

    C_t(h)=sum_{n>=1} n exp(-pi²h t n²)/sinh(2pi t n/h).

Let F_t(x)=x exp(-pi²h t x²)/sinh(2pi t x/h), extended evenly with
F_t(0)=h/(2pi t). The toral Poisson sum equals h/(4pi t) plus an exponentially
small remainder for fixedell,h. The even central Poisson sum gives
sum_{n>=1}F_t(n)=int_0^infinity F_t(x)dx-F_t(0)/2+O(t^M) for everyM.
The two root terms cancel EXACTLY.

Here is a full justification of that remainder, avoiding an unjustified fixed
Euler–Maclaurin remainder. With v=sqrt(t)x,
F_t(x)=h/(2pi t) exp(-pi²h v²) psi(2pi sqrt(t)v/h), psi(z)=z/sinh(z).
For fixedh and0<t<=t0, psi and all its real derivatives have polynomially
bounded seminorms, uniformly at the scaled argument. Multiplying by the
Gaussian gives a bounded family in the Schwartz space ofv. Integration by
partsN times in the Fourier transform bounds its integer nonzero Poisson
terms by Ct^{-3/2}(sqrt(t)/|k|)^N. Summing|k|^{-N}, N>1, makes the error
O(t^{(N-3)/2}); N may be chosen arbitrarily large. The standard Poisson formula
on each Schwartz member follows, for example, by uniformly summing its
periodization and Fourier series. The toral Gaussian Poisson remainder is
also beyond every power. This proof is at FIXED metric parameters; it supplies
no uniform collapse/time interchange.

Expand the actual entire-even-at-zero expression on realz:

    psi(z)=1-z²/6+7z⁴/360-31z⁶/15120+127z⁸/604800+O(z10).

The global real remainder after degree8 is bounded byC|z|10: nearzero Taylor
gives that bound, and outside a compact interval psi is bounded while the
degree8 polynomial is bounded by a constant times|z|10. Gaussian integration
therefore gives a rigorously integratedO(t5) relative remainder. For
Tr exp(-tH)~(4pi t)^(-3/2) sum a_m t^m, the coefficients are

    a_m=2sqrt(h) b_m h^{-3m},
    (b0,b1,b2,b3,b4)=(1,-1/3,7/30,-31/126,127/360).

In particular the NEW complete values are

    a3=-31/63 h^{-17/2},           a4=127/180 h^{-23/2}.

This independently recovers the already accepted a0,a1,a2 as a normalization
check necessary to this new proof, rather than a replay for trust. All complete
heat coefficients are independent of fixedell locally; the global heat trace
and lattice spectrum still depend onell. Dividing by normalized probability
volume instead of geometric volume would changea_m and is not done here.

The inherited exact covariant derivative norms are|nablaRic|²=64h^{-9},
|nabla²Ric|²=384h^{-12}, and scalar derivatives vanish. IF the imported primary
formula at303–323 is used with its stated constants, its full integrated
remainders on THIS receiver must therefore equal

    integral P3 dVol=-107/315 h^{-17/2},
    integral P4 dVol=55/84 h^{-23/2}.

These are actual integrated receiver values conditional on those imported
leading-term conventions. They are not universal pointwise tensor formulas
for P3/P4, nor an independent verification of the cited BGO/Gilkey constants.
The spectral a3,a4 values themselves do not depend on importing those constants.
Thus the actual three full coefficients in the source collapse diagnostic are
now controlled alongh>=1, with its source geometric assumptions still distinct.
The source isospectral compactness theorem is not invoked: volumea0 varies.

## Fine fixedu4 central law behind a vanishing full-sector mass

Set h=m² and use the entire original Gamma weightq4(lambda)=exp[-4Psi(lambda)].
Let c4=exp(-4gamma)(4/3)². The exact inherited remainder gives
q4(lambda)=c4 lambda^{-2} exp[-4J(3lambda/4)], with0<J<=4/(3lambda).
Keep every central label(n>=1,sign±,copya=1,...,n,j>=0), and map ONLYj to
v=j/h². The unnormalized pushed weight of each signed copy atv_j is

    c4 h^{-2}[pi²n²+4pi n v_j+2pi n/h²]^{-2}
       *exp[-4J(3lambda_{n,j}/4)].

For fixedn the complete j Riemann sum converges weakly to
c4[pi²n²+4pi n v]^{-2}dv onv>=0. The clock correction is uniformlyO(1/h)
over all central labels, because lambda>=pi²h. No finite mean of the clock
is required. The global mass majorant is explicit: monotonicity in j and
q4<=c4 lambda^{-2} imply

    C4(h) <= c4 zeta(2)/(2pi³)+2c4 zeta(3)/(pi4 h²),
    C4(h) -> Cinf=c4 zeta(2)/(2pi³)>0.

Indeed int_0^infinity[pi²n²+4pi n v]^{-2}dv=1/(4pi³n³). Multiplying by2n
accounts for signs AND copies; the endpoint term is2c4/(pi4 h² n³).
This summable bound justifies the joint limit acrossn. The actual central
CONDITIONAL probability converges on the disjoint union overn,sign,copy of
the v half-lines to

    c4/Cinf [pi²n²+4pi n v]^{-2}dv       per signed copy.

Its n marginal is n^{-2}/zeta(2); signs are equally likely and thecopy index
is uniform in{1,...,n} given n. This is a distinct fine observation from the
old criticalu↓3 product law, where n itself escapes. Here n remains an actual
integer and its multiplicity labels do not become a uniform continuous fibre.

Tightness is quantitative. The n tail is bounded by constants times
sum_{n>N}n^{-2}+h^{-2}sum_{n>N}n^{-3}. Forv>R>=2, the monotone quadrature bound
uses an integral starting atR/2 plus its endpoint term. The integral n sum is
sum_n1/[4pi(pi²n²+2pi nR)]. Split n<=sqrt(R) and n>sqrt(R). The first part is
at most a constantR^{-1/2} by bounding1/n<=1, the second at most a constant
sum_{n>sqrt(R)}n^{-2}<=constantR^{-1/2}. Endpoint terms obey the same tail
bound. C4(h) has positive limiting mass, so normalized tails vanish uniformly
for sufficiently largeh. Finitely many remainingm each give an ordinary tight
probability. Hence this is a WHOLE central-conditioned tight law.

For the full contact state, the toral block0<=p,q<m gives B4(m²)>=
m²q4(4pi²(ell^{-2}+ell²)). At ell1 this is m²q4(8pi²), the inherited
isotropic block. Thus its ACTUAL central mass is bounded by
[c4zeta(2)/(2pi³)+2c4zeta(3)/pi4]/[m²q4(4pi²(ell^{-2}+ell²))], and tends0.
Retaining both
sectors in their explicit disjoint observable space gives the old fulltoral
limit with newly certified central-data bookkeeping; this is not a newfirst
origin claim for that already proved coarse limit. A changed central observer
does not restore a fixedB(H) normal-state limit or produce the original81/core,
period, RDIC, fixed-expectation or physical-state map. Those producers remain
explicitly pending. All constructions here retain the actual compact seams,
absolute Laplace units and geometric trace versus normalized algebra trace.
