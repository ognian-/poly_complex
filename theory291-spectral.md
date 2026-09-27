# Theory291 — lazy recovery from a shortened spectral contact

Retain the exact native F2, positive-scale and unknown constant unitary-frame
family of Theory290. Family membership is still a hypothesis. We now acquire
coefficients lazily, rather than preloading B(R) and only counting inspection.

After the identity coefficient, the invariant -det(B)/tr(B) distinguishes
length0, length1 and longer words. The first branch uses one address and the
second at most five, as before, now with actual callback acquisition counts.
For the long branch P=B/tr(B), the squared cross-block score at v is
c² f_v², where f is the coefficient vector of Lw. Its support is

    {w} union {g w: g in{x,x^-1,y,y^-1}},

with score16c² at w, and c² at its four neighbors. One of those four is
the shortened word obtained by deleting w's first letter; its length is
|w|-1. The other three have length|w|+1. Thus searching B(R-1) in increasing
word length is guaranteed to meet the shortened neighbor FIRST. This is a
native support theorem, not a statistical heuristic.

From the first contact v, w must be one of the three reduced words h v
of length|v|+1. Querying these candidates locates its unique score16c².
All acquisitions are cached and paid before callback execution. Therefore
the deterministic worst-case address bound for R>=2 is

    |B(R-1)|+3 = 2*3^(R-1)+2,

versus the previous |B(R)|=2*3^R-1. No full coefficient dictionary is
materialized. The inherited exponential lower bound for addressed point
queries remains consistent; this is a constant-factor improvement, not
polynomial-time recovery in R. The phase gauge remains unidentifiable.

The proof uses exact score values and a native length bound. Without them,
an early stop would not certify the global maximum. The deliberately fake
identity table from Theory290 still decodes under its assumed family; we
retain that hostile and never label this routine a family recognizer.
A budget stop is returned before an unpaid query, not a nonexistence result.

The companion tests every word of length<=3, a second scale/frame, exact
acquisition counts, and a one-address longword budget stop. Production cost
of an oracle response is distinct from address count. No noisy or variable-
frame theorem is asserted. This conditional callback API is a callable local
service, not a JSON-to-oracle constructor or an automatically bound atlas map.
