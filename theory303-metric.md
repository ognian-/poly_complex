# Theory303 — uniform weak-data obstruction and an exact probe-design law

The Theory302 independent review suggested a stronger norm for its separator.
We prove it here and pair it with a native, tightly scoped design theorem.

For the two addressed height1/2 triples already specified there, let A_i be
the differences of w_i w_i^T and c_i=i. Their sum is zero and their constant
energy blocks agree. At z=−t, t≥0, their complete boundary-response difference is

 ΔR_e(−t)=sum_i A_i/[1+t(1+e c_i)]
          =−e t sum_i c_i A_i/[(1+t)(1+t+e c_i t)].

For e>0, each denominator is at least(1+t)^2 and 4t≤(1+t)^2. Thus

 sup_(t≥0) ||ΔR_e(−t)||_max ≤ (e/4) sum_i c_i||A_i||_max =199e/196.

The native coordinate distance stays3/7. Consequently exact full-response
identifiability does not give an inverse Lipschitz bound uniform as e→0,
even when the data norm observes the ENTIRE negative frequency axis. This is
not a complete pole/residue norm, and the claim does not concern a complex
domain approaching positive poles. At every fixed positive probe the exact
rational responses remain distinguishable. No instability of all possible
experimental protocols is asserted.

Now restrict to m≥2 apices of common known stiffness a>0, arbitrary horizontal
positions, and consecutive codes1,...,m. The poles are a/(1+i e), strictly
decreasing withi for everye>0. Adjacent gaps are

 a e/[(1+i e)(1+(i+1)e)],

and decrease withi. Nonadjacent gaps are sums of adjacent positive gaps, so
the smallest is delta(e)=a e/[(1+(m−1)e)(1+m e)]. Its derivative has the sign
of1−m(m−1)e². It vanishes at exactly

 e*=1/sqrt(m(m−1)),
 delta*=a/[2m−1+2sqrt(m(m−1))].

As delta tends to zero at both ends, this is the unique global maximum.
Alternatively divide its denominator by e and apply
m(m−1)e+1/e≥2sqrt(m(m−1)), with equality exactly ate*.
This is an exact all-m optimal smallest-pole-gap theorem in the specified
native model. It does not optimize residue conditioning, address-error boxes,
noise, number of probes, physical access cost or arbitrary unequal stiffnesses.
The optimum may be algebraic; the existing rational literal services are not
silently widened. The new library function returns an exact symbolic recipe.

The inverse/conditioning distinction is now operationally useful: too small
an intervention retains a uniformly weak signal, while even this simple
model also loses pole separation for overly large intervention. Metric,
spectral and fold information therefore guide an explicit design criterion
without being promoted into a general recovery guarantee.
