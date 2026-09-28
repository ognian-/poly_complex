# Theory302 — conditional stability of the addressed metric inverse

## Receiver and theorem

Keep Theory301's known two-port triangle incidence, prescribed distinct positive
codes c_i and accessible masses μ_i=1+εc_i, ε>0. Suppose **one actual native
response** has been extracted with pairwise disjoint positive pole enclosures
Λ_i=[λ_i^-,λ_i^+] and entrywise residue errors δ_i. This is an explicit external
premise: the present procedure neither extracts poles from noisy frequency
samples nor proves a native response exists in compatible boxes.

For the supplied central residue S~, put r~=1ᵀS~1 and t~=(S~1)_2.
Then r belongs to R=[r~−4δ,r~+4δ], and t belongs to T=[t~−2δ,t~+2δ].
Require R positive. Exact interval arithmetic gives

  μ ∈ R/Λ²,  c ∈ (R/Λ²−1)/ε,
  a ∈ R/Λ,  h ∈ Λ/(2R),  p ∈ T/R.

Every native realization satisfying the premise has its parameters in these
boxes. If each code interval contains exactly one prescribed code and these
codes are distinct, pole-to-address matching is unique. Otherwise the output
retains unresolved labels; it does not invent a best matching. Positivity and
disjointness failures stop this certificate, not the possible geometry.

Proof: the entrywise triangle inequality supplies the factors4 and2. Substitute
Theory301's exact identities μ=r/λ², a=r/λ, h=λ/(2r), p=t/r.
Positive denominator interval multiplication/division encloses all true values.
Distinct disjoint pole boxes fix the pole correspondence. The finite code
test then gives the stated address assignment. Signed numerators in p are
handled by the four endpoint products, not a positive-numerator shortcut.

On any region with ε, λ and r uniformly bounded away from zero and finite
upper bounds, these rational formulas are locally Lipschitz. Their constants
necessarily depend on these margins; address recovery additionally needs a
code-separation margin. No uniform unguarded stability is implied.

## A new exact conditioning obstruction

Take the passive-isoresponse triples of height1/2 with horizontal coordinates
(-1,0,1) and (-5/7,-3/7,8/7), now with identical addressed codes1,2,3.
For w(p)=(1−p,p), write A_i=w(p_i)w(p_i)ᵀ−w(q_i)w(q_i)ᵀ.
Their sum is zero and their constant energy blocks agree. At z=−1 the
active-response difference is exactly

  ΔR_ε(−1)=Σ_i A_i/(2+εc_i)
           =−ε Σ_i c_i A_i/[2(2+εc_i)].

Consequently its entrywise maximum norm is at most
ε Σ_i c_i ||A_i||_max/4, while the addressed geometry distance stays strictly
positive. There is no inverse Lipschitz constant uniform as ε→0 when data are
measured by this single response sample. The same cancellation gives O(ε)
uniformly on any fixed compact negative-frequency set bounded away from zero;
it does not assert instability in the stronger complete pole-residue metric.
Indeed for every fixed ε>0 Theory301's full response still separates the two
triples. Exact identifiability and weak-probe conditioning are different claims.

## Controls and authority

Exact rational tests cover signed interval division, uncertain-but-correct
recovery, ambiguous codes, overlapping poles and loss of positivity. A
non-rank-one residue with compatible total mass intentionally still yields
only a conditional enclosure, never a native realization certificate. The
full constant-block and rank-one native tests remain Theory301's separate
exact receiver. No unknown-incidence theorem, smooth metric flow, noisy pole
extraction, or numerical confidence-to-proof conversion is claimed.
