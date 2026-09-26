# Theory283 — exact supplied pole geometry, with analytic debt retained

`unit-pole-separation-exact` accepts a `UnitPoleSeparationInput` and returns
a `UnitPoleSeparationCertificate`. Fields are exactly `left`, `right`,
`contour`, `branch`, `coefficient`. The first two are ordered occurrence
lists for Gamma(s-alpha) and Gamma(beta-s), with total size1..8; an empty
side is allowed. Rational values are literal integer pairs[n,d], |n|<=32,
1<=d<=32; branch is an integer -4..4 and coefficient is `Q`. Booleans,
floats, extra fields, invalid denominators and unbounded values are rejected.

The exact vertical strip has lower endpoint max(alpha), upper min(beta),
with an absent side unbounded. The supplied rational contour must lie
STRICTLY inside. The checker reports invalidity without pretending a
different contour was supplied. It also exhausts all opposed collisions:

    alpha_i-n=beta_j+m iff n+m=alpha_i-beta_j,
    n,m nonnegative integers.

Each opposite pair therefore gives either no solution or finitely many,
and the stated rational bounds make their enumeration bounded. Ordered
factor and pole occurrences are retained even when positions coincide.
This exhausts opposite-side collisions, not the infinitely many same-side
coincidences. Inherited `fox_packet` and `separation_strip` are actually
invoked on the guarded specialization; no source record is cast to input.

An empty vertical strip need not mean an actual pole collision: alpha=1/2,
beta=0 has neither a vertical separator nor coincident opposite poles.
No verdict on arbitrary curved contours follows. Conversely a coincident
opposed pole is exact geometry, not a certificate of parameter pole order:
Theory283's Barnes receiver has cancellations along selected directions.

The output never certifies convergence, evaluates an integral, supplies
continuation or asserts a native analytic filler. Branch is retained as
provenance, not validated from a numerical logarithm. This explicit debt
repairs the temptation to treat a copied convergence string as proof.

The prototype is a reviewed source-mechanism specialization and extension,
not autonomous discovery. The search authority boundary is unchanged.
The inherited54 objects now have86 supplied rules and92 interfaces.
automatic_promotions=0.
