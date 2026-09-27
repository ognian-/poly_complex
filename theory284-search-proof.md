# Theory284 — denominator shifts are not identical-factor cancellation

This is a manual receiver-local partial construction after the frozen search
panel. It is not a result supplied by either reserved atlas pair; those pairs
fail exact applicability. It uses the already reviewed Theory213 packet
constructor and Theory283 supplied pole service. Root review is pending.
`automatic_promotions=0`.

## The literal new receiver

Let

    F(s) = Gamma(s) Gamma(s+1/2) Gamma(-s) / Gamma(s-1).

The equality below is an equality of meromorphic functions, not a pointwise
division rule at simultaneous poles. Integration by parts in the defining
Gamma integral gives Gamma(z+1)=z Gamma(z) for Re(z)>0; meromorphic
continuation gives the recurrence identically. With z=s-1 this yields

    F(s) = (s-1) Gamma(s+1/2) Gamma(-s).

This receiver was specified before execution in `theory284-search-design.md`.
It was not in the six literal Theory283 probes. The old mechanism and Gamma
recurrence are known; the contribution is this supplied diagnostic separator
and its exact authority boundary, not a new Gamma identity.

## Exact poles and the retained polynomial zero

The Gamma function has simple poles at the nonpositive integers and no zeros.
Thus Gamma(s+1/2) has left poles -1/2-n, n>=0. Gamma(-s) has right poles
n, n>=0. These two sets are disjoint. The polynomial s-1 cancels the right
pole at s=1 exactly once; it does not cancel the pole at s=0 or any left pole.
Consequently the actual finite pole divisor of F is simple on

    {-1/2-n : n>=0} union {0,2,3,4,...}.

In particular the vertical line Re(s)=-1/4 separates the remaining left and
right pole sets, whose extremal starts are -1/2 and 0. No contour integral or
tail estimate is asserted here. Removing the polynomial zero from the pole
ledger would give a wrong full divisor, even though it does not change the
two extremal starts or this separating-line conclusion.

## Why the old packet diagnostic gives a different answer

`apoly/theory213_mellin.py:95-110` cancels only an exactly equal triple
(direction, intercept, slope). The original receiver's denominator factor
Gamma(s-1) has a different intercept from every numerator factor, so the
identical-factor ledger is empty. Its retained *numerator* starts include
0 and -1/2 on the left, and 0 on the right: no strict separating strip for
that unreduced numerator list. This is a correct diagnostic of that supplied
list, not a certificate that the meromorphic quotient F has no separating
line. A completeness claim for the quotient would be false.

The Theory283 service accepts only supplied numerator starts. Supplying the
raw list and then the recurrence-reduced list therefore gives two different
valid certificates about two different inputs. Neither certificate proves
the recurrence or understands the original denominator. The proof above is
the explicit bridge; source-to-native binding remains zero.

## Controls and residuals

Replace the denominator by Gamma(s): the old exact-factor ledger now cancels
the numerator Gamma(s), and correctly leaves the same two Gamma starts,
with no polynomial factor. This control tests the historical ledger's real
scope without replaying old campaigns.

Replace the denominator by Gamma(s-1/3): the bounded integer-shift compiler
must abstain. Its failure is not a claim that this quotient cannot be
analyzed by another mechanism. A general divisor reducer would require
addressed denominator zeros and arithmetic progressions, with multiplicities
and convergence guards kept separate. The current work implements only the
finite recurrence certificate and literal supplied diagnostic.

All specializations retain coefficient Q for the exact shifts, unit slopes,
the declared upward vertical-line convention and branch index zero. Gamma
functions themselves are meromorphic single-valued; no z-dependent logarithm
sheet or Mellin-integral continuation is constructed. The existing native
interface and production search semantics are unchanged.
