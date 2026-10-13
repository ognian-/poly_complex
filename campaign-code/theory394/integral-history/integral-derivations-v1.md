# Theory394 integral/history: derivations and exact authority

This is an advisory mathematical packet, not an atlas mutation. The pinned opening baseline is `1de56b21e6de4e137d03a96f2298ccbffeb529f3`. The complete assignment and original questions are retained verbatim in `per-test-results-v1.json`. All 24 tests receive a changed construction, exact computation or receiver-specific obstruction. No original broader parent is declared closed. `automatic_promotions = 0` throughout.

Exact runnable programs and complete rational/integer output are in this directory. Run Sage programs from repository root with `OPENBLAS_NUM_THREADS=1 ./campaign-code/theory361/run-python.sh campaign-code/theory394/integral-history/PROGRAM.py`. Python orchestration programs use ordinary Python3. The seal pins code, output, source windows, initial questions, current receiver descriptions, all 259 facet passes and 750 binding handoffs. No historical module, mirror source or read-only hardlinked public view was changed. Root alone adjudicates atlas admission.

## 1. Original Work2: strict sector classification, winner face and subsequent sample

The receiver is the actual original integer matrix A with 85 period rows and 324 degree-three coordinates. Put W=diag(w_j), where w_j=1+(j mod3)/5, x=Wu and B=AW. For affine original period vector p(t), an integer period sector n asks for Bu=p(t)-n. The primary objective is R=||u||_infinity, followed by E=||u||_2^2. Thus no uniform unweighted x-norm is substituted.

A primary dual vector y is valid when ||B^t y||_1<=1. It gives

    R >= y·(p(t)-n).

The retained six rational duals and exact integer boxes cover all 243 possible sectors on the inherited interval. Theory393 supplied endpoint primals and a piecewise affine radius with its genuine wall at 3200/9. A feasible point at each endpoint interpolates to a feasible point throughout its affine-radius interval, because all equality rows and inequalities are affine. This proves attainment by the listed families but by itself does not exclude unlisted interior minimizers.

`work2_strict_continuation_v1.py` closes that precise gap. For every candidate n and every retained y, subtract the proposed radius to obtain the affine function q_y,n(t). Any minimizing sector must lie in the closed interval intersection defined by q_y,n(t)<=0 for all six y. The script intersects these rational half-lines exactly, without grid sampling. For all 138 sectors outside the left family this intersection has empty overlap with (355,3200/9), and for all 162 sectors outside the right family it has empty overlap with (3200/9,1157). Together with the retained interpolated primal witnesses, this gives exactly 105 and 81 minimizing sectors on those respective open intervals. At the wall the retained 186-sector statement remains an input.

For the secondary problem, with active bounds u_j=s_j R and free coordinates F, solve

    B_F u_F = p(t)-n - sum_active B_j s_j R(t),
    u_F = B_F^t (B_F B_F^t)^(-1) rhs

on an independent equality-row basis. All original 85 rows are checked afterward. Equality multipliers and signed active multipliers give the exact KKT certificate. Several nonwinner choices of equality multiplier at t=1157 have zero multipliers whose affine continuation immediately changes sign. Their saved branch endpoint 1157 is only the endpoint of that chosen certificate. It is not proof of a mathematical chamber wall: redundant equality rows allow other multiplier choices. This failure is preserved in `work2-strict-continuation-v1.json.gz` and qualified by the later winner receipt.

The actual winning sector is index40. `work2_winner_event_v1.py` retains all 324 coordinates as rational affine polynomials and proves its KKT feasibility through

    t_* = 209200/179.

At t_* coordinate42 first meets the lower weighted bound. To prove global secondary optimality over this whole interval, use each other sector's feasible dual at t=1157, keeping its multipliers fixed. Its dual value is an affine lower bound L_n(t) for that sector's energy at the affine radius. The winner energy E_*(t) is quadratic and convex. Therefore L_n-E_* is concave, and its minimum on the closed interval is at an endpoint. All 80 endpoint minima are strictly positive. The integer boxes remain unchanged through t_*, and the six primary duals exclude all 162 other sectors. This proves the unique global secondary winner on [1157,t_*]. It is stronger than a winner-only numerical sample.

Adding coordinate42 to the old active set gives a candidate vector that agrees at the event but fails some original equality rows for t>t_*. Its exact residual polynomial is saved. A large later bound found among that candidate's coordinate inequalities has no optimizer authority because the equality test already fails. The next step needs an actual pivot, not automatic continuation of an invalid face.

`work2_after_event_v1.py` supplies a new global primary calculation at t=1170. Exact integer-sector exhaustion and primal/dual certificates give

    R(1170) = 6273/114625.

The artifact verifies all original equations and periods. In the retained old winner sector a new exact quadratic optimum has 17 active bounds, including42. Its full rational vector, multipliers and energy are saved, and strict convexity makes it unique within that sector. The other minimizing sectors' quadratic energies at1170 have not all been compared. The packet therefore does not call this the global secondary winner. Nor does the present computation identify the entire primary chamber between t_* and1170.

Programs: `work2_strict_continuation_v1.py`, `work2_winner_event_v1.py`, `work2_after_event_v1.py`. Tests1 and55 share this family; the source19 receiver-local execution uses these actual original matrices. A geometric lifting-volume theorem still needs its own map and volume comparison.

## 2. Two independent rounding walls and exact stabilizers

`two_walls_v1.py` varies h02=p_a and h03=p_b in (0,1), while h01=h12=49/100 remain fixed. It retains all 486 coordinate choices and the 324 original closedness equations at radius1/2. An unaffected half-integral coordinate gives the lower bound1/2. Each nonempty enumerated fibre attains it.

For each coordinate, its possible nearest integer choices are computed by the exact floor/ceiling interval. On this specified slice those lists change only at p_a=1/2 and p_b=1/2. Therefore the nine exact samples at each parameter in {1/4,1/2,3/4} represent the entire arrangement, not an empirical grid approximation. The program reduces all equality constraints over the finite binary choice variables and exhaustively branches over the remaining variables with the pinned C++ counter. It adds each C3^2 subgroup's fixed equations and counts again.

Away from both walls there are4 cochains, all fully fixed. On a single wall there are2816, of which32 are fully fixed and2784 have exactly the relevant order3 stabilizer. At the double wall there are71,319,424 cochains. The fully fixed count is256. The four exact order3 stabilizer counts are22,272,22,272,4,944,4,944; their sum with the full and trivial counts is the total. Two distinct order3 subgroups of C3^2 generate the full group, so subtracting the fully fixed set from each subgroup-fixed set produces disjoint exact-order3 classes. The remaining71,264,736 have trivial stabilizer.

The historical count19,232,896 concerns another parameter slice. It is preserved as provenance, not reused as this intersection count. The all-four-period or arbitrary84-phase arrangement remains open.

## 3. Actual powers, coefficient variance and strict cup obstruction

For an original periodic3 cubical cell (v,I) and sign character chi, define the m-power chain map from source chi^m to target chi by summing the m^|I| subcells. If o ranges from0 to m-1 in the active coordinates I and is zero otherwise, its target origin is (mv+o) mod3 and its coefficient is

    product_a chi_a ^ floor((m v_a+o_a)/3).

This is the actual lift/deck formula, not multiplication by a harmonic scalar. When a cubical boundary is taken, adjacent internal faces cancel; the exterior source seam contributes chi^m, exactly the source monodromy. This proves the chain identity. The program checks every addressed basis cell through degree3 for m=2,3,6,9 and the required character changes.

Subdivision offsets concatenate uniquely under composition. Thus P_m^chi P_n^(chi^m)=P_(mn)^chi, with the order determined by source and target systems. The explicit integer matrices check P3P3=P9 and both factorisations ofP6. In particular even powers cannot be treated as endomorphisms of an arbitrary negative sign character.

The coefficient product for cup remains chi psi. The fixed cellular Alexander-Whitney cup is ordered by cube axes. Pulling a subdivided edge cochain back by summing subedges does not evaluate a vertex cochain at every internal left endpoint. Hence P_m^*(f cup u) need not equal P_m^*f cup P_m^*u at the cochain level. The saved0cup1 basis witness gives an exact nonzero difference. A continuous power map still induces a ring map on cohomology; the next operand is an explicit cup homotopy and its higher composition coherence, not a false continuous-map obstruction.

`marked_cochain_refinement_v1.py` consumes root's actual binary cellular subdivision s and monotone collapse p, with ps=1. It applies p* to the original t1157 winner, producing5184 degree3 coordinates on the periodic6 grid. For every one of the85 actual marked3chains z,

    <p*u, s z> = <u, p s z> = <u,z>.

All85 rational equalities are checked individually. Each coarse k-cell has2^(4-k) nonzero preimages under p: its active fine edges must have odd origin, while each inactive vertex can have either child. These supports are disjoint, so the flat cochain Gram is multiplied by2^(4-k), hence2 in degree3. Chain subdivision instead has2^k subcells, hence Gram factor8 in degree3. Root's proof that p* preserves the ordered cup is retained as a watched producer. No original anisotropic/sheared metric or95 geometric marking is identified merely from these flat cellular formulas.

Programs: `signed_adjacent_v1.py`, `marked_cochain_refinement_v1.py`. Root's binary subdivision and85-mark construction receive no duplicated producer credit.

## 4. Adjacent integral syzygy quotient

The degree4 non-null comparison from Theory393 is retained with its actual integral torsion and primitive observer. The fresh question is whether the next original graded term extends that new quotient.

` signed_adjacent_v1.py` (filename without the leading display space) reconstructs the original signed skew-polynomial relations and degree5 kernel overZ. Kernel coordinates use the row module's HNF basis, rather than assuming an arbitrary returned kernel basis is identical to the module coordinate basis. That distinction matters for every multiplication and Smith coordinate.

Let K5 be the exact degree5 syzygy lattice and T5 the image of degree4 syzygies multiplied by each of x,y,z, with all original signs retained. The exact kernel test verifies each column. Both ranks are29; Smith reduction of T5 in K5 coordinates has29 diagonal entries equal to1. Thus K5/T5=0 integrally, not merely after tensoring withQ. In particular all three descendants of the retained primitive degree4 quotient class vanish in this new quotient. Reduction checks overF2,F3,F5 agree. The old degree4 comparison remains non-null because its own observer still pairs1; adjacent quotient vanishing does not provide a chain homotopy of that prior map. A complete graded resolution, source field/left-module comparison and geometric attaching map remain separate tasks.

## 5. Source20: the actual Gamma(5) coefficient module and induced map

This computation is on an actual instance of the source arithmetic extension: A=Z andp=5. The group SL2(Z) is C4 amalgamated overC2 withC6. Gamma(5) has trivial intersection with these finite stabilizers, so its quotient Bass-Serre graph has

    vertices SL2(F5)/C4 disjoint-union SL2(F5)/C6: 30+20=50,
    edges SL2(F5)/C2: 60.

The boundary has rank49. Its primitive integer kernel is N_ab=H1(Gamma(5),Z), free of rank11. The left action of the120 finite matrices permutes cosets, preserves the boundary and induces exact integral matrices L(g) on this kernel. For row chains use the associated right module R(g)=L(g^-1)^transpose. The code verifies its composition law and identity action.

Take S=[[0,-1],[1,0]], T=[[1,1],[0,1]] mod5. A presentation of SL2(F5) is s^4=t^5=1,(st)^3=s^2. The central element s^2 has order2 and the quotient is the (2,3,5) triangle group A5, so the actual120-element matrix quotient is this presentation. The Borel group has generators A=diag(2,3),T and presentation a^4=t^5=1, a t a^-1=t^4. It has order20. These source relators are evaluated literally in matrices.

For a word w, row-module Fox derivatives sum R(prefix) for a positive letter and minus R(prefix after inverse letter) for a negative letter. With d1 formed from R(generator)-I, telescoping gives d2 d1=0. The program checks that identity for every relator block. It then takes the exact integral kernel ofd1 and expresses alld2 rows in its HNF basis before Smith reduction. This computesH1 with these coefficients; a presentation2complex suffices in degree1 and no asphericity claim is needed.

The computed groups are

    H1(B(F5),N_ab) = Z/10,
    H1(SL2(F5),N_ab) = Z/20.

A breadth-first word forA inS,T defines the actual inclusion chain map. Each Borel relation maps into the integral target boundary lattice, not just its rational span. Transforming the induced cycle map by both Smith basis changes gives the1-by1 torsion map [14] modulo20. It is injective because14 has order10 inZ/20, with cokernelZ/2. On5-primary parts this is an isomorphism; the integral endpoint isomorphism needed by a naive cokernel argument is false in this instance.

The source spectral-sequence term is E2_(1,1). Its incomingd2 is fromE2_(3,0), and E-infinity_(1,1) is a cokernel, not a kernel. We have not computed the two actual integralH3 endpoints or their incomingd2 images. Thus the new endpoint failure does not by itself determine the final cokernel map or refute the source's correctly scoped primary theorem. Also H1(B,Z)=Z/4 whileH1(SL2(F5),Z)=0, so their mod2 H2 UCT Tor contributions differ byF2 versus0. Dropping prime-to5 terms would erase a real operand.

Program: `sl2_actual_module_v1.py`. Output includes all boundary, action, kernel, relation, chain-inclusion and cycle-coordinate matrices, so the natural map can be independently reconstructed.

## 6. Source13: original Ainf Galois uniformity and the section obstruction

The original transported two-row transition is

    T_n = [[0,xi_n^3],[-xi_n^2,0]].

Retained actual fullG_Q3 descent supplies q_n(g)=g(xi_n)/xi_n as an Ainf unit. This follows from preservation of the corresponding principal Fontaine kernel; Frobenius and its inverse images commute with the action. The actual factors u_g=g(t)/t, cohomological h_g and the transported divided-target factor phi(q_g)^r are units and are not discarded.

If C_n=diag(a_n,b_n), direct matrix multiplication gives

    C_n g(T_n)=T_n C_(n+1)

exactly when

    a_(n+1)=b_n q_n^2,   b_(n+1)=a_n q_n^3.

Starting with the actual unit-valued C0, this gives unit entries and inverse entries at every n. `source13_uniform_v1.py` verifies nine independent formal Laurent-polynomial instances, and the displayed multiplication proves the recurrence for alln. Coherence with the actual group action follows from the original C0 action and the transition compatibility; the recurrence does not replace it by arbitrary scalar characters.

Put I=(3,[varpi_flat]). Galois preserves the tilt valuation, so [g(varpi)]/[varpi] is a Teichmuller unit and g(I)=I. Multiplication by any Ainf unit preserves everyI^r in both directions. Consequently C_n g preservesI^r exactly with a bound independent ofn. It preserves the uniformI-adic c0 module, is an isometry there, and commutes with1-S. The retained inverse of1-S on this c0 module is unique, so it is Galois equivariant. Each finite coordinate has the original continuous action; on c0, finite-coordinate approximation plus this uniform isometry gives continuity for the resulting action when those original coordinate actions are used. No completed solid tensor product or arbitrary localized graph domain is inferred from this argument. Analytic394 separately checks its weighted graph-domain consumer, with zero duplicated producer effort.

The normalized full Roos product contains the point-section y_n=(1,0) at every stage. Equivalently one chooses the stage generator of each principal ideal before normalization. It is a section over the one-point test object but does not tend to zeroI-adically. Therefore the identity-coordinate map from this full section product into c0 does not even exist as a map of underlying modules. The improved uniform Galois control does not remove that obstruction. An actual nonidentity comparison, a proper decaying source subcomplex, or a different completion with a proved tail condition is needed. Replacing q_n by3^-n is an exact hostile: it ceases to be an Ainf unit and destroys the uniform bound.

`source13-uniform-galois-v1.json` is frozen and consumed by analytic; no later reinterpretation enlarges its authority.

## 7. Length3 coefficients and the all-length critical dlog obstruction

For the2typical length3 Witt ring use the universal ghost polynomials

    w0=x0, w1=x0^2+2x1, w2=x0^4+2x1^2+4x2.

Solve the addition and multiplication identities overZ, performing the divisions by2 and4 before reducing toR=F4[e]/e^10. This retains the carry terms. Reducing first would falsely erase them. `witt3_v1.py` records the resulting universal polynomials, evaluates the actual coefficient operations, and checks3600 pairs for the Frobenius, Verschiebung, restriction and critical inverse identities. HereF is componentwise square, V(x0,x1)=(0,x0,x1), and restriction drops the last component. At length3 the integer4 is nonzero, so the length2 coefficient model cannot simply be reused.

For u=1+e+alpha e^2+e^4, du=de in characteristic2. Its inverse has nonzero e,e^3,e^5,e^7,e^9 coefficients, so du/u has nonzero odd-power components. Since d(e^k)=k e^(k-1)de, the image ofd:R->Omega_R^1 contains only even powers. The relation d(e^10)=0 imposes no further relation in characteristic2. Hence du/u is not exact. For every Witt lengthn, restriction ofdlog[u] isdu/u and restriction commutes withd. Exactness at lengthn would imply exactness at length1, a contradiction. This proves nonexactness for alln without claiming the entire W_nOmega^1 presentation.

The retained fullW2 presentation/relative initiality is an input. Constructing the fullW3 differential object requires newV^2 anddV^2 generators and their relations. The current coefficient computation is not that presentation. The literal source13 Nygaard diagram uses a smooth proper formal scheme overO_C, a prismatic complex, xi and Frobenius truncations. The nonreduced characteristic2 ring here is not that receiver. No comparison from the generated I_i dI_j filtration to the named source Nygaard/Rees filtration has been supplied.

## 8. Actual topology: projection, RAAG, residue collision and history map

`addressed_topology_v1.py` gives an actual projection of the original periodic3 T4 three-skeleton onto axes0,1 and then the retained four-piece geometric extension retracting toT2. Every signed chain column is checked. The original axis2 loop consists of three edges and is nontrivial in the source, but maps to the identity, as does the source identity path. Thus a proposed unique identity-factorization lift fails on actual words. A named original primitive3cycle detected with pairing1 maps tozero because targetH3=0. This is a real continuous comparison with an explicit kernel, not a missing generic map. It cannot identify the original class-preserving attachment with the collapsed target.

The same program maps the actual Salvetti complex ofRAAG(path0-1-3-4) to originalT4. Each generator traverses its named coordinate loop of three edges. Each of the three commutator relators fills an actual3-by3 square, hence27 square faces total. All16 sign-character chain squares are checked. The nonedge commutator[a0,a3] is nontrivial in the RAAG because deleting the other generators retracts toF2; it is trivial in the torus. Therefore the displayed map induces abelianization and cannot have a group inverse. A correct original circuit relift has to retain this lost information.

`residue_tori_v1.py` changes the source honestly to four disjoint oriented3tori. Map the ithT3 intoY_t=rose4×T2 by its first loop to the ith rose loop and its other two loops toT2. Collision merges rose loops0 and1 intoY0=rose3×T2. These are actual continuous product maps. At the chain level use the product CW complexes; all boundaries, chain-map identities and integral cones are computed. Before collision the map is injective onH3, is surjective onH2 andH1, and has the expected component kernel. Its cone ranks in degrees4..0 are(0,3,6,3,0). After collision H3 has a rank1 kernel and the corresponding cone ranks are(1,5,7,3,0). Every nonzero Smith divisor is1, so there is no hidden torsion.

All targetH3 classes are decomposable products of three degree1 classes. On the original same-open receiver of rationalH1 rank2, the wedge of any threeH1 classes iszero, so any map pulls these decomposable target classes tozero. This says nothing about other indecomposable originalH3 classes. Geometry394 constructs a weighted log-CY pair on this changed target open and shows even Rees base changes normalize constantly while odd ones remain nontrivial. It does not make that target equal to the original84/95 affine open or supply its mixed Hodge map.

For the changed nonspherical source use the actual26-tetrahedron Heisenberg nilmanifoldN with circle coordinate x. LetP be the actual788-edge retained history path with continuous parametrization gamma. The map

    n -> (gamma(1576 min({x},1-{x})), n)

is a continuous graph mapN->P×N. The two endpoint x-faces have the same first-coordinate value0, and the other identifications preservex, so it descends across every face. The first coordinate covers[0,788], meeting every integer history state; the second coordinate is the identity and therefore degree1 on the fundamental cycle. The source was changed toN, which is nonspherical. The earlierS3-to-asphericalN degree-zero obstruction is retained. Original primitive-machine and physical attachments are not supplied by this changed source.

## 9. Genuine concurrent transition cells and third coherence

The original primitive deterministic machine has one successor from a full state. Thus a state-injective directed square with two distinct outgoing edges cannot map into it. That argument remains correct for that receiver.

Define instead a concurrent receiver with two independent copies of the actual retained full-state machine paths. SetL_X=T_X×id andL_Y=id×T_Y. Because the guards inspect only their own tape, both orders are admitted exactly when both individual steps are admitted, and the resulting full state is identical. The program verifies all788 and500 saved native transitions and binds every one of394000 product squares to its actual boundary addresses. These are genuine cells in the declared concurrent receiver. Its state list and square orientations agree with the exact product on which root393 builtF2.

Root394 now suppliesF3 on that same product, with deltaF3=R3 via the retained contraction and formula-F3 obstruction timesK3. The output has81 exact third-identity checks on each axis and27 nonzero values, including2561394/18191447 and656250/4657463. This is a watched root producer; this lane takes no duplicated credit. Third coherence is not an all-ordersA-infinity theorem. The original one-tape or physical map remains missing, and the next actual Stasheff obstruction is a legitimate successor question.

## 10. New arithmetic star generator

`new_building_v1.py` adds g=I+E12 to the old threeQ2 stars and their images. It reconstructs every actual integral lattice and coefficient intersection, giving41vertices,111edges and71chambers, with eight vertices not in the old union. Boundary identities and integer Smith calculations yield freeH0 of rank3 andH1=0 without torsion.

The actions ofg,h=I+4E23 andk=I+4E13 are computed in every chain degree; their Heisenberg commutator and central relations hold, andg^2 is the oldI+2E12 action. Matrix inversion initially produces aQ matrix, so the program explicitly returns these integral matrices toZZ before forming column lattices. A rational column span would saturate away arithmetic information and was rejected during development. No complex reductive toric/scaled-ray theorem applies without the missing comparison; the present arithmetic chain action alone is not that source hypothesis.

## 11. Actual geometric Heisenberg prisms and remaining seams

On aD4 tile with deck integers(i,j,k), write its local coordinate relation as

    x=X+i, y=Y+j, z=Z+k+iY.

The actual homotopy isH_s=(X+si,Y+sj,Z+s(k+iY)). Direct differentiation gives

    H*theta = dZ-X dY + (k+iY-jX-sij) ds,
    theta=dz-xdy.

Consequently the endpoint connector integral isK=k+iY-jX-ij/2. For an oriented edge in the tile,

    integral(top theta)-integral(bottom theta)-Delta K = -i DeltaY+j DeltaX.

The right-hand side is the exact integral ofdtheta over the swept edge strip, with the retained product orientation. The program checks this identity on all73744 edge occurrences in10572 pieces, and checks each polygon's cyclic edge adjacency. The product-cell prism convention then givesdP+Pd=top-bottom locally.

A shared geometric edge may occur in two different deck charts. TheirK values need not agree. The receipt records3042 nonzero connector differences. Until those differences have their actual oriented side2chains and compatible corner relations, no global identity-toD4 homotopy or original whole-box prism is claimed. Indeed the previously retained degree obstruction remains an input. Rational theta integrals are kept separate from integer bar cochains. The full pulled-back tensor16X^2+16Y^2+256Z^2, domains and seam conditions are retained; a scalar or horizontal-only approximation would change the receiver.

## 12. Positive-volume source coding, native second draws and operation exclusion

The normalized source density is

    rho(z,u,h)=45/128 (1-z^2)^2 (1-u^2),  -1<z,u,h<1.

Use

    Z(z)=15/16 (z-2z^3/3+z^5/5+8/15),
    U(u)=3/4 (u-u^3/3+2/3), H(h)=(h+1)/2.

Their product Jacobian is exactlyrho. Each marginal is strictly increasing on the open interval. Hence this is an actual measure isomorphism from the open density cube to the unit cube, modulo boundary null sets.

On the first two unit coordinates letp=4/9,q=5/9 and define the generalized baker by

    (x,y) -> (x/p, p y)                    if x<p,
    (x,y) -> ((x-p)/q, p+q y)              if x>=p.

Both Jacobians are1. Their images are disjoint horizontal strips covering the square, so Lebesgue measure is preserved. The first-coordinate itinerary is the Bernoulli law with branch1 probability4/9. Conjugating by(Z,U,H) gives an explicit density-preserving piecewise map on the physical source cube. Inverse iterates determine the negative itinerary and forward iterates the positive one.

The saved registered outside cylinder fixes the actual symbols from-11 through12. Taking its exact two coordinate intervals and pulling them back through the CDFs gives positive volume and probability24414062500000000/79766443076872509863361. The new asymmetric child cuts one normalized residual coordinate at2/3 and therefore has conditional probability2/3. This is a preimage computation, not the zero-measure radix49 endpoint embedding from earlier work. The old endpoint null result remains true for that embedding.

Analytic394 independently consumes the frozen map. Its complete16-entry4-bit law is correlated after the asymmetric cut; the next bit has probability2/3, not4/9. Its stopping reader determines when an entire weighted cylinder lies below thecut. The unresolved tail probability is at most(3/2)(5/9)^n and E[T]<=27/8; afterT, disjoint retained tail streams have the iidBernoulli4/9 law and can feed the specified shared-argument DAG. This consumer does not construct the original prescribed smooth-force flow. The baker is piecewise and explicitly changed. A smooth-force itinerary/clock semiconjugacy, initialization and original observation map remain required.

`crossed_tail_v1.py` varies a literal crossed guard ataddress7 ofword0011 over three work letters, three history labels and two markers, producing18 variants. Exactly the three empty-history/marker0 states enter the first return domain; the other15 reject before returning. The accepted work data are actually overwritten, but recorded history lets the full inverse recover them. No untouched-remote-tail assumption is used.

For a second draw, encode each of the six retained source graphs in its17-bit word and concatenate two independently supplied words. All36 ordered pairs undergo two actual native macros; the full inverse recovers both graph profiles. Each pair has probability1/36. The randomness is supplied source ancilla, not generated by a deterministic instruction table.

A further operation guard is exact for this language. Encode positivep/q canonically as1^p0 1^q0. Reciprocal would output1^q0 1^p0, preserving length. Each current positive tag macro deletes2 and appends4or6 symbols, increasing length by2or4. Forp!=q zero steps give the wrong word and any positive number gives the wrong length. Thus canonical reciprocal is excluded at these return cuts;11010->10110 is a concrete witness. This does not exclude other encodings, output observers or new primitive languages, and supplies no general incomputability theorem. The originalM1 monotone zero sweep remains distinct from this declared tag-simulating table.

## 13. Conditional source Laplacian on actual AF cylinders

The actual root balanced stages at depths0,3,6 contain307,1842,11052 paths. Every prefix has exactly six legal three-step continuations; the exact Perron-Frobenius weight ratio is1/6. `af_laplacian_v1.py` checks every one of2149 prefix fibres between these stages, retaining the old grade and all nine period labels.

Separately use the source conditional return-prefix tree and its literal cylinder Laplacian. The base six-leaf space embeds as prefix-constant functions into the36-leaf branching[2,3,2,3] or24-leaf branching[2,3,2,2] spaces. IfJ is that exact0-1 embedding, the deeper pair contributions annihilate a prefix-constant function; on the retained prefix pairs the conditional masses sum to the coarse mass. The program calculates the complete rational matrices and verifies

    L_fine J = J L_coarse,  mu_fine J=mu_coarse,  J1=1.

The35 two-colour starts and875 four-colour conditional copies remain explicitly separate. The rootAF is the35-start graph; the875-start object is not silently its global graphCstar algebra. These are diagonal cylinder intertwinings, not an offdiagonal matrix-unit generator, a global Dixmier spectral triple or the original physical heat domain. The next task must construct those operators and domains while retaining all nine fixed central summands.

## 14. Same-force support and traction obstruction

For rho=1+x and the retained exact shear

    V(x)=-x^2/4+x/2-log(1+x)/2,

one obtainsVprime=-x^2/(2(1+x)), hence rhoVprime=-x^2/2. Its derivative is-x, balancing the specified forcef=(0,x) in the stationary shear equation. On a strip0<x<L with periodic transverse coordinate and pressure independent of that coordinate, zero entry stress therefore forces exit stress-L^2/2. Its magnitude balances the integrated forceL^2/2. ForL>0 the same force cannot coexist with zero stress at both ends in this receiver.

The explicit cutoff multiplier(1-x/L)^4 is differentiated exactly; the resulting force residual is nonzero and is saved. This is a genuine test of support/seam gluing, not an all-flow no-go theorem. A different allowed pressure, transverse dependence, boundary traction or original box map may change the problem. The actual recorder observation/initialization map remains unsupplied. The previous relaxed third derivative atx=0 remains an input, not a claim of the originalC3-zero seam.

## 15. Source23: fresh corrected receiver services and honest runtime boundary

The ordinary current reviewed queries and corpus query were frozen and run before constructor selection. They use the corrected393v2 frontend and declared configuration. The existing public review view at `/home/ogi-agent/github/poly-complex-theory393-public-review-fe9f3b4f5ec5` is read-only, including all hardlinks. No new view or historical-module patch was made.

The frozen stage budgets include60seconds for the Source-owner load/query route. Both the ordinary wrapper route and an external profiling driver stopped at their fixed60second budgets. The driver first verifies the view, then imports the actual pinned frontend and uses only Python call profiling; it does not replace any verifier or backend method. Its events show entry into successive verifier/load stages, including theTheory357,358,359 verifiers. It never records a completed Source-owner load/query. First-entry timestamps cannot attribute the entire remaining time to a single verifier. The public wrapper verifies the view again after the stopped runs. These receipts diagnose incomplete loading under a bounded budget. They are not no-path outputs and prove no missing-construction theorem.

Eight fresh questions freeze new corrected-receiver operands before either retrieval ordering: return branching[3,2,3,2], return branching[4,2,3,2], global-physical conditioning hostile, changed DPP cells[1,3], bool-schema hostile, Work2 period face, c0 Galois and signed cup. The two orderings are the current qualified literal matcher and the retained untrained fixed statement-IDF helper. Each gets two proposals for each question, hence16 exact receiver/action probes. A proposal is executable only when the corrected record explicitly binds a callable service and the supplied input matches its exact receiver. No keyword coincidence creates a port.

The literal order produced four actual subprocess calls, IDF seven. These call counts differ despite equal allocated/used exact receiver probes, because written-only proposals do not execute. Successful services return exact conditional-Laplacian or DPP receipts; global-physical and bool hostiles reject with their schema/receiver guards. Some proposals call the same mathematical family twice. These are repeated family probes, not independent training examples. The signed-cup question shows a real retrieval loss for IDF and is preserved. No general improvement theorem or statistical gain is inferred.

The frozen artifact's field `effective_independent_question_families=4` is qualified explicitly: the eight questions cover two executable families and three written-only topics; it is not a statistical effective sample size. Training ESS is0; there are no learned weights, native ports or RL readiness. The new questions are temporally fresh but context-informed, so they are not an independent unseen whole-lineage holdout. A fresh runtime reviewer should inspect semantic relevance and stage behavior under an independently frozen budget.

Literal source23 includes theRL/exact-method survey and a bounded-degree sampler warmup. Fresh exact source windows retain the survey's intended separation of proposal ordering from host bounds. A learned branch or cut score never proves soundness. The sampler warmup hasJ=(Delta+1)^O(L), B_L^2 depending onJ, and runtime exponentO(log(Delta+1)); it is not the universal-degree result. AI-assisted revisions are one provenance family, not independent verification. The present execution instantiates the typed control/host-checker mechanism with fixed baselines, not a reproduction of the cited learned studies or the full unbounded-degree sampler theorem.

Programs: `source23_diagnose_v1.py`, `source23_stage_driver_v1.py`, `source23_unseen_v1.py`. Question, input, stdout, stderr, stage profile, comparisons and post-stop view verification are all retained. Source23 execution credit belongs once to this lane; the later independent runtime review is a consumer.

## 16. Coverage, sources, watched producers and remaining frontier

The full259 facet profiles preserve each literal question, completion test and active guard, retain historical393 assessments as history, and attach current394 producer arguments and next exact consumers. The750 binding rows preserve distinct parent questions and their original predicates; shared proof families are not counted as750 independent experiments. Every owned literal source action and all three supplements retain their original current source record, changed result, exact source guards, falsifier/reopening data and next application. Source13 and23 have this lane as primary owner. Shared graph/routing/action families are counted once.

Fresh source windows are pinned under `fresh-source-read-windows-v1.json`; the corpus mirror and the named OpenAI manuscript repository are read-only. Source-specific mismatches remain explicit: complex reductive toric versus arithmetic building; field/left-module versus integral/right-module; source smooth proper prismatic versus nonreduced characteristic2; original affine open versus changed residue target; fixed native syntax versus added analytic operation; conditional return path versus unreduced/global graph; original one-tape versus declared concurrent transition; prescribed smooth-force flow versus piecewise baker.

Current external producer receipts are consumed at zero duplicate research credit. Root supplies genuine binary subdivision, original85 marks and actualF3. Analytic supplies the finite stopping-tail law and Galois graph-domain consumer, full sector/resolvent bound, stationary angular ray, two-residue failure, compactified objective boundary, degree81 nonscalar generator, finite pinching/NPT, Q-process window and separate complex traces. Geometry supplies actualF9 Chow projectors, marked2torsion differences, anF2 norm correspondence, conditional ramified splitting improvements, changed target log-CY/Rees comparisons and the integral swap-idempotent obstruction. Root's new finite-HPL source2609.27799 test73 is retained as a successor watched supplement, not reowned here.

The retrospective substantive effort estimate assigns54 of100 work units to actual paper-to-execution mechanisms. It excludes source reading, packaging, unchanged replay and external producer credit. Ordinary search, the source observer and the trajectory lane all ran. The blind halo was frozen by root before this lane opened. Orthogonal reopening produced the nonspherical actual history map, the next integral syzygy quotient, the exactSL2 prime-to5 endpoint map and a positive-volume source preimage. No new Lean theorem is claimed; retained formal observer kernels are inputs with their original scope.

The strongest next frontiers are the exact global Work2 pivot/secondary comparison after209200/179; actual original95 geometry; original source-section-to-c0 or a different solid completion; fullW3 differential presentation and matching filtration; incomingSL2H3/d2; actual original smooth-force/native comparisons; global connector seam attachment; and the next higher identity on the real concurrent product. None is closed by source proximity, finite sample success, a runtime stop or a changed local example.
