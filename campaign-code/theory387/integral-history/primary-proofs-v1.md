# Theory387 integral/history advisory derivations

All assertions here refer to the displayed receivers and pinned exact computations. No parent is closed, no native service is installed, and `automatic_promotions = 0`. Constructor questions and 38 actual atlas/corpus searches were frozen before constructor choice. Later literal-binding adaptation searches are explicitly labelled later searches, not first-origin evidence. The 750 bindings share mathematical families; they are not 750 independent discoveries.

## 1. A complete Work2 wall segment, including the retained fibre

Keep the original 324 degree-three cochains, all 85 periods (81 puncture-star boundaries and four compact periods), and the original 486 degree-two primitive coordinates. Set

\[
a=113/250,\quad b=7663/16375+t/10000,\quad -1\le t\le1,
\quad w_j=1+(j\bmod3)/5.
\]

The chosen nonuniform input is the inherited affine input constructor with these new parameters. Write residual coordinates as `r_j=w_j u_j`. The primary objective is the smallest `R` with `|u_j|<=R`; the secondary objective is `sum u_j²`. The exact primary radius is affine on each half. With `s` running from the outer endpoint to the wall, it is

\[
R_-(s)=1205029/21746000+s/166000,
\quad R_+(s)=696829/12576000+s/96000.
\]

Both reach `363/6550` at the wall. Integer interval bounds on an affine half-segment attain their extrema at its endpoints. The retained period relation requires the sum of the first 81 integer periods to vanish. These bounds give exactly 162 candidate integer sectors on each closed half. For every sector the certificate supplies a dual of weighted norm at most one. Its excess over `R(s)` is affine, nonnegative at both endpoints, and strictly positive in the interior precisely for the rejected sectors. The surviving counts are 24 on the open left half and 81 on the open right half. The wall separately has 105 primary minimax sectors.

The secondary proof is also an interval proof. For each surviving sector, exact endpoint KKT data provide equality multipliers and nonnegative upper/lower box multipliers. Interpolating the latter separately gives a valid quadratic dual lower bound even if the active face changes. Interpolating the selected primal winner gives a feasible quadratic upper bound. Their difference is quadratic. The program checks its endpoints and its unique interior critical point when convex; every competing difference is strictly positive. For the selected sector the bound equals its primal energy identically. This proves uniqueness throughout each half, without replacing the proof by sampled energy comparisons.

The left secondary winner has integer periods zero. At the wall and throughout the right half the winner has integer period `-1` at puncture row 1 and `+1` at puncture row 41, with all other entries zero. Thus the secondary representative jumps at the primary wall. The left limiting sector remains minimax at the wall but loses the secondary comparison to a newly available sector. No continuous selector is inferred.

The complete affine ranks are:

| fibre | points | cochains | all85 periods | star81 | compact4 | kernel inside cochain span |
|---|---:|---:|---:|---:|---:|---:|
| left |24|19|4|0|4|15|
| wall |105|37|5|1|4|32|
| right |81|30|4|0|4|26|

Ranks use the entire fibre, not a sublist. Modular nonzero minors are retained as independent lower witnesses; rational ranks were also computed exactly. The wall has a genuine extra puncture-star period direction. This sharpens the root's distinct 24-point fibre, whose period image has rank four. The numbers 15, 32 and 26 describe kernels **inside the relevant affine spans**, not ranks of a full vertical projection.

For the actual secondary jump `j`, the independent period rows form `B`. Compute `h=B^t(BB^t)^(-1)Bj` and `v=j-h`. The exact checks give `Bv=0`, `h·v=0`, and `||j||²=||h||²+||v||²`. Both `h` and `v` are nonzero. Multiplying `v` by the original weights gives an actual cochain coboundary, and the output contains a 486-coordinate rational primitive. The covector `v` kills `h` but takes positive value `v·v` on `j`. Thus a retained cochain observer sees information erased by the period quotient, while the jump itself also survives the quotient through the star direction. The harmonic representative of the selected wall sector violates the primary minimax box. These three notions—minimax representative, harmonic quotient and retained observer—cannot be identified.

Evidence: `work2-segment-samples-v1.json.gz`, `work2-segment-certificate-v1.json.gz`, `work2-phase-ranks-v1.json.gz`, `work2-wall-observer-v1.json.gz` and their scripts. This is a declared one-dimensional slice, not an arbitrary 84-parameter phase theory.

## 2. Nonuniform signed higher cells and the categorical obstruction

The addressed original cube is `((2,1,0,2),(0,1,3))`, with power three. Seven distinct target sign assignments are retained, and the source character is their product pulled back by that odd power. The same universal recursive cubical operations used for the earlier arity-three construction are instantiated through arity seven. The output retains the cube, all six faces, all terms of the signed differential identity and all four deck-axis checks. Lower-dimensional vanishing is recorded rather than suppressing the corresponding terms. This is an integral cubical operation with local coefficients.

The actual coordinate loops produce a free-history commutator `[g0,g1]`. Its reduced free word is nonempty but its original torus chain image vanishes. The forgetful functor from free paths to this abelian shadow therefore sends a nonidentity arrow to an identity. It already fails the identity-lifting consequence of the source's **discrete Conduche** identity and unique-factorization premises. This is not an obstruction to every broader notion of Conduche functor. The arity-seven chain equation cannot repair this categorical failure. The original EML signed bar `K3`, a coefficient-compatible `H2`, and the full higher-category producer remain absent. Geometry's new full geometric `F3 d` is compatible with the recursion but is not that missing bar source term.

## 3. A signed degree-two map, including its derived mod-two map

On original X3 with sign `(-1,1,1,1)`, let `alpha` be the addressed axis-1 one-cochain at coordinate 1 equal to 2, constant in the other directions. Let `beta` be the axis-01 two-cochain at coordinates 0 and 1 equal to 2. Direct signed incidence gives

\[
\delta\alpha=-2\beta,\qquad\delta\beta=0.
\]

For the exterior quotient with degree-two relation `2k xy`, the actual two-term resolution is `Z --2k--> Z` in degrees one and two. Map its generators by `f1=-k alpha`, `f2=beta`. Then `delta f1=2k f2` exactly. For `k=3` and `k=2`, the source torsion is respectively Z/6 and Z/4. After derived reduction modulo two the degree-two map is one in both cases, but the degree-one Tor map is multiplication by `k mod2`: rank one for `k=3`, zero for `k=2`. Matching homology dimensions would miss this difference.

In the skew polynomial lift `yx=-xy`, augment the presentation by `x²,y²`. The displayed left syzygies `(x,-2ky,0)` and `(y,0,2kx)` map to zero with the exact signs. Reversing a product without its sign is a hostile failure. The source field Schreyer theorem is not promoted to a general integral theorem; the displayed integral syzygies and derived map are directly checked on this module.

The changed attaching loop is `[g0²,g1⁵]`. Its addressed rectangle is retained, including the nonzero boundary of a short local signed rectangle. Full coordinate loops and their actual cell addresses are required for the complete relation. An elementary extension adjoins a new edge `u` and a two-cell with attaching word `u [g0²,g1⁵]^-1`. The new edge occurs once and is a genuine free face; the relative differential is a unit. This does not reconstruct an unspecified old attaching word or identify distinct words merely from their incidence.

## 4. Complete declared weight-twelve block and a weight-eleven cylinder

The retained degree-two generators have bidegrees `x=(1,0), y=(0,1), A,B=(2,1), C,D=(1,2), T=(2,2)`. Every permitted degree-three generator's bidegree is inferred from its actual homogeneous zeroth face. In bidegree `(8,4)` there are 957 degree-two Lyndon columns and 7704 signed face coordinates. The integer right kernel is saturated and has rank 249. All 2596 permitted degree-three Lyndon inputs in this block are enumerated. Their normalized Moore images give 249 unit Smith factors and no residual cokernel. No extra generator is admitted to obtain this result. All other weight-twelve bidegrees remain excluded.

The completed weight-eleven producer is used as an input, not counted as a new computation. Its stored integral right inverse yields an actual filler `F` for kernel column zero. The normalization `(1-s0 d1)(1-s1 d2)(1-s2 d3)` is expanded, and `d0F=z`, `d1F=d2F=d3F=0` are rechecked because this filler is needed in the new cylinder. Tensor with the marked cellular interval. Since F has degree three,

\[
d(F\otimes[01])=z\otimes[01]-F\otimes1+F\otimes0.
\]

Both constant endpoint maps occur. This is an actual map in the retained free Lie/cellular tensor complex, not an original seven-dimensional cell adjoined to X3, an augmentation section, or a BCH convergence assertion.

## 5. Fourth route, selected law and overlapping third jets

Use the actual initialized recorder with Bernoulli parameter `p=3/7`, event `E={bit0=1,bit2=0}` and revealed frontier 2. Its mass is `12/49`. The exact finite initialized laws at horizons 12, 18 and 24 are recomputed on this event. An equal-control collision has unequal next coarse laws; the full conditional fine-history law is retained. A stationary or uniform law is not substituted.

Four literal source and target branch states are extracted from this initialized machine. Eight parking/target route pieces have rational waypoints and explicitly checked clearances. One common radius is chosen below every clearance after the derivative bound. The construction is finite and history-tagged; it does not assert simultaneous routing for every infinite state or physical stochastic execution.

For the genuine local ruled charts, use `psi1(z,w)=(z,w+z²)` and `psi2(z,w)=(z,w+z²+z³)`. The corrected overlap remains inside the lattice-injective strip. The transition is `(z,w)->(z,w+z³)`, with `J=[[1,0],[3z²,1]]`. If the first three derivatives of a curve are `v,a,b`, then

\[
v'=Jv,\quad a'=Ja+(0,6zv_1^2),\quad
b'=Jb+(0,18zv_1a_1+6v_1^3).
\]

An independent Taylor expansion verifies the third formula. The covariant metric is `J^{-t} J^{-1}` in the second chart; `J^t J` is the wrong variance. Full weight-five expressions and their lower/top separation are retained. The selected initialized law stays singular with respect to ambient complex volume.

The analytic lane consumes the same event mass once. Its actual root-cube mass-to-angle comparison has density 27 relative to angle Lebesgue measure, whereas the physical density contains the nonconstant factor `(2pi)^3 sqrt(det H)`. Its source cross symbol is zero while the actual geometric cross symbol is positive at the specified interior point. Its pulled CIR receiver has rank-one added noise, whereas the deterministic original recorder has rank zero. These are exact rejected proposed adapters, not repaired by a scalar Gamma normalizer. The full global original metric/period/core remains a separate operand.

## 6. Prescribed force and seams

For the changed local density `rho=1+x` and uncut velocity `(cxd+a x,cyd-a y)`, acceleration is `(cxdd+(adot+a²)x, cydd+(-adot+a²)y)`. The componentwise weighted Laplacian is `(a/(1+x),0)`. The output retains these terms, the pressure channel, full cutoff derivatives and the symbolic difference from `f_original`. At `a=1`, viscosity one, and all translation/time derivatives zero, the origin gives residual `(-1,0)` under the separately declared zero-force hostile. That is not the unspecified original force. Flat time cutoffs remove their stated seam jumps but do not supply the missing prescribed-force map or a global solution-class theorem.

## 7. A new building edge star

In the Q2 building use lattices A=`diag(2,1,1)`, B=`diag(2,2,1)`. Besides the old opposite vertex `2I`, add C=`diag(4,2,1)` and D with columns `(4,0,0),(0,2,0),(2,0,1)`. All satisfy `2A subset L subset B`. The congruence element `g=I+2E13` exchanges the two new vertices up to their integral unimodular frame changes. The actual frame cocycles are stored. Modulo two this g is identity, so the inherited sign is +1 on this chosen subgroup; no extension of that sign to all SL3(F2) is asserted.

Relative to the old edge/chamber, the two added triangles have relative chain ranks `(2,4,2)` and the displayed boundary matrices form an acyclic equivariant complex. Rational cocharacters `diag(2^n,2^-n,1)`, n=1,2,3, have both intersection indices `2^n`. This is a finite framed building calculation over Q2, not a complex-to-Q2 embedding, complete parabolic orbit or arithmeticity theorem.

The file's `reverse_frame` means the return transition under the same element g. Its composite with the forward transition is the C-frame of g², not identity. `additional-guard-checks-v1.json` supplies the separate return under g^-1 and verifies its identity composite. The same guard file gives a three-loop rose with alternative attaching words `1` and `[a,[b,c]]`. Their complete sign-specialized Fox incidences both vanish for signs `(-1,+1,+1)`, while their reduced words differ. This is a precise loss-of-attaching-data control; on original X3 the coordinate loops already commute.

## 8. An explicit integral Heisenberg orientation and correction

For integer Heisenberg coordinates write
`(x,y,z)(a,b,c)=(x+a,y+b,z+c+x b)`.
Define the normalized integral bar three-cochain

\[
c(g,h,k)=x_g z_h y_k+\binom{x_g}{2}y_h y_k.
\]

The one-cochains x,y are cocycles, while `delta z=-x cup y` and `delta binom(x,2)=-x cup x`. The two contributions to `delta c` cancel. The independent polynomial check expands the full four-variable bar differential and obtains zero.

The lattice automorphism is `phi(x,y,z)=(x+y,y,z+y(y+1)/2)`. For `g=(x,y,z), h=(a,b,c)`, put

\[
B(g,h)=\left(y-z+\binom y2\right)\binom b2-yzb+(y-x)\binom b3.
\]

This is integer valued, including negative integer arguments. Its six nonzero integer binomial coefficients were solved in the complete declared total-degree-at-most-four normalized two-cochain space. Direct expansion gives `delta B=phi* c-c`. The polynomial form with fractions is merely its ordinary monomial expansion, not a loss of integrality.

For the positive central generator zeta, the standard central slant is `c(zeta,g,h)-c(g,zeta,h)+c(g,h,zeta)=-x_g y_h`. Consequently `u=-[c]` is the primitive positive orientation class with fibre integration +1, and its monodromy correction is `-B`. The pair is an explicit integral mapping-torus cocycle, improving the prior existence-only argument. The source's positive orientation is not assigned to c with the opposite sign.

The H1 monodromy matrix is unipotent `[[1,1],[0,1]]`, which does not preserve the Euclidean Gram matrix. A varying compatible metric can exist; a constant Euclidean heat observer does not automatically glue. A free-history commutator is retained separately and is not injected into the abelian original torus.

## 9. Overlapping circuits, clique relations and the actual extension failure

The new graph is K4 on vertices 0,1,2,3 together with triangle 0,2,4. It has eight edges, five vertices, four free chords relative to tree `0i`, and 24 oriented simple circuits. Every signed boundary is checked and both orientations are retained. Map the four chord loops to the four actual original X3 coordinate loops. This is a genuine graph map; its free-history commutator is nontrivial before projection and zero after abelian projection.

The clique nerve has triangles 012,013,023,123,024. The first, second, third and fifth give legitimate defining-generator eliminations for the four chords. The remaining triangle relation becomes empty under these substitutions, in both orientations. The degree-zero augmentation section at vertex 0 is literal, but is natural only for maps preserving that vertex. The two constant endpoint sections differ by the interval boundary. There is no permutation-invariant integral section: invariant sums in Z5 have augmentation divisible by five.

Crucially, the chosen graph-to-X3 map does **not** extend to this clique nerve. Each displayed triangle has a nonzero four-period image under the selected chord assignment. All ten oriented triangular obstructions are saved. A boundary matrix calculation or a legal Tietze elimination cannot suppress this actual attaching-map failure.

## 10. Actual affine cubic, deck translation and AS cover

The new good-reduction cubic is `y²=x³+s²x²-x` on `|s|<1`. Its discriminant is `16(s^4+4)`, `j=256(s^4+3)^3/(s^4+4)` and `j-1728` has order four at zero. The section `(0,0)` is invariant two-torsion. The map `rho(x,y,s)=(-x,-i y,i s)` preserves the family and pulls back `dx/(2y)` by `-i`. The actual branch-cut cycles and their intersection +1 mark its period integrals. A comparison with the paper's normalized period-ratio family requires an explicit base reparametrization and normalized period map; equality is not assumed.

On its product with E_(2i), use linear monodromy `diag(J,I2)` and translation `(0,0,2,5)/4`. The four affine deck cocycles are recorded. Powers one through three act freely because of the second torus coordinate `5k/4`. The chosen logarithm branch changes by the primitive period column `(0,0,2,5)`. The functional e4 fails the four-divisibility test, while `(0,0,1,2)` takes value 12 and extends the deck generator with value three. Fixed-base original X3 coordinate loops give the actual compact four-period map; original puncture-star periods are not supplied by it.

In characteristic three, use `y³-y=t`, `z³-z=t²+t`. Reduced pole degrees one and two prove independence and degree nine. Substituting `v=z-y²-y` gives `v³-v=y^4-y²`; the different degree is 22 and genus three. Exact point counts through F_(3^6) give `[10,10,28,82,190,892]` and zeta numerator `[1,6,18,36,54,54,27]`.

The unramified fibre at t=0 has nine actual rational points `(a,b)`. Its H0 norm/pullback square has norm-pullback nine and eight primitive degree-zero divisor differences. This is a genuine geometric integral marking in degree zero. It cannot be called the rank-six integral H1 marking: the ranks differ. The missing primitive symplectic Z2 Tate basis and deck maps remain explicit. Nine is invertible over Z2 and not over Z3.

## 11. Changed tag compiler, retained old position and scalar obstruction

The changed binary tag productions are `0->11001`, `1->101`, deleting two symbols. The pure log/power DAG has 186 nodes. Eight minimal/small integer encodings are run for two actual steps, with every base, argument and denominator audited. Both sides of the declared floor seams are retained. The inverse uses the old encoding and discarded second bit, not only the new scalar.

The natural one-step encoding into the actual initialized recorder fails already at tag encoding four: the native instruction writes a first bit and changes control, while the tag successor is 51 with a deletion/append operation. This rejects that proposed one-step conjugacy; a multi-instruction simulation remains open.

For the old-position observer, the changed prefix with exact score -4 and its extension with exact score -5 have the same clipped score but differ under the declared tail `(3,3)`. The accepted/candidate/discarded status is retained. The HSI quotient `N[X,Y]->N[T]`, X=T²,Y=T, reflects constants and passes 403 declared semiring/integer-power checks. Separately, the formal arithmetic sublanguage N[x,E] keeps the polynomial marker distinguishing `x+E` and `E` in all 15 changed operation probes. Neither calculation licenses arbitrary inverse/composition.

For a new broad-scheme hostile, `M=x-y`, `f=x+1`, c=1 yields `S=x-y+2` and `I(x)=3-x`, with `I²=x`. All finite S-trees are integer affine functions of their variables. They cannot equal multiplication or exp/Log on an open set. This refutes the broad sufficiency hypothesis for that admissible scalar scheme, not the original exponential/log EML claim.

## 12. Retractions, the native cube and stabilizer transition

The common-image integer projections P and Q have first rows `(1,0,0)` and `(1,2,-3)`. Their difference N squares to zero, PQ=Q and QP=P; T=1+N conjugates them. Against differential `diag(6,0,0)`, T fails to commute, and the exact defect is retained. With the separately specified actual differential `6I`, the transport commutes. This is an algebraic diagram with a retained complement, not a geometric gluing theorem. An invariant functional on the C5 regular module has image in 5Z, so no integral equivariant augmentation retraction exists.

Consume the root's actual original cube with counts 8,12,6,1. Compose its two integral contractions by `i=i1 i2`, `p=p2 p1`, `h=h1+i1 h2 p1`; all chain identities hold. Let S be the composed metric-minimizing section, K=S-i and Delta=D S-S d. The actual rank of Delta is one and pDelta=0. The exact identity

\[
K=D hK+hK d+h\Delta
\]

gives a correction back to i. The affine family `i+lambda K` is a chain map only at lambda=0, since its defect is lambdaDelta. The complete quadratic Gram polynomial is saved. The metric and chain idempotents share a kernel rather than an image; their vector-space conjugating map has a nonzero chain commutator. A common-image theorem cannot be applied to this different native pair.

For the changed integral minimizer family q=49/100,1/2,51/100, exhaustive addressed binary lifts give total counts 4,2048,4 and invariant counts 2,4,2 under the actual order-18 stabilizer. At the midpoint there are nine independent axis-23 grid bits, while invariance forces them to agree. The period image is all integers 0 through 9; invariant choices give only 0 and 9. The loss stays one as the fibre changes. Rational averaging needs denominator nine; an integral invariant functional has image 9Z. This is a concrete retained-choice obstruction, not a canonical selector.

## 13. Remaining literal source mechanisms

The finite filtered CW complex with attaching words `u³` and `u v³` has Rees differential `[[3,t],[0,3]]`. At t=0 its cokernel is `(Z/3)^2`; at t=1 it is Z/9. Associated graded data alone miss the non-split extension. A filtered zigzag with `dx=3b`, `da=b+3z` gives `d(x-3a)=-9z`. The incoming d2 has target cokernel Z/9, not the source kernel. The derived multiplication-by-three cone on Z/9 has Z/3 in both cohomological degrees despite zero Euler length. The strictness defect of the declared filtered multiplication map is Z/9 before inverting three. No Frobenius-semilinear Nygaard or original SL2 producer is inferred.

For the source cube prior, the same event `{alpha0>1/2,alpha1<0}` under uniform measure and Jacobian tilt `1-alpha0²` has masses 1/8 and 5/64, and conditional means 3/4 and 27/40. A genuine rank-two Fermat graph `z=(1-x^4-y^4)^(1/4)` has nonconstant graph Jacobian squared `1+(x^6+y^6)/(1-x^4-y^4)^(3/2)`. These are distinct actual law receivers, not the original selected recorder law.

For the integral filling source, the original addressed cube supplies an integer filling input and a rational one-cochain. The half-unit lift is explicit, the corrected cochain is integral, its coboundary is unchanged, and its error is bounded by half the marked boundary norm. H1 lifting volume vanishes on this contractible cube. The actual CW `<u|u³>` hostile has f(u)=1/3 and integral delta f=1, but no integer filling because the integral image is 3Z. Thus integral-valuedness alone is rejected.

The source ordering mechanism is tested on new finite Rees and native-cube maps. At equal six-call budget, four malformed/non-chain proposals are rejected and both valid alternatives survive even under hostile priorities. At budget two, hostile ordering loses useful proposals but never creates a proof. No learned policy is trained, no RL readiness is inferred, and the Heisenberg and weight-twelve families are held out entirely.

## 14. Authority, failures and reproduction

Every program is run with `./campaign-code/theory361/run-python.sh`. Arithmetic failures during development are retained in versioned logs: Python/Sage interpreter mismatch, a nonexistent convenience predicate, literal syntax errors, a matrix row-versus-entry gcd call, and a heterogeneous guard-payload encoding call. Corrected scripts and successful logs are named in the packet. These are implementation failures, not erased mathematical evidence.

The packets distinguish full exact finite constructions, written derivations, failed literal adapter squares and missing original producers. In particular, the actual AS H0 norm is not H1; geometric F3 is not the original bar K3; a CW Rees model is not a prismatic tower; the graph map does not extend over the new clique triangles; the tag system is not identified with the recorder; a metric section is not a chain map; and no broad parent is completed from these bounded results.
