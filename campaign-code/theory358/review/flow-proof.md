# Independent sharp flow review

The review reconstructs the finite cubical receiver with standard-library
exact rational arithmetic. It does not import the flow producer, its fixture,
its boundary, its period routine or its transport routine until after the
mathematical certificate and every edge orbit have been checked independently.
The certificate's booleans and numerical-proposal authority are not trusted.

The vertices are (Z/3)^4 in lexicographic order. A degree-d cell is its origin
v and an increasing d-element axis set I; its address is
binom(4,d)*index(v)+index(I). Its oriented boundary is

`∂[v,I] = Σ_k (-1)^k ([v+e_(I_k),I\I_k] − [v,I\I_k])`.

Only degrees0 through3 are attached to the retained receiver. The same
incidence formula may describe a surrounding four-cube's eight faces as an
existing retained chain B_v. Every B_v is a retained3-cycle because its
boundary is literally zero. This description does not attach a four-cell.
The81 cycles satisfy Σ_v B_v=0. Four actual coordinate3-tori supply the
remaining named periods. The review evaluates all81+4=85 periods directly.

Let e be the unit cochain at address3, the face at origin0 with axes1,2,3.
The supplied unit cochain u and primitive b are independently decoded and
checked on every actual cell:

`δb=u−e`, `||u||∞=1/8`, and all85 periods of u and e agree.

No numerical solver or displayed true flag is used to establish these
equalities. The companion receipt lists the full85 values. The independently
calculated lower cycle at origin0 has eight coefficients of absolute value1
and evaluates to−1 on e. Direct evaluation of u therefore attains this local
dual bound, as also follows from the norm and equality of periods.

An axis permutation p sends an oriented cell to its permuted origin and
sorted permuted axes, multiplied by the parity of the unsorted axis word.
Translation adds w modulo3 to its origin. These maps are bijections and
commute with the signed boundary. Independent checks cover4,536 basis
incidences for the four chosen permutations,4,536 for the four deck
generators, and all degree0–3 address bijections. Their dual cochain maps
thus commute with δ. Deck translations generate every translation.

For an arbitrary addressed three-cell a, let m be its missing axis and v its
origin. Swap axes0 and m and then translate by v. This sends e to s e_a
for an exact orientation sign s∈{−1,1}. Applying the same map T to u and b
and multiplying by s gives

`u_a=s T(u)`, `b_a=s T(b)`, `δb_a=u_a−e_a`, `||u_a||∞=1/8`.

All324 addressed edge orbits were independently reconstructed. Each satisfies
all324 coboundary equations and all85 period equalities. This establishes
the requisite deck and orientation transport. It does not establish a
canonical choice invariant under every alternative axis permutation.

Consider the complete one-edge family

`f=t e_a+δh+J`, with `J∈C³(Z)` and `|t|≤1/2`.

The cochain `g=t u_a` and integer correction `K=−J` satisfy

`g−f−K=δ(t b_a−h)` and `||g||∞=|t|/8`.

This is an actual correction on all324 cells and preserves all85 periods
modulo integers. The native ingress accepts the declared bounded rational
data. The written identity also applies to real t and real h in this finite
cochain space: only the exact unit identity is being scaled, rather than
numerically optimized again.

For the global lower bound, use B_v at the same origin v as a. Its
coefficient at a is (−1)^(m+1). Since ∂B_v=0,

`f(B_v) = (−1)^(m+1)t + J(B_v)`.

Every representative q in the modulo-integral period class, including any
other correction branch, therefore has q(B_v)=±t+n for an integer n. For
|t|≤1/2, every such number has absolute value at least |t|, including both
endpoints. The triangle inequality and the eight faces give

`|t| ≤ |q(B_v)| ≤ 8 ||q||∞`.

Together with g, this proves the global sharp optimum |t|/8 for the declared
family. The argument uses a genuine retained cycle and permits arbitrary
integral period shifts. It is not only a lower bound within one numerical
branch or within the sparse output ansatz.

Seven bounded fresh native calls independently check dense inputs with460
primitive entries and278 integer entries, across missing-axis signs and
seam addresses, at t=1/10,−1/2,0,1/2,−1/7,1/7. Their output, primitive,
integer correction, lower cycle and all85 modular period differences are
recalculated by the independent backend. Root separately runs the full324
native execution audit; this review avoids duplicating that expensive loop.
Ten hostile checks reject metadata, invalid/bool addresses, out-of-range or
noncanonical t, promotion attempts, off-family data, fractional claimed
integer corrections, duplicate primitive addresses and an altered unit
certificate. The altered certificate is a review-local copy; root's file
and implementation remain untouched.

This review supports the exact receiver-local family theorem and its native
constructor. It supplies no arbitrary rank84 optimum, canonical section,
integral weight-filtration comparison, added original four-cell, RDIC
analytic response or kernel-checked formal proof. It is advisory and makes
no atlas or standing benchmark promotion.
