"""Receiver-local families. Peer inputs earn no duplicate execution credit."""
FAMILIES={}
def add(k,receiver,statement,guards,remaining,next_test,evidence,sources=(),effort=0,source_effort=0):
 FAMILIES[k]=dict(receiver=receiver,statement=statement,guards=guards,remaining=remaining,next_test=next_test,evidence=evidence,sources=list(sources),effort=effort,source_effort=source_effort)
add('work2','Original 85-by-324 Work2 and all 81 integer sectors.',
 'The actual 20-positive branch has exact rational KKT and all 80 strict competitor gaps, continuing the fixed phase line to s=0.38046992730916845 approximately; the next transverse wall is 17-positive. The already saturated 111-positive row is not a new wall.',
 'This is the prescribed phase line and primary objective, not the full phase fan or a changed primary weight problem.',
 'Independent phase direction, full phase fan, changed primary weights, original geometric period and cup comparison remain.',
 'Adjoin 17-positive and certify the next branch; choose a transverse original phase direction and compare actual all-sector optimizers.',
 ['work2-next-dual-v1.json'],effort=10)
add('inverse','Original Work2 compact four periods, zero residues and actual 324 current coordinates.',
 'Changing actual graph resistances at edges 0 and 82 to 3/2 and 5/3 yields a new exact original current optimizer at phase 7/20, with all 81 sector certificates. Four minimum-energy marked lifts give an SPD inverse metric with dual seam entry (0,2)=4/5802183, so the previous diagonal-resistance formula does not persist.',
 'The metric is a positive network energy in retained integer coordinates; it is not yet the Hodge metric of the unspecified original elliptic curve.',
 'Actual geometric cochain/de Rham comparison, marked cup transport, period matrix and original 134 geometric comparison or 367 loop comparison remain; root actual312 product witnesses are a separate completed input.',
 'Transport an actual geometric period matrix into these four integral coordinates and test its Riemann/cup conditions and Hodge Gram against the nonuniform optimizer.',
 ['work2-nonuniform-optimizer-v1.json','work2-nonuniform-metric-v1.json'],['t415-graph-bidomain-2609.18351v1'],effort=19,source_effort=14)
add('heisenberg','Actual integer Heisenberg bar cochains, distinct from original V cellular/cochain maps.',
 'An explicit integer-valued D7 satisfies delta D=C cup theta+theta cup C, universally as a rational polynomial identity. A 14-term Catalan E9 satisfies delta E=theta cup D+C cup C+D cup theta universally. The Catalan recurrence is universally checked through arity 4; arity 5 has 150 exact tuple checks only. Actual finite bar rounding corrects a known nonintegral primitive to an integral one with the same O8 and a certified boundary-norm error bound.',
 'Binomial polynomials are integer-valued on all integers. Coordinate-box bounds are not global bounded-cochain norms. All-arity Catalan, cellular transport, geometric F3/F3d and all sign systems are not established.',
 'All-arity identity or its first counterexample; actual V/K/L chain comparison, prescribed contraction, all 16 signs, 84 and 175 marked tether data and controlled global filling remain.',
 'Prove the Catalan prefix-sum convolution identity or disprove arity 5 symbolically, then transport the actual D7/E9 through a supplied cellular/bar comparison before asserting a geometric filling.',
 ['heisenberg-coherence-v1.json','heisenberg-catalan-v1.json','integral-bar-rounding-v1.json'],['2610.02987'],effort=29,source_effort=7)
add('bogomolov','Retained compact four-torus cup lattice and its newly constructed three-center integral extension.',
 'The coupled commutator beta=(e01+e23,e02-e13,e03+e12) has primitive rank-three kernel with Plucker form -a^2-b^2-c^2. It has no nonzero rational decomposable vector, hence the actual new class-two group has homological B0=H2(G,Z)/M0(G)=Z^3, with Q/Z cohomological dual (Q/Z)^3. Retaining only the first central coordinate instead gives a saturated commuting-decomposable kernel and B0=0.',
 'This is a concrete T^3 central bundle over the retained compact torus; it is not the original abelian fundamental group, nor an algebraic variety or a Hodge cycle. Euclidean quaternionic compatibility does not identify the complex period marking.',
 'Actual geometric classifying maps, original V attachments, cochain/cup comparisons, and effect of nonuniform metric and supplied complex structure remain.',
 'Test whether the same three primitive Chern classes have the required Hodge type for a named period matrix, and whether an original geometric producer supplies this coupled extension.',
 ['coupled-commutator-v1.json'],['2609.23871v1'],effort=13,source_effort=11)
add('q8','Actual original 22-generator 31-relator N and its retained Q8 sections.',
 'All 64 section pairs on all 31 faces satisfy the exact unaugmented Z[N] degree-two chain-homotopy identity using the saved actual edge disks: 1,984 identities, 1,240 nonzero common chains. A new integral cellular-to-unnormalized-bar map gives all 31 original face chain squares and 93 translated squares, using an explicitly Z-linear weak contraction.',
 'The face residual vanishes as a cellular chain in the actual two-dimensional aspherical universal cover. This is not an explicit geometric 3-ball, full periodic totalization, or annihilation of Q8 group cohomology. Root independently finds twisted H2(Q8,E8(-2))=(Z/2)^4; those classes remain nonzero.',
 'Inverse bar/cellular comparison, geometric higher tracks, periodic total H6 and doubled-degree-six classes, coefficient-one and full120 representation faces remain.',
 'Insert the actual face homotopy and cellular/bar map into the periodic Q8 total complex and compute the relevant total differentials, retaining the nonzero twisted H2 classes and coefficient marking.',
 ['q8-face-chains-v1.json.gz','q8-bar-comparison-v1.json.gz'],['2609.19560v1'],effort=28,source_effort=9)
add('signed','Actual signed integral skew monomial complex with unit-square basis.',
 'New integral strands 18 and 19 have H4=H5=H6=0 by exact integer kernel and Smith saturation. Uniformly in internal degree, the last differential contains a -2 identity block on the free integral PBW module, so H6=0 in every strand.',
 'The uniform top-kernel argument proves neither H4/H5 acyclicity nor minimality. Source field Schreyer identities do not replace integral saturation.',
 'Uniform H4/H5 contraction or torsion detection, all geometric and original sign comparisons remain.',
 'Use the explicit block structure to obtain a uniform H4/H5 reduction, or compute the first next strand where the proposed reduction changes.',
 ['signed-higher-strands-v1.json.gz'],effort=12)
add('physical','Original density 1+x, force (0,x), and time-dependent quadratic-y stream-function ansatz.',
 'For psi=A(t)(1+x)^(3/2)y^2+b(x,t)y+c(x,t), the complete coupled coefficient equations force A identically zero. On A nonzero the y^2 equation supplies the two irrational Euler modes and the time mode; the y equation forces (A/7)r^(7/2)log r in c. The constant coefficient then has the uncancellable r^(-1/2)log r term 3A/4.',
 'The argument includes all homogeneous Euler modes and time derivatives on r>0, but only this quadratic-y ansatz. It does not obstruct all physical flows, the A=0 branches, higher-y or nonpolynomial ansatz.',
 'All actual twelve endpoint jets, admissible clock, higher-y continuation and coupling to source finite-machine and original isotopy remain.',
 'Attempt a cubic-y or nonpolynomial ansatz on the same physical equations, or exhibit and check an actual named endpoint pair in the surviving A=0 family.',
 ['physical-quadratic-resonance-v1.json'],effort=20)
add('as3','Actual AS3 curve v^3-v=y^4-y^2 over Z3 and its original rank-six de Rham lattice.',
 'The six forms (1,y,v,y^2,yv,y^2v)dy/(3v^2-1) have integral polar primitives and cup determinant 1/100, a 3-adic unit, hence form the full integral de Rham lattice. The actual affine Frobenius and infinity lift differ by explicitly nonzero exact transitions on all six forms modulo 9; all transition identities pass changed-uniformizer controls.',
 'The integral smooth proper lattice argument uses characteristic zero polar representatives with 3-adic integral primitives; it is not false polar injectivity over F3. Mod9 gluing is not yet a full integral F/V matrix, and Frobenius is not an order-three deck transformation.',
 'Reduction of all glued Frobenius cocycles into the stable basis, compatible V, quotient markings and a genuine integral order-three deck action remain. The distinct J7/A5/CM11 modules require their own maps.',
 'Reduce each actual mod9 glued cocycle onto the displayed unimodular basis, verify F/V adjunction and original quotient maps, then decide whether the mod3 deck action admits the requested integral lift.',
 ['as3-polar-basis-v1.json','as3-integral-gluing-v1.json'],['2609.30236v1'],effort=29,source_effort=26)
add('recorder','Pinned OAI376 finite-machine semantics and original seven-rule recorder.',
 'A fixed 44-instruction machine now implements the actual data-dependent seek loop, stop-or-cap comparison and subsequent two-bit allocation. Literal table execution uses every original recorder rule, preserves full checkpoints, and matches resumed execution. Exhaustive caps 1 through 4 verify all conditional output counts under the separately supplied fair-bit law; cap 10 and hostile tampered-head controls pass.',
 'The program is fixed independently of the cap. Finite deterministic source bits do not establish the iid law; no physical source, native grammar-wide compiler or arbitrary adaptive dispatcher follows.',
 'General adaptive controller lowering, supplied physical iid source, all admissible infinite-tail observer laws, actual physical clock and native composition remain.',
 'Compose this actual finite controller with a proved predictable multi-stream allocator and selected-Gamma interval contract, then supply an actual physical source and retained clock map.',
 ['adaptive-source-recorder-v1.json'],['OAI376'],effort=18,source_effort=15)
add('octic','Original octic q-end marked fat scheme inside the saved local chart.',
 'The actual moving length-eight mark Q[a,u]/(u-a)^8 has multiplication u=aI+N, determinant-one Pascal transport, and flat connection partial_a+partial_u. Over Q the marked coordinate is recovered by trace(m_u)/8; equal length or Cartan data alone lose it. Characteristic two is an explicit failed trace-reconstruction control.',
 'The normal cone retains the nonreduced length-eight base. This eight-dimensional jet model is not the original twenty-four geometric columns and cannot be relabeled as their global gluing.',
 'Actual unrestricted ambient overlap maps, all original twenty-four residue/cycle columns, global marked pullback and effectivity bounds remain.',
 'Supply each actual ambient transition and geometric column, then use the saved Pascal/connection transport to test the full twenty-four-column marked gluing.',
 ['octic-marked-jet-v1.json'],['2609.18454v1'],effort=11,source_effort=9)

def peer(k,receiver,statement,guards,remaining,next_test,evidence):
 add(k,receiver,statement,guards,remaining,next_test,evidence)
 FAMILIES[k]['peer_input']=True
peer('sample','Actual original noncommuting B81 heat operator and unequal-PF head G.',
 'Analytic now certifies positivity of every original B81 heat entry for every real t>=1/10, using a whole interval and semigroup factorization. The exact characteristic-polynomial gcd of B81 and the actual PF head G is x, so every same-time linear intertwiner has rank at most one; the unital reset 1*pi survives.',
 'This does not make -B81 an all-time Markov generator or supply an information-preserving physical clock/state map. The earlier negative heat entry at 1/20 remains.',
 'Sharp positivity threshold, a changed physical clock or genuinely different state/action comparison, original PF/H observable and geometric source remain.',
 'Test scaled or nonlinear clock comparisons against the actual spectra and source state; preserve the original all-real delayed-positive heat receiver as an input.',
 ['campaign-code/theory417/analytic/bidomain-continuous-output-v1.json','campaign-code/theory417/analytic/state-clock-intertwiner-output-v1.json'])
peer('boundary','Actual retained projective compression in the depth-six Q2 building representation.',
 'Analytic proves P*rho(g)^n*P=G^n for every forward integer n>=0 by valuation strata. The inverse compression defect still has rank three, separating the exact forward semigroup law from a group representation.',
 'All-forward-power equality is specific to the actual compressed operator; it does not erase the compact/noncompact action difference or recover inverses.',
 'Actual state-preserving retained corner, inverse/dilation comparison, original PF/H/E81 identification and marked clocks remain.',
 'Test a proposed enlarged retained corner against forward and inverse actions, its exact state and actual lattice coefficients.',
 ['campaign-code/theory417/analytic/projective-forward-output-v1.json'])
peer('cable','Original 324-edge dynamic cable and original L2 versus graph-Hilbert action.',
 'The new exact same-time B81/PF-head intertwiner obstruction rules out transporting the retained state and generator by an information-preserving linear map in these original coordinates. The completed graph-Hilbert star representation and prior original-L2 unboundedness remain distinct inputs.',
 'A finite vertex-clock obstruction is not a classification of all cable actions or all physical clocks.',
 'A genuinely different bounded original-L2 action, actual PF state/energy map on graph-Hilbert space, full domain and original geometric comparison remain.',
 'Construct the requested state/energy comparison on the actual graph-Hilbert domain or change the action and verify boundedness, endpoint conditions and generator intertwining.',
 ['campaign-code/theory417/analytic/state-clock-intertwiner-output-v1.json'])
peer('geometric','Original geometric Work2 markings compared with new actual ramified curve and root cycle producers.',
 'The actual degree-two ramified Eplus cover has a declared integral cut basis with invariant and anti-invariant cups 2J, primitive sublattices and gluing group (Z/2)^2 of index four. Division by two fails on integral cycles. Root separately reconstructs a smooth prime conic C0+C3-C116 with all twenty-eight marked period functionals; neither producer identifies the original Work2 cochain marking. Root now also supplies actual rational-function witnesses for all312 original catalog product relations, which are a separate completed input under root adoption.',
 'The newly declared curve cut basis, original Work2 basis and NS18 index-sixteen lattice are different marked objects. An actual cycle in the root K3 receiver is not the absent original cochain comparison.',
 'Original marked Work2 cochain/de Rham/cup map, original134 marking, original NS8/index16 comparison, 367 ruling and elliptic-loop map, and actual CM15 cycle remain.',
 'Identify one named original integral loop/cochain with the explicit cut basis or root cycle and check its degree, cup, period and polarization rather than matching dimensions.',
 ['campaign-code/theory417/analytic/eplus-integral-gluing-output-v2.json','campaign-code/theory417/root/marking/residual-period-inverse-v2.json','campaign-code/theory417/root/marking/product312-compilation-v1.json'])
peer('witt','Actual finite Witt receiver with newly added absolute base dt at length one.',
 'Analytic constructs the full absolute W1 complex over F3[t^3]: source ranks 30/57/27 with H ranks 4/7/3, target ranks 81/162/81 with H ranks 9/18/9, and actual e->delta^3 cohomology map ranks 3/3/0. Thirty coefficient chain-square checks pass; positive Witt lengths require extra d[t] terms.',
 'The new H1 rank seven is not an identification with seven negative cotangent classes. The completed416 finite F/V/R q1 module remains input; W1 is not the full higher-length operator-closed cone.',
 'Positive-length coefficient multiplication/differential, all F/V/R-compatible cone maps, negative cotangent comparison, filtered PD/Nygaard and solid maps remain distinct.',
 'Extend the actual coefficient/dt complex to length two, enforce Witt differential relations, and compute its marked cone before comparing negative cotangent or filtered solidification.',
 ['campaign-code/theory417/analytic/witt-base-dt-output-v1.json'])
peer('integral-peer','Distinct actual J7 and A5 mod3 modules, original CM11 kernel and AS3 integral receiver.',
 'Geometry now supplies actual Cech F,V,cup for A5 and J7, and identifies the J7 three-dimensional isotropic kerF^2 intersect kerV^2 under the original degree/killed-three hypotheses. This is an actual embedded three-primary subquotient, not an AS3 substitution; the original Hermitian coefficient matrix and integral target map remain.',
 'AS3 has a different curve, lattice and a-number. Equal dimensions, scalar Frobenius returns or primary orders do not supply a marked comparison.',
 'Original coefficientwise Hermitian map, target identification and pairing transport, integral lifts, AS3 quotient maps, and derived/solid comparison remain.',
 'Reduce the original Hermitian map on these actual Cech bases and compare its integral cup and Bockstein with the supplied kernel, keeping AS3 and Witt receivers separate.',
 ['campaign-code/theory417/geometry/hyperelliptic-BT1-output-v1.json'])

MAP={1:['work2','inverse','sample','geometric'],2:['heisenberg','bogomolov'],3:['inverse','heisenberg','bogomolov','sample','geometric'],4:['q8','boundary'],5:['signed'],6:['physical'],7:['physical','cable'],16:['heisenberg','bogomolov'],25:['boundary'],28:['boundary','sample'],36:['physical'],37:['sample','cable'],38:['inverse','heisenberg','geometric'],39:['inverse','signed','geometric'],40:['recorder'],42:['as3','integral-peer','witt'],44:['recorder'],46:['heisenberg','bogomolov'],48:['witt','integral-peer'],53:['inverse','geometric'],54:['work2','inverse','sample'],55:['work2','sample','cable'],56:['sample','recorder','cable'],58:['boundary','sample'],60:['heisenberg','bogomolov','sample'],61:['inverse','sample','cable'],63:['physical','recorder'],66:['boundary','sample'],67:['boundary','sample'],72:['sample','recorder'],73:['heisenberg','q8','boundary'],75:['sample','recorder','cable'],79:['octic']}
