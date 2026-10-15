FAMILIES={}
def add(k,receiver,statement,guards,remaining,next_test,evidence,sources=(),effort=0,source_effort=0):
 FAMILIES[k]=dict(receiver=receiver,statement=statement,guards=guards,remaining=remaining,next_test=next_test,evidence=evidence,sources=list(sources),effort=effort,source_effort=source_effort)
add('work2','Original 85 by 324 weighted phase problem, original integer sectors and secondary Euclidean objective.',
 'Adjoining the actual 202-negative wall gives an exact globally optimal branch through s=0.3336883164477567. All81 integer sectors have primary supports and all80 secondary competitors have strict gaps. The next transverse collision is20-positive;111-positive is identically saturated and is not a new wall.',
 'Fixed original weights and retained85 phase equations. Exact rational active-set KKT and complete finite-sector bounds decide; floating approximations only label endpoints.',
 'Full84-dimensional phase fan, new20-positive branch and changed primary-weight optimization remain.',
 'Adjoin20-positive at the saved rational wall; check the exact all-sector continuation and another independent phase direction.',
 ['work2-next-dual-v1.json'],effort=11)
add('inverse','Same original Work2 phase at s=1/4, changed specified secondary current energies.',
 'The two chosen axis-resistance metrics r=(1,1,1,1) and(1,4,1,4) now have new exact constrained324-current minimizers, strict improvement over the old optimizer, and80 positive unconstrained competitor gaps. They preserve the original primary radius and all85 equations. The inverse seam metric is diag(r)/9; the chosen tau=i or2i complex structure is explicit.',
 'Secondary energy changed; original weighted l-infinity primary objective did not. Original unspecified complex marking is not identified by choosing tau. Under a chosen flat tangent metricG, the H1 L2 Gram is sqrt(detG)G^{-1}, so period and cochain variances must be retained.',
 'Original marked E period, actual cochain/deRham/residue80 and175 inverse links,134 comparison, nonaxis conductances and full algebraic cycle map remain.',
 'Supply an actual period/cycle map and compare its pullback cup and Hodge Gram against the selected inverse metric; separately change the primary weights if requested.',
 ['work2-inverse-optimizer-v1.json','compact-derham-cup-v1.json'],['2609.18351v1-graph-bidomain'],effort=12,source_effort=8)
add('bidomain','Actual81-vertex cubical graph with explicitly changed proportional intracellular and extracellular networks.',
 'For Li=Le with axis conductances(1,1/4,1,1/4), the exact bidomain operator isB=Li/2 and has an all-time Markov semigroup. Its matrix-unit Lindblad extension onM81 preserves normalized trace and the classical diagonal; A->A tensor I2 gives a unital trace-preserving M162 comparison. At tau=8log2 the channel and Choi positivity have exact rational certificates.',
 'Both networks were deliberately changed. The original noncommutingB remains a distinct receiver with its positive off-diagonal obstruction. Uniform trace is not the requested unequal40/41 PF state. The mathematical clock is named and is not an initialized physical clock.',
 'Actual retained-label PF-state and physical-clock intertwiner; an original-B positive cone/dilation if desired; full-domain cable and source-action maps remain.',
 'Test an explicit state-preserving map to the actual PF receiver; reject identity labels using uniqueness of the uniform stationary state. Preserve the original-B sample receiver as a separate input.',
 ['proportional-bidomain-v1.json'],['2609.18351v1-graph-bidomain'],effort=12,source_effort=12)
add('heisenberg','Original integral Heisenberg bar cochains with inherited alpha,y,theta and explicitdeltaC=theta².',
 'Every cup power theta^n for n>=2 has explicit primitiveC cup theta^(n-2). The first higher coherence O8=C cup theta+theta cup C is closed but is nonzero on a saved integer8-tuple. Thus setting the next correction tozero fails. Exact changed arity evaluations support the universal Leibniz derivation.',
 'The universal identity is a written integral proof; finite tuples are controls. VanishingH8 follows from the3-dimensional K(H,1), but it supplies neither a named7-cochain nor a quantitative filling norm.',
 'ExplicitD withdeltaD=O8, cellular-to-bar transport, prescribed F3/F3d, K/H2,84marks,175 inverse links and all16 sign characters remain. The160 historically completed forward caps remain completed.',
 'ConstructD with a specified cellular contraction and test the actual geometric F3/F3d and sign conventions before extending any higher diagonal.',
 ['heisenberg-higher-v1.json'],['2610.02987'],effort=10,source_effort=3)
add('bogomolov','OriginalH3(Z), and explicitly changed productsH3(Z) timesZ^r.',
 'The source class2 commutator quotient givesB0=0 integrally for everyH3(Z) timesZ^r: every wedge basis vector except e0 wedge e1 is commuting and forms a saturated basis ofker beta. Exact r=0..4 matrices check the construction. This obstruction vanishes while the actual higher diagonal cocycleO8 is nonzero as a cochain.',
 'Products with extra central factors are explicit changed receivers, not automatically the originalE² or a prescribed geometric inverse. B0 and higher cochain coherence are different invariants.',
 'Changed nontrivial central couplings and an actual geometric commutator comparison remain.',
 'Insert a genuinely coupled integral commutator matrix from an actual producer, compute the commuting decomposable lattice and saturation, and compare it with the named geometric maps.',
 ['bogomolov-surprise-v1.json'],['2609.23871v1'],effort=5,source_effort=5)
add('q8','Original22-generator31-relator amalgamK(N1), actualQ8 section and120 outer words.',
 'All64 pair tracks are extended over all22 original edges. The1408 residual words have exact products of6096 conjugated original relator disks;968 residuals freely vanish and440 require disks. Certificates check equality in the free group, beyond the matrix membership filter.',
 'These are genuine edge homotopies in the original presentation. Asphericity gives existence of face extensions, but no explicit unaugmented face operator or periodic total differential is claimed.',
 'All64 by31 face sphere fillings, group-ring face homotopies, projection/sign conventions, row0 correction for doubled degree6 classes and totalH6 remain.',
 'Use the saved edge disks to build the actual face2-spheres and their unaugmented fillings; insert the resulting homotopy in the periodic total complex and compute the doubled classes.',
 ['q8-pair-edge-disks-v1.json.gz'],effort=18)
add('signed','Actual LEFT signed polynomial complex after the fourth Moore repair at internaldegree9.',
 'An explicit integral unit-square basis above degree9 removes the old basis bottleneck while retaining all original lower cycles. Exact matrices, integer kernels and Smith presentations giveH4=H5=H6=0 in both internaldegrees16 and17. Matrix-stage and basis checkpoints are saved. The wrong+2 attachment failsd².',
 'Integer saturation is checked; source PBW/LiftTree hypotheses over a field do not prove integral exactness. The calculation concerns precisely the two saved strands and homologicaldegrees4,5,6.',
 'Higher internal degrees, a uniform termination/acyclicity argument, minimality and the actual geometric cup/comparison maps remain.',
 'Exploit the explicit basis to seek a uniform contracting pattern or compute the next newly justified strand, retaining Moore signs and an integral saturation certificate.',
 ['signed-higher-strands-v1.json.gz','signed-degree16-matrix-checkpoint-v1.json.gz','signed-degree17-matrix-checkpoint-v1.json.gz'],['2609.37610'],effort=19,source_effort=9)
add('physical','Original densityr=1+x>0, force(0,r-1), initialized endpoint and clock obligations.',
 'The complete time-dependent quadratic-y curl system is explicit. OnA(t)!=0, itsy² coefficient forcesb=-1/2+B1r^(3/2)+Bminus r^((17-sqrt313)/8)+Bplus r^((17+sqrt313)/8)+(2Aprime/(13A))r². New exact nonstationaryA=0 solutions haveu=(0,-r²/4+r+sum eta_N P_N), where finite even polynomial heat modes satisfyrP_t-(rP_r)_r=0. Modes2..12 are checked.',
 'The nonzeroA remainingy1/y0 equations are unsolved. All explicit new modes have horizontal velocityzero and no verticaly dependence; they cannot meet arbitrary initialized endpoint jets. An arbitrary time-only shift fails unless constant.',
 'General nonzeroA/time-dependent existence, all12 initialized endpoint maps, boundaries, source-history law and one physical clock remain.',
 'Solve the remaining coupled coefficient equations or supply a named endpoint pair and check its exact jets and timing against the polynomial modes.',
 ['physical-time-dependent-v1.json'],effort=11)
add('boundary','ActualH=L2(P²(Q2),mu),7 depth1 cylinders inside the28 depth2 refinement.',
 'The noncompact diagonal has an exact28 by7 isometric image, but its retained7-dimensional compressionG has positive defectI-G*G ofrank3 and normalizedtrace(G*G)=4/7. A compact shear remains a permutation unitary. Thus this named finite compression loses the full noncompact action and unitality.',
 'Ambient quasi-regular action remains unitary. Finite cylinder compression is not an invariant subrepresentation; counting orbits remain null in the diffuse measure. No blanket exclusion of another receiver map follows.',
 'Original depth6 building markings, namedM6/M81 PF-state transport, actual orbit/counting comparison, source action and clock remain.',
 'Test a proposed retained corner against both compact and noncompact operators and its actual state; retain the positive defect instead of declaring the compression a representation.',
 ['projective-compression-v1.json'],effort=10)
add('as3','Actual smooth properF3 curvev³-v=y⁴-y², with the original affine/infinity Cech lifts.',
 'A common deck-stable refinement gives the full six-dimensional deRham actionsA,B,AB=BA, the nondegenerate alternating cup matrix, and actual mod3 Frobenius and Verschiebung ofrank3 withFV=VF=0 anda=2. Exact affine mod9 Hensel lifts exist; naive characteristic3 deck formulas have nonzero mod9 defects.',
 'Source polar injectivity assumes characteristiczero and fails on d(t^-3)=0 overF3. The implementation retains Cech functions and gauges rather than importing that theorem. V is the cup adjoint of actualF modulo3. Affine mod9 formulas are not global deck actions or integral cohomology matrices.',
 'Stable integralZ3 basis, global crystallineF,V, gluing at infinity, order3 integral deck lifts and quotient pullpush remain; the rejected modeled crystal stays rejected.',
 'Glue the explicit affine Frobenius with a pole-chart lift and project onto a saturated integral Cech/deRham basis; check cup and original quotient markings.',
 ['as3-full-derham-v1.json','as3-mod9-lift-v1.json'],['2609.30236v1'],effort=21,source_effort=18)
add('witt','ActualW4 initial deRham-Witt mapF3[e]/e10 ->F3[d]/d27,e->d³, on the nine named positive forms.',
 'The polynomial Witt weight decomposition and quotient differentialWitt ideal give the actual nine-image subgroupC9³ plusC3^6. Source subgroup isC27 plusC9² plusC3^6; the kernel isC3 generated by9dV[e]. Eight target weights are below1 and unaffected by nilpotent relations; at weight1 the only minimal relation is27d[d]=0.',
 'This is a source-dependent written initial-Witt quotient argument plus exact finite order checks, not a computer proof of the universal quotient theorem. Nine weights are independent but notF,V,R stable. W1 kills every displayed image through its factor3.',
 'F,V,R-closed span and cone, seven negative cotangent classes, base dt, filteredPD/Nygaard, original integralAS3 comparison and solid inverse limits remain.',
 'Construct the operator-closed graded initial-Witt presentation withdt and negative cotangent terms, then compute its actual filtered cone before solidification.',
 ['witt-low-weights-v1.json','witt-source-pin-v1.json'],['hesselholt-drw-notes'],effort=14,source_effort=14)
add('octic','OriginalA7 chartqt=z8, specialslice8C and legal unrestricted coordinate perturbationqprime=q,zprime=z+a q.',
 'All8 resolved charts admit explicit lifts of the legal overlap, with exact q,z,t identities and additive triple composition. On the q-end chartuprime=u+a. The original length8 marked thickeningu8=0 therefore transports to(uprime-a)^8=0; equality of Cartan classes and length does not keep its marked position fixed.',
 'For higher charts the formula is onH=1+a u^(i-1)v^i nonzero. This legal overlap is a necessary original marking test, not the full unrestricted global24-column atlas.',
 'Actual unrestricted ambient overlaps and all24 named global pullback columns remain; identity on every column fails the q-end marked-thickening test.',
 'Supply each global column and its ambient overlap; pull back the marked ideal using the saved chart formulas and solve the full24-column comparison.',
 ['octic-resolved-overlap-v1.json'],['2609.18454'],effort=9,source_effort=0)
FAMILIES['work2']['statement']+=' A new box in three independent phase directions, with third direction the originalA column5 and halfwidth1/10000 at(t0,1/4,0), has eight exact vertexKKT certificates,81 complete sectors and80 positive concave secondary gaps.'
FAMILIES['work2']['evidence'].append('work2-threephase-v1.json')
FAMILIES['work2']['effort']+=4
