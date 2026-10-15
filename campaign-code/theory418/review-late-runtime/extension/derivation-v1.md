# Remaining normalized NS boundary branches

This is new construction following the earlier sealed review. Its source is
the pinned monodromy section of2609.33491: multiplicative radical relations
must be checked using valuations, and unit-root lifting requires an actual
local equation. The source's symmetric-group and collision hypotheses do not
hold automatically for this NS cover and are not imported.

The actual receiver remains the independently reviewed NS144 coefficient
field over sm³=a−1, sp³=a+1. Write L=(a−1)²/a and
Q(y,L)=y⁴+6Ly²+16Ly−3L², with h²=r/y and r²=a.

At a=1 set t=sm. The short roots have y=t²z. Dividing the actual equation by
t⁸ gives

    f+(t,z)=z⁴+6t²z²/(1+t³)+16z/(1+t³)−3t⁴/(1+t³)².

Its nonzero initial roots satisfy z0³=−16; the derivative is−48. Thus the
unit equation lifts uniquely. The radical valuation is ord(h)=−1, so

    r=r0 sqrt(1+t³),   h=t^-1 h0 sqrt(r/(z h0²)),
    h0²z0=r0,         r0=±1.

For r0=1 choose the retained abstract generator16k⁶+1=0. For r0=−1 choose
4k³−1=0. In both cases beta=8k⁴ satisfies beta³=2 already. Set
h0=sheet_sign*k*zeta^root_phase and z0=r0/h0². The other tau coordinate is
sp=beta*zeta^plus_phase*(1+t³/2)^(1/3). The signs and root phase are explicit
request fields, and no complex embedding is selected. Their possible
descriptions can be Galois-related; they are retained choices, not independent
mathematical families.

At a=−1 set t=sp and y=−2+t²z. Dividing Q by t⁶ gives

    f−(t,z)=−8z³+t²z⁴−(16−8t²z+6t⁴z²)/(1−t³)
              −3t⁶/(1−t³)².

Now z0³=−2 and the derivative−24z0² is nonzero. With ii²=−1 and beta³=2,
retain z0=−beta*zeta^root_phase, r0=r_sign*ii, and
h0=sheet_sign*(1−r0)/2. Then−2h0²=r0 exactly. The lift is

    r=r0 sqrt(1−t³),   h=h0 sqrt(r/(y h0²)),
    sm=−beta*zeta^minus_phase*(1−t³/2)^(1/3).

Both constructions use Newton lifting in exact number-field power series.
They retain at least32 extra coefficients internally and test residuals using
the minimum of valuation and absolute precision. Returned series separately
have their asserted absolute precision checked.

The original coefficient functions are constructed, not inferred from a
dimension count:

    c=sm²h², g=(a−1)h³, b=y+2,
    e=(b³−6b²+(6+3(L+2))b−8)/(2L),
    (A0,A1,A2)=(c/r², cb/r, c),
    (B0,B1,B2,B3)=(g/r³, ge/r², ge/r, g).

All seven coefficients of
B²−A³−TZ(T²−Z²)(T²−a²Z²) are checked to the requested order. Changing only
sheet_sign negates h,g and B while preserving c and A, so this construction
retains the central sheet involution at the coefficient level. It does not
establish scalar-transition Chow descent or a marked cohomology comparison.

The exact symbolic controls also show why two shortcuts fail. Omitting t^-1
from the short-chart h gives the wrong valuation for h². Choosing z0³=+2 in
the triple chart leaves normalized residual−32. Typed controls reject wrong
receivers, boolean or out-of-range orders/signs/phases, forbidden tau phases,
extra fields, duplicate keys and nonfinite JSON values.

The request schema is Theory418NSRemainingBoundarySeriesRequest-v1, with
fields schema,receiver,branch,order,minus_phase,plus_phase,root_phase,r_sign,
sheet_sign. The two branch values are one-short and minus-one-triple. Use
minus_phase=0 for one-short and plus_phase=0 for minus-one-triple; the other
tau phase and root_phase lie in{0,1,2}, signs in{−1,1}, and order in[2,16].
The accompanying request files are executable examples with the repository's
Sage launcher.

This standalone candidate adds the two missing normalized chart types. It
does not alter the registered283-service count or native interfaces. Earlier
long-root implementations retain their own sign/field restrictions; a claim
of every individually enumerated chart should audit those restrictions as
well. Formal coefficients are not analytic continuation bounds, and these
constructions do not identify the original H4/de Rham/18/84/134 or octic rank24
marking. Root adjudication is required before any authoritative integration.
