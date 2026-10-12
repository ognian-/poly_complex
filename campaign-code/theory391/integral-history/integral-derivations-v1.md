# Theory391 integral/history advisory derivations

All results below are advisory, with `automatic_promotions = 0`. They concern
specified receivers. Every broader inherited question stays open. The current
assignment and every literal source predicate are preserved by immutable
references in the packet, rather than replaced by this account.

## Work2: an actual next active face, with all period marks

The original operator has 324 cochain coordinates and 85 marked period rows.
Write `B = A_ind diag(w)`, with `w_j = 1 + (j mod 3)/5`. The primary-radius
branch is `R(t) = 363/6550 + t/2620000`. After the actual release of upper bound
220, retain all other active bounds of that sector. Its free-coordinate minimizer
is uniquely determined by the equality constrained strictly convex quadratic
problem. If `T` is an independent row submatrix of its free columns and `b_a(t)`
is the residual after fixing active entries, then

`u_free(t) = T^t (T T^t)^(-1) b_a(t)`.

All entries are affine rational functions. The complete KKT constraints are
linear inequalities in `(t, lambda)`: free gradients vanish, active gradients
have the correct sign, and every free coordinate lies in the box. Projecting
this rational polyhedron by maximizing `t` gives the exact right endpoint
stored in `work2-next-breakpoint-v1.json`, approximately **281.8637797404563**.
At that endpoint, coordinate 163 reaches its lower bound. A chosen endpoint
dual certificate also has zero multiplier at 165; dual degeneracy means that
this alone does not uniquely select a pivot. Convex interpolation of the exact
certificate at 14 and the endpoint certificate proves KKT throughout the interval.
The endpoint is maximal for this fixed active face and affine radius branch.

This does **not** assert that the same radius remains globally primary optimal
past 14, or that all competing integer sectors have been enumerated there.
These are distinct successor checks.

The complete identity `A diag(w) u(t) = period(t) - n` is checked in all 85 rows.
For the repaired vector and the retained winning-sector affine vector, the
2-by-2 minor on marked rows 0 and 81 is `113/250 + t/100000`, positive on the
whole interval. Thus the vectors remain independent, their Gram determinant
stays positive throughout, and their three-point Cayley–Menger determinant is
`-4 Gram`. The new polynomial uses the repaired vector, not its obsolete
pre-pivot extrapolation. Squared distances still do not recover an orientation;
the ordered period marks retain the specified orientation separately.

For `j_t = f_t - diag(w)u(t)`, the difference `j_15-j_14` has all 85 periods zero.
The actual 324-by-486 coboundary matrix supplies an exact rational filler `h`.
The artifact lists its full coefficients, a denominator-cleared integral
filler, and its finite l1 size. Since this branch is affine,
`h_t = (t-14) h` fills the whole branch relative to 14. Nearest-integer rounding
leaves coefficients of absolute value at most 1/2. Each original 3-cell has
six faces, so the corrected coboundary has sup norm at most 3. The l1 estimate
scales with `|t-14|`; a common denominator for every rational `t` is not claimed.
This executes the source's finite lifting/rounding mechanism on a new actual
family. A full geometric 85/95 attachment is still missing.

## Integral higher relations, with actual lower corrections

For the skew-polynomial relations `6xy+2xz`, `4xy+8xz`, `x²`, `y²`, `z²`, retain
all signs from anticommutation while allowing squares before quotienting.
Enumerate every degree-four monomial multiplier to form the degree-six relation
matrix. Its saturated integral kernel has rank **47**. Multiplying every
integral degree-five kernel generator on the left by each variable, and then
expressing these products in the saturated degree-six kernel basis, gives a
Smith matrix with **47 unit factors**. Therefore the products generate the
whole degree-six kernel integrally. Computing only after field localization
would not certify this assertion. The three-generator exterior receiver has
zero degree six; its zero comparison loses the new source generators and does
not supply geometric higher cells.

The independent normalized simplicial-Lie generators `Z0` and `Z1` have distinct,
nonzero `d0` images `A` and `B`. Their bracket is an actual normalized degree-three
filler: `d0[Z0,Z1]=[A,B]` and every other face is zero. The resulting weight-20
integral cycle has **6,864 terms**, coefficient content one, and all cycle faces
zero. This is an overlap of two independent fillers, not another adjoint of one
old filler. It is not a claim of embedded geometric realization or universal
confluence.

The two addressed rectangles now have character `(-1,-1,1,1)` and are translated
to share an actual vertical edge. The wrapped signs include the translation
factor `(-1)^3=-1`; common boundary occurrences cancel with the retained local
system. Let their original chain fillers be `v1,v2`. Attach disks `q1,q2,q12`
with boundaries `dv1,dv2,d(v1+v2)`, and 3-cells with
`dt_i=q_i-v_i`. The difference `t12-t1-t2` is not closed: its boundary is
`q12-q1-q2`. An actual 3-cell `u`, attached along this union of disks, supplies
`du=q12-q1-q2`. Then `z=t12-t1-t2-u` is closed and a 4-cell with boundary `z`
provides the coherence. After the corresponding basis change this is an
elementary 3/4-cell expansion. Omitting `u` is an exact hostile example.
A primitive ordinary H2 observer cannot silently forget this changed local
system: at a wrapped negative edge, forgetting coefficients creates a defect 2.
The arbitrary original sevenary/G attachment remains separate.

## Factorization repair changes the wavelet hypotheses

Replace each loop of the two-loop and three-loop roses by three addressed
edges, retaining two intermediate objects per loop. Their product has
**35 vertices, 87 edges, 54 squares**, and homology ranks `(1,5,6)`. Map phase
`j` to the original 3-periodic torus phase and every source edge to one target
edge. Any factorization of the image with a prescribed two-colour degree split
has the unique source prefix of those lengths. This proves the discrete
Conduché property for arbitrary path lengths, repairing the old missing `1+2`
intermediate object. Finite prefix checks supplement the proof.

The refinement has a consequence for the literature adapter. The individual
adjacency radii become `2^(1/3),3^(1/3)`. Simultaneously moving one edge of each
colour preserves their phase difference, so the product adjacency has three
components of sizes **13,11,11**. It is reducible. Thus the exact irreducibility
hypothesis of the quoted Farsi wavelet theorem fails on the entire subdivided
receiver. Grouped return paths retain the original cylinder measures
`2^-m 3^-n` and metric diameters `2^-2m 3^-2n`. Inserted deterministic edges do
not refine a cylinder, and imposing a metric contraction at each inserted step
would change the marked metric. A phase-aware wavelet construction is a live
successor question. Subdivision also does not create a source 3-cell for the
missing original G boundary.

The separately callable service checks bounded branching and cycle lengths
3 or 6, with all actual phase addresses. A length-two cycle is rejected because
it does not close on the original 3-periodic receiver. It does not claim native
atlas composition or that all source theorem hypotheses hold.

## A genuine Heisenberg fundamental cube

Use coordinates for multiplication
`(x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy')`. The `x=1` face is identified with `x=0`
by `(y,z) -> (y,z-y mod 1)`; the other two pairs are ordinary translations.
Triangulate the bottom square by both diagonals. Their four triangles have
single affine inverse images under this shear on the top square. Triangulate
the side polygons from their centres, respecting the new top boundary vertices.
Cone all boundary triangles to the interior cube centre.

This gives **26 positive tetrahedra and 13 explicitly paired boundary faces**.
The artifact supplies every rational vertex and every full vertex bijection.
Interior faces cancel, total volume is exactly +1, and paired boundary maps
reverse induced orientation. Nonoverlap follows because the boundary triangles
partition the boundary of a convex cube and radial coning has disjoint open
interiors. This removes the prior unspecified fundamental-cube subdivision.

The earlier integral bar-to-CW comparison has top cocycle
`theta(g,h,k)=-(x_g z_h + binom(x_g,2)y_h)y_k`. For `D_n(x,y,z)=(nx,ny,n²z)`,

`D_n*theta - n^4 theta = -n^3(n-1)/2 delta(x cup binom(y,2))`.

Thus the displayed integer 2-cochain, valued in the fundamental cellular
3-chain, is an explicit degree-two chain-homotopy correction. It supplies a
chain-level prism target, not a completed geometric triangulation of every
swept simplex under `D4`. That narrower geometric cover comparison remains open.

The left-invariant metric `dx²+dy²+(dz-xdy)²` now glues across these actual
boundary maps: the exact shear Jacobian transforms the metric at x=0 to x=1.
Its determinant is one. Koszul/Nomizu computation gives Ricci eigenvalues
`(-1/2,-1/2,1/2)` in the left-invariant orthonormal frame. The source's extended
Poincaré Einstein hypothesis is therefore not imported into this nilmanifold.
The dilation scales this coframe by `(n,n,n²)`, giving top degree `n^4` but not
an isometry. The original abelian history groupoid cannot send its commuting
square to noncommuting `a,b` without changing the attaching relation: the missing
central edge is a concrete obstruction. A changed nonabelian presentation has
the actual mapping-torus realization; it is not the original Work2 attachment.

## Signed mod-32 obstruction beyond the identity lower lift

Fix the actual dense ordinary top representative
`L3 = I + S(T-I)P` from Theory390. Let `sd` be the actual signed 324-by-486
coboundary matrix. Its integral Smith decomposition has rank 243. Apply the
Smith left transformation to `L3 sd`. A row annihilates every signed boundary
modulo a divisor of 32, but evaluates nontrivially on a displayed image
`L3 sd e_j`. The artifact supplies the full annihilating row, source boundary,
image, modulus and nonzero pairing.

Consequently **no choice of lower L2** can solve `L3 sd = sd L2 mod 32` for this
fixed L3, including nonidentity corrections. This strengthens the previous
failure of the lower-identity choice and does not contradict its passing
necessary Bockstein image test. Changing the top representative by an ordinary
null-homotopy is still a different, unresolved problem; the whole retained
projector lineage remains open.

## Two-period wall: complete minimizers and stabilizers

Take `f0 + (49/100)h23 + (1/2)h02 + (1/2)h12` on all 486 original 2-cells.
At radius 1/2, exact coordinate intervals give 180 variable entries. All 324
closure equations reduce this to 34 binary variables with exact affine
inequalities. The finite Boolean counter branches on a variable only when it
is not forced, and discards a branch only when an exact remaining interval
misses a required interval. Thus induction on the number of unassigned bits
proves that it counts each admissible solution exactly once.

It exhausts 38,465,791 nodes and finds **19,232,896 minimizers**. The half-integral
input coordinate proves the radius lower bound, and these witnesses attain it.
Actual translation equations give the subgroup-fixed counts. Axis-3 translation
fixes every minimizer; the other three order-three subgroups each fix 592, and
592 are fixed by the whole C3². Therefore 19,232,304 have exactly the axis-3
stabilizer, yielding 6,410,768 size-three orbits and 592 fixed orbits. Compact
constraint inputs and exact counts replace a huge list of 486-entry vectors.
This is the entire named intersection fibre, not a general four-period phase law.

## Further source and original-receiver passes

* The third actual Q2 lattice star gives 33 vertices, 87 edges and 55 chambers.
  Literal lattice-intersection coefficient boundaries square to zero and have
  H0=Z³, H1=0. Around the displayed three-centre loop, rational frame transports
  multiply to identity. Reverse transport divides by 2, so the integral
  inclusion cosheaf is not a local system. This does not create an arithmetic
  group representation or the source's complex toric-bundle adapter.
* Two full native tag macrosteps execute on the same complete tape, retaining
  history, control and head, with 3,376 and 2,160 exact elementary transitions
  on the two new words. The independent inverse reads only the complete
  post-state at every step. The macro inverse is restricted to its image and
  retained return-state cuts. In the changed two-recorder carrier, let
  `A(X,Y)=(TX,Y)` and let `S` swap complete states. On the common domain where
  both words admit a macrostep, `SA(X,Y)=(Y,TX)` and `AS(X,Y)=(TY,X)` have
  different endpoints. Their path difference has nonzero 0-boundary. A higher
  filler needs a new connecting 1-chain; there is no invented diamond inside
  one deterministic run.
* Principal-argument floor macros have one-sided values `(3,1)`, `(4,2)`,
  `(4,2)` for `J(u), J(J(u)/2)` at `u=4-ε,4,4+ε`. Retaining `u-J(u)` and the
  quotient remainder restores the inverse. Floor values alone do not. The
  opposite principal argument convention changes exact integer markers.
* The next genuinely unvisited bit is -12, because the enlarged old cylinder
  already fixes -11. Its two children partition that cylinder and inherit both
  original route tubes. Their Bernoulli masses sum exactly. An integral against
  the actual geometric density still requires the original itinerary preimage
  of each child; an angular CDF coding is not that missing map.
* A literal source fine-state kernel is executed on five vertices by enumerating
  all 1,024 simple graphs. One retained degree profile has three equiprobable
  finer degree profiles while its next partition is deterministic. The recorder
  word alone contains neither the profile nor its randomness. A separate pair
  of actual native histories with identical work output has different literal
  old-position I/O/candidate/accepted schedules, testing retained source status.
* The nonlinear overlaps satisfy `T(-2) T5 = T3`; exact Jacobian, full metric,
  and marked-column cocycles agree. The intermediate pole remains excluded even
  when the simplified composite is finite. This preserves a partial-map domain
  that formal cancellation would otherwise erase.
* For the fixed force `(0,x)` and density `1+x`, the full six-dimensional family
  `delta_v = rho^-1 J grad[(1-r²)^5 P2]` is divergence-free and boundary-compatible.
  Linearized pressure compatibility at ten exact points gives rank six versus
  augmented rank seven. A displayed left-nullvector has nonzero RHS pairing.
  Thus no member of this entire quadratic-Hamiltonian family repairs the curl.
  Higher-degree or infinite-dimensional corrections and the original force
  remain live questions.
* The new clique intersection consists of two triangles sharing an edge.
  Its Bestvina–Brady group is `Z × F2`, with actual universal cover `R × tree`
  and cellular group-ring resolution of ranks `(1,3,2)`. Character specialization
  nontrivial on the central Z is rationally acyclic but retains integral 2-torsion;
  character `(1,-1,-1)` instead has rational H1 and H2. The changed finite
  reflection fixes both shared-edge vertices, so augmentation one is now
  possible with retained choices. Separately, the entire six-element SL2(F2)
  normalized bar complex has integral H2 zero and mod-2 H2 of dimension one.
  Its incoming degree-three differential is explicit; the original source
  filtered spectral-sequence differential is not thereby supplied.
* A fourth explicitly marked puncture/residue gives an actual original 324-cell
  pinch map to a wedge of four 3-spheres, detecting four named classes with
  kernel rank 80. The separate smooth algebraic candidate
  `(P1 minus five points) × Gm²` has H3 of weight six and rank four. A pure
  weight-three proper source could not map nontrivially there by MHS strictness;
  the original poly complex currently has no supplied algebraic MHS marking.
  The filtered algebraic source31 comparison and all84/95 faithfulness remain open.
* On each of the three actual elliptic quotients of the Artin–Schreier curve,
  geometric points over F729 lift the selected mod-2 pair to a full mod-4 basis.
  Exact doubling and primitive fourth-root Weil pairings are checked. Actual
  degree-three pullback/norm correspondences split J(C)[4]; the pairing scales
  by three, so multiplying one pulled-back basis vector by three normalizes it.
  This is a finite geometric marking, not an infinite canonical Tate basis.
* In `R=F4[e]/e^10`, the critical jet `v=e+a e²+e⁴` has `dv=de`. The actual
  length-one de Rham–Witt receiver is the algebraic de Rham complex. The odd
  coefficients of `dlog(1+v)` give a nonzero H1 class because exact derivatives
  have only even powers of e. This retains information lost by étale 3-Kummer.
  Absolute Frobenius pullback on one-forms is zero; a full W2/F/V enhancement
  is still required and is not inferred from the length-one calculation.
* The finite Roos kernel is explicitly parameterized by suffix products of its
  alternating principal transitions. Projecting to its first coefficient gives
  a two-term finite free complex. On the universal polynomial transition model,
  the source's maximal-minor mechanism computes branch lengths summing to
  10, 15, 22 or 23, exactly the vertical 3-adic length after specialization.
  Distinct primes and divisibility are verified directly in that model;
  its proof uses unique factorization rather than importing the source's
  Ainf-specific completion quotient identity. Inverting 3 erases these growing
  lengths. The original infinite solid tensor/limit comparison and Bhat
  cohomology are preserved as separate obligations.

No listed bounded obstruction closes its broader parent. The next-test table
in the packet names changed inputs and exact falsifiers, including a top-lift
null-homotopy, phase-aware wavelets, the swept cover prism, the next Work2 sector
pivot/global-primary check, and actual original geometry/state adapters.
