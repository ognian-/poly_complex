# Actual probability cells of the original infinite-mean clock

The frozen root question asks for actual law cells rather than the already
certified Thorin cells. Let S_u have the inherited original probability law
E exp(-a S_u)=exp(-u Psi(a)), with the original positive logarithmic integral.
S_u>0 almost surely and E S_u=infinity for every u>0, as proved in Theory360.
Neither finite-mean Stein assumptions nor a finite-atom replacement is used.

Fix positive rate a and Y=exp(-a S_u), so0<Y<1. Its exact moments are

    m_j = E Y^j = exp(-u Psi(j a)).

Theory358 gives outward elementary exponential/logarithm kernels and the
monotone clock-integral enclosure argument. The new constructor divides
[eta,R] into dyadic strata [eta,2eta], [2eta,4eta], ..., cutting the final
stratum at R, then uses monotone rectangles within each. This concentrates
resolution near the logarithmic endpoint instead of repeating the earlier
uniform512-cell quadrature. The same original near-zero integral bound and
infinite-tail bound are retained. Summing outward bounds on positive
rectangles gives certified Psi enclosures, not floating quadrature.
Outward exponential enclosures then give actual m1,m2,mN intervals. The
Thorin rectangle nodes are only quadrature nodes of that integral; they do
not become atoms of S_u. This is a new passage from those clock enclosures
to an actual law-cell probability.

For rational0<l<r<1, put c=(l+r)/2 and d=(r-l)/2. For all y in[0,1],

    1-(y-c)^2/d^2 <= 1_[l,r](y).

Inside the cell the left side is at most1; outside it is at most0. Positive
expectation proves

    P(l<=Y<=r) >= max(0,1-(m2-2c m1+c^2)/d^2).

If supplied intervals are m1 in[L1,U1], m2 in[L2,U2], use U2-2c L1+c^2
for the upper bound on the squared deviation, since c>0. For integer N>=1,

    mN <= r^N+(1-r^N) P(Y>r).

This follows by bounding Y^N by r^N on Y<=r and by1 on its complement.
Therefore an actual lower bound LN on mN gives

    P(l<=Y<=r) <= 1-max(0,(LN-r^N)/(1-r^N)).

The actual S_u cell is[-log(r)/a,-log(l)/a]. No density, absence of endpoint
atoms, or numerical Laplace inversion is needed for these closed-cell
inequalities. The interval is a bound on the inherited actual law, not an
alternative law with the same finitely many observations. The native
fixture uses u=a=1,l=1/20,r=19/20,N=64 and512 outward quadrature cells.
It retains the near-zero omission, within-cell monotone bound and infinite
tail errors of each Psi evaluation. A coarse resource can return[0,1]; it
must not claim informative resolution in that case. Neither universal cell
resolution nor identifiability from finitely many measurements follows.

This creates an effective bounded original-clock law-cell producer, suitable
as a guarded input to the law-chart/Fox-H/Stein investigation. It supplies
no full chart inverse or Fox-H formula. The fresh smooth flat-test hostile
from the corpus pass also remains relevant: infinitely differentiable does
not license integrating a Taylor series about one point.
