# Uniform two-pole transfer through a Gamma collision

Use the actual independent positive Gamma probability receiver of Theory294:
a=nu r, b=mu(r+epsilon), all positive. Its heat trace has Mellin kernel

    M_e(z)=Gamma(z)Gamma(nu(r-z))Gamma(mu(r+e-z))
             /(Gamma(nu r)Gamma(mu(r+e))).

Fix a compact parameter box r in [r0,r1], nu,mu in [v0,v1], with r0,v0>0.
Choose 0<eta<min(r0/2,1/(4v1)), |e|<=eta and a fixed d with
eta<d<1/v1-eta. The moving contour Re z=r+d lies to the right of
both first poles r,r+e and to the left of both second poles. On the
original contour Re z=r-2eta every Gamma argument has positive real part.
There are no collisions with Gamma(z)'s nonpositive poles.

For e!=0, shifting to r+d gives, with the right-shift minus-residue sign,

 H_e(t)=P_e(t)+R_e(t),
 P_e(t)= t^-r/[Gamma(nu r)Gamma(mu(r+e))]
   *[Gamma(r)Gamma(mu e)/nu
       +Gamma(r+e)Gamma(-nu e)t^-e/mu].

This formula keeps BOTH leading poles even when e is negative. Each
summand diverges as e tends to zero; their sum does not. The collision
value is

 P_0(t)=Gamma(r)t^-r/[nu mu Gamma(nu r)Gamma(mu r)]
           *[log t-psi(r)-gamma_E(nu+mu)].

Indeed write Gamma(mu e)=1/(mu e)-gamma_E+O(e) and
Gamma(-nu e)=-1/(nu e)-gamma_E+O(e), then differentiate
Gamma(r+e)t^-e. This is a divided difference, not two independently
bounded residues. It remains the correct crossover when e log(t) is
order one; replacing t^-e by 1 nonuniformly loses that regime.

Uniform remainder theorem: there is C depending only on the compact box,
eta and d such that |R_e(t)|<=C t^(-r-d) for t>=1. On the shifted line
the two scaled Gamma arguments stay a fixed distance from every pole,
uniformly in parameters. Uniform Stirling bounds give an integrable
polynomial times exp[-pi(1+nu+mu)|Im z|/2]. Horizontal segments vanish
uniformly, so Mellin inversion and the contour shift give the bound.
This proof includes e=0 by dominated convergence on the remainder contour.
It is stronger than the earlier fixed-parameter leading term; it does not
give an explicit optimal numerical C. For complex t the same argument
works on closed subsectors |arg t|<pi(1+2v0)/2, with a chosen Log and
the original heat integral's continuation specified separately.

The receiver, positive trace and branch are fixed. This is not a group or
tube-algebra spectrum, an L2-torsion theorem, or an absolute compact octic
period comparison. Pole multiplicity is indispensable: erasing either
term yields a divergent limit. Exact Laurent coefficients and a numerical
positive-integral comparison are distinct validation layers.

Primary analytic tools: [DLMF gamma asymptotics](https://dlmf.nist.gov/5.11)
and [Mellin contour asymptotics](https://dlmf.nist.gov/2.5).
