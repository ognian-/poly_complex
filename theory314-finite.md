# Theory314 — a finite construction search with an accounted boundary

Source methods: Alt's problem (2609.22003), tropical accounting for escaped
solutions, and restricted monodromy (2609.23238), guarded completeness tests.
Both already had Theory239 contacts. This is a new exact small application,
not first ingestion or a replay of their large computations.

Source guard: Alt's bookkeeping lemma assumes unchanged Newton polytopes
under specialization (only interior monomials may disappear). Our e=0
specialization loses endpoint support and degree, so it is NOT an instance
of that lemma. The factorization and rescaling below give an independent
proof, adapting its accounting idea rather than importing its conclusion.

## 1. Three branches, two escaping, one limiting support point at infinity

In the two-dimensional torus consider

    f_e(x)=(x-1)(ex-1)(ex-1-e)=0,   y=x.

For e outside{0,1,-1}, there are exactly three distinct points: x=1,1/e,
(1+e)/e. The degree-three factorization proves completeness. The Newton
segments [0,3]x{0} and [(1,0),(0,1)] have mixed volume3, as their Minkowski
sum is the parallelogram of area3. There is no positive-dimensional fibre
on this parameter domain.

At e=0 the finite torus system is x=y=1. The other two branches escape with
valuation(-1,-1). Set u=ex. Then

    e f_e(u/e)=(u-e)(u-1)(u-1-e) -> u(u-1)^2.

The nonzero initial root u=1 has multiplicity2. Its two branches u=1 and
u=1+e remain distinguished by their next coefficients. Boundary support
alone counts one root and misses a branch; multiplicity and address memory
give the exact accounting3=1+2. This is a transparent finite case of why a
construction search must retain boundary fibres rather than only surviving
finite candidates. At e=1 the roots collide; at e=-1 a point exits the
torus. These excluded parameters are guards, not silent successful cases.

## 2. A finite trace-completeness receiver and its failure control

For u^3-3u=t the covering over C minus{-2,2} has degree3 and connected total
space (the complex line minus finitely many points). Its two critical points
u=+/-1 are simple and have distinct critical values. Local monodromies are
transpositions; they generate the transitive group S3.

On a simply connected regular base, the total trace of the three branches
is zero. A nonempty proper subset has trace one branch or minus the
remaining branch. No branch is affine in t: substituting u=at+b in the
equation forces a=0 from its cubic coefficient and then contradicts the
linear coefficient. Thus an IDENTICALLY affine subset trace characterizes
the full nonempty set in this receiver. The checker independently reduces
the coefficient equations to the unit ideal.

This is an exact family statement, not a finite-sample numerical heuristic.
At t=0 the single branch u=0 has value0 and second derivative0, so even that
pointwise jet is insufficient. The hostile family u^4=t has the proper
opposite-pair trace zero, with cyclic rather than full symmetric monodromy.
It prevents importing the source's completeness theorem without its group
hypotheses. No general monodromy algorithm is claimed.

## 3. Where it can and cannot enter the atlas

The two finite receivers retain equations, parameter guards, multiplicities,
branch addresses and proof mechanisms. They can calibrate a proposed finite
map/configuration search. There is still no finite parameterization of ALL
algebraic cycles of arbitrary degree. They therefore do not prove completeness
of a Hodge-cycle search. A future actual map-system adapter must supply its
zero-dimensionality and boundary comparison before using either certificate.
