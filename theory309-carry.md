# Theory309 — A native nonlinear sharp-section constructor

The current service in apoly/theory309_selection_v2.py accepts a literal48-bit code tail
for the actual octic receiver, not an arbitrary F2 vector or atlas record ID.
The complete finite fixed-fiber certificate and proof are in
theory309-integral.json and theory309-integral.md.

It chooses the lexicographically first tail in the actual signed S4 orbit,
chooses the least stabilizer-fixed sharp carry there, and transports the
class back. The fixed-fiber theorem makes the class independent of the
transport choice. Signed frame coefficients then reconstruct a full175
integral numerator and its full123-bit address; the vector represented is
half that numerator. Its squared minimum is4 times tail weight.

The resulting coset section is equivariant and nonlinear. The particular
minimum vector returned need not itself be equivariant; vector selection
is a different receiver. It does not classify all nonattaining classes,
solve the full111-dimensional radical, prove saturation or construct a
cycle on the octic. Domain rejection, coefficient guards, all native
source digests and all carry coordinates remain part of the constructor.

The other two literal services perform an actual integer K7 core reduction
and a rational rectangular factor retraction. They likewise do not convert
source similarity into native maps.

Publication review found that v1's no-argument cache could retain stale
receiver data. V1 and its mathematical packet remain frozen; v2 rereads
and authenticates the reviewed packet digest and all source/producer pins
on every call. Warm-source drift, packet alteration and legacy-cache
isolation tests guard the current interface. See theory309-freshness.md.
