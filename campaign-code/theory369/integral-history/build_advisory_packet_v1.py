from pathlib import Path
import json,hashlib,gzip,collections
O=Path(__file__).resolve().parent
P=json.loads((O/'assigned-parent-view-v1.json').read_text())['parents'];I=json.loads((O/'assigned-operative-incidences-v1.json').read_text());F=json.loads((O/'prospective-retrieval-freeze-v1.json').read_text());SRC=json.loads((O/'source-verification-v1.json').read_text())
def sha(v):return hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def pin(p):
 p=Path(p);return dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def localref(name,pointer=''):
 r=pin(O/name);r['json_pointer']=pointer;return r
Q={r['id']:r for r in F['requests']}
META=json.loads((O/'metadata-retrieval-receipt-v1.json').read_text());CORP=json.loads((O/'corpus-retrieval-receipt-v1.json').read_text())
print('metadata request keys',list(META['requests'][0]),'corpus',list(CORP['requests'][0]))
# Mathematical families are shared proof kernels; they are NOT420 independent discoveries.
K={
'power':dict(proof_sections=[1],receipts=['power-and-actual-jets-receipt-v1.json'],inputs='Changed368 ACTUAL grid3 power map, signed81-cycle lattice, ordinary84-source topcycles; original three-skeleton and fullG kept distinct.',construction='Constructed all-positive m Smith families, reversed cohomology arrow, even coefficient-changing map and actual m2 mapping-cone groups.',falsifier='Even pullback switches sign coefficient to trivial; inserting fourth cubical cells or an endomorphism of one fixed sign complex is rejected.',remaining='A full native executor/marked attachment comparison is not supplied by chain/homology agreement. Additive arrows do not define CP or faithful operator-algebra maps.'),
'bar':dict(proof_sections=[2],receipts=['bar-matching-history-receipt-v1.json'],inputs='Actual fullG=F570×Z3 with complete graph/Koszul degree4 and changed sign character, not Qthree-skeleton.',construction='Built explicit β alternation and recursive universal ZG-linear reverse p using underlyingZ contraction; pβ=id through4, signed d4=+2; proved commuting-torus M0=H2 and B0(G)=0.',falsifier='Finite-group exterior-square theorem rejected for infiniteG; H is underlyingZ-linear, not ZG-linear. FullG signH3 differs from QsignH3.',remaining='No faithful Heisenberg/native folk-polygraph or original cubical-address adapter follows; imported Hopf/cohomological identifications are source-scoped.'),
'lie_matching':dict(proof_sections=[3],receipts=['bar-matching-history-receipt-v1.json'],inputs='Changed368 completed class3 no-section hostile and genuine positive-weight Heisenberg receiver overQ.',construction='Actual completed-free Lie cotriple Rn=G^(n+1)h, linear extraη, σ1/σ2 matching lifts and degrees0..2 relative copy-labelled cylinder with ALL monotone maps including constants.',falsifier='Constants transport endpoint-copy labels; they are not maps of one fixed endpoint-preserving pair. η is linear, not Lie section; class3 u=[x,z] blocks strict augmentation inverse.',remaining='All higher matching, continuous unbounded generator families, integral BCH/group and native folk/polygraph comparison remain missing.'),
'exterior':dict(proof_sections=[6],receipts=['integral-source-controls-receipt-v1.json'],inputs='Changed368 actual integral coefficient/torsion receiver plus source field/LEFT Schreyer hypothesis.',construction='New right exterior E=ΛZ(e1,e2) marked presentation d(u,v)=2e1u+e2v; full kernel5 generators, coker Z⊕Z2, mod2 extra kernel and lost-sign4e12 hostile.',falsifier='Reversing order/sign or transferring field left-module algorithm to integral right receiver erases coefficients. Squares remain augmented even inchar2.',remaining='No full original integral exterior comparison or certified source algorithm correctness/minimization/Singular binding; left/right/opposite conversion must be explicit.'),
'jet':dict(proof_sections=[4,10],receipts=['power-and-actual-jets-receipt-v1.json','generic-full-jet-kernel-receipt-v1.json','fibre-square-full-jet-receipt-v1.json'],inputs='ACTUAL S=P(O_E⊕L) exponential cocycle, entireP1 fibre; newly supplied GLOBAL fibre-square and normalizedtheta overlap.',construction='Computed full V/A/B and all weight5 F1/F2 lower terms, Q=ΩS⊗KS with fibre O(-2)⊕O(-4); squared map pullback diag2w,4w² and local cokernel O/(w)⊕O/(w²).',falsifier='FirstJacobian/topquotient alone loses lowerterms; ramification can kill top while full lower survives. Localcokernel splitting does not assert global splitting.',remaining='Original object-per-dimension/376 argument DAG/native cell adapter, arithmetic descent and categorical/Floer adapter are distinct missing operands.'),
'eml_parity':dict(proof_sections=[11],receipts=['nonlinear-eml-parity-receipt-v1.json'],inputs='Changed368 restricted composition-field and actual nonlinearthirdjet questions; exact sourceM laws with domain/inverse retained.',construction='Actual f=x+x³ has global real inverse h, thirdderivative6 and nonrational algebraicinverse; Msubtractlaws hold but c0/all unaryS terms odd excludes1,exp,x² by induction.',falsifier='Nonlinear jet richness, Mlaw agreement or numerical inverse cannot certify elementarygeneration; rational inverse closure fails by mapdegree3.',remaining='Full generating classification, admitted arithmetic/exp/Log macrochain, branch-aware376 operation DAG and source algorithm remain absent.'),
'history':dict(proof_sections=[5,12,14],receipts=['bar-matching-history-receipt-v1.json','additional-source-native-receipt-v1.json'],inputs='Changed368 full taggedbox/history/prefix obligations and initialized base49 receiver; actualsource finehistory/conditional fibre mechanism.',construction='Enumerated full majoritygraph conditional fibre with differentnextlaws at samecoarsecounts; exact oldposition firstpassage(-4,E)>0 versus(-5,E)=0; fresh nestedMagnusdegree3 X²Y−2XYX+YX²; base49 precision threshold written.',falsifier='Coarse averaging is not representative lumpability/all-tailMarkov; fixedpositive precision or finite Magnusdegree can miss future distinctions; reachability from one initializedmachine is not arbitrary word reachability.',remaining='Full initialized nonuniform tape histories, all floorseam/routing maps, whole376 forcing/observer and full-tail native adapter remain required.'),
'work2':dict(proof_sections=[14],receipts=['additional-source-native-receipt-v1.json'],inputs='Actual changed368 three dense84 globallycertified radii in original324cochains/85periods/rank84.',construction='Proved r(f) is1-Lipschitz on actual cochain quotient, then changed a namedcell by1/100 for allthreeinputs; retained literal correction and exact r0±1/100 families/upper witnesses.',falsifier='Three attainedoptima or continuity bounds do not classify arbitrary84phases. A selected nonuniformfamily is not a sharp wholephase optimizer.',remaining='All retained arbitrary-family constraints/efficient globaloptimizer and degree3 polynomial/native Work2 relift still missing.'),
'filtered':dict(proof_sections=[7],receipts=['integral-source-controls-receipt-v1.json'],inputs='Changed368 fixedprojective Witt/inverse-limit and originalderived filtration request; exact finite sourceminor guards.',construction='Actual perfect nonsplit two-term A=Z3[[x,y]],D=[[x²,3],[0,y³]]: horizontal2,3, vertical Smith3,3⁴ length5; extension class3nonzero and xadic nonstrictdifferential; incoming Z4--2→Z4--2→Z4 targetquotient0.',falsifier='Kernel at source is not targetcokernel; finite minorlength is not geometric Nygaard or tensor/limit commutation. Nonzero partial derivative does not imply strictness.',remaining='Named native filtered DG comparison, finite separated bound/transition maps, actual Ainf geometry/semilinearity and infinite solid tensor-limit bridge remain absent.'),
'field':dict(proof_sections=[7],receipts=['integral-source-controls-receipt-v1.json'],inputs='Changed368 characteristic2 Milnor/Frobenius and original coefficient-changing square.',construction='Actual K=F2(s,t), independent Artin-Schreier u²+u=s,v²+v=t gives separabledegree4 C2² by pole argument; squaredsubfield purelyinseparabledegree4/no deck, prime-to2 Milnor3degree1scale2/degree2scale4.',falsifier='AStranslation character, purelyinseparableFrobenius and topological even-power signchange have different domains and cannot be identified from rank4.',remaining='Actual original field/nativecomparison naturality square, constantfield/sourcefullReeextension imports and crystalline/dlog adapter remain required.'),
'prior':dict(proof_sections=[12],receipts=['additional-source-native-receipt-v1.json'],inputs='Changed368 retained actualJacobian/common event/Fermat lawmarks; genuine S chart and sourcecubeN4.',construction='New exact sourceN4 J=(1-a1²)^3(1-a2²)^2(1-a3²), volume and sameevent |a1|<1/2 differentcoordinate/volumeprobabilities; actual fourreal S chartΦ=(z,e^z w) hasJac exp2x and sameevent1/2 versus1/(expε+1).',falsifier='Uniformcoordinates and uniformvolume are unequal even on the SAME selectedevent; chartchange/finite law cannot supply unmarked commonprior.',remaining='Original Fermat cube-to-carrier map/full eventkernels, normalizedcommonselection and effective observer/native law functor remain distinct.'),
'group_tree':dict(proof_sections=[2,13],receipts=['additional-source-native-receipt-v1.json','bar-matching-history-receipt-v1.json'],inputs='Full originalG and sourceordered-circuit/clique-tree conditions; changedcentralizer/no-section guards retained.',construction='Actual diamond graph full signed3cycles/bothtriangleorientations/allintegerk proof, clique-tree RAAG F2×Z injection into F570×Z3, nontrivial[a,e] retained; combined B0Gzero uses actualcommutingtorus producers.',falsifier='Endpoint abelian telescoping does not imply relift/faithfulHeis. Treepath clique containment and allordered signedcircuits matter; Tietze is not fixed-generatorAC.',remaining='Every fullnative shadowcycle relift, permitted AC moves, nativechain comparison and faithful nilpotent Work2 adapter remain pending.'),
'building':dict(proof_sections=[8],receipts=['twisted-building-coefficient-receipt-v1.json'],inputs='Inherited actual SL3Z index7 rationalflag/building span; sourceextendedapartment central/scaledray constraints.',construction='NEW χnonextendable Hsign from lowerF2²block, transportχprime and inducedrank7 signedZGmodule;1008Schreiercocyclechecks and explicit Hχ−1, Γperfect; retained extendedDcentralsum+1.',falsifier='Old index7span is consumed, notnovel. χdoes not extend to Γrank1; primitivevertices hide centralapartmenttranslation. Arithmeticrank7module is not a coherent stackyfan bundle.',remaining='Fullstacky torus/fan/frame/PLscaledray producer, nativebenchmark propertyT/rigidity and CP map remain absent.'),
'prism':dict(proof_sections=[3,9],receipts=['bar-matching-history-receipt-v1.json','integral-source-controls-receipt-v1.json'],inputs='Changed368 actual whole taggedboxsingular prism and class3/cylinder guard; literal affinecarrier domain.',construction='Wrote actual radialR_t on globalnorm-invariant L× and full signed singularprismPσ with everyfacet; dP+Pd=R1#−R0#; new cotriple matching keeps constants as copylabels.',falsifier='A singularprism or additiveboundary matrix does not define every originalcubical address/attachment, and continuoushomotopy alone is not derivedfolkcomparison.',remaining='Same markedcubical→singular addressmap, everyseam/root endpoint map and native highercategorical resolutions/naturalmate remain required.'),
'category':dict(proof_sections=[3,9],receipts=['bar-matching-history-receipt-v1.json','integral-source-controls-receipt-v1.json'],inputs='Changed368 completedR matching lifts and actualapexcoherence; sourcesderivedcomparison/Conduche/freeface guards.',construction='Constructed actual lowdegree completed resolution as a fresh comparison control and tested finiteCW/freeface/componentrelative guards; source insists on chosenfree polygraph/unique typed factorization and correctderivedmate.',falsifier='Acoherence/apex or linearσlift does not make the originalcategory Conduche/cofibrant/free; constant intervalmaps change labels; equalboundary matrices cannot certifyattachments.',remaining='Actual originalhighercategory map, chosenbasis, identity/unique decomposition lifts on allfaces and derivedfolk cofibrant replacement remain missing.'),
'analytic_separator':dict(proof_sections=[1,2,4,10,12],receipts=['power-and-actual-jets-receipt-v1.json','fibre-square-full-jet-receipt-v1.json','additional-source-native-receipt-v1.json'],inputs='Changed368 fullcontactGamma/tensor/clock/Ricci and new actualS nonlinearjet; new actualfullG chain/topological maps.',construction='Compared actual fulljetvariance and ramification/fullmetric determinants, sameeventJacobians and reversed signedpower arrow against retained analytic domain/branch/moment requirements.',falsifier='Additive chainpower/bar arrows do not make unitalCP maps; topdetJJ does not specify RDICstate, Mellin/FoxH branch or geometricLaplace/Campanato norms; rank/clock moment cannot identify fullhistory.',remaining='Same actualcoefficient/domain/branch/operator/measure normalization and requested analytic native intertwiner; receiver types are preserved, not cast from polynomial or chain agreement.'),
'search':dict(proof_sections=[9],receipts=['metadata-retrieval-receipt-v1.json','corpus-retrieval-receipt-v1.json','integral-source-controls-receipt-v1.json'],inputs='Currentreadonlyindex and all189 prospective parent/facet/sourceaction queries frozen before initialconstructor choice, plus actualnew coefficientchange hostile.',construction='Executed all189 currentmetadata and corpus16771mechanismqueries, preserved fullpools; injected hostile priority100fixed-sign-even candidate and exactguard rejected it whilevalid alternatives stayedreachable atcheckerbudget2.',falsifier='Query/corpus hit, roleagreement/confidence or surveyclassification cannotpromote. Literal facetnames/historical residuals can dominate metadata; corpusquerycontext may swamp actual mathematical operands.',remaining='Full Source/native-action environment and temporal/wholelineage equal-budget learnedholdouts/trainingreadiness remain absent; no learnedgain claimed.'),
'correction':dict(proof_sections=[6],receipts=['integral-source-controls-receipt-v1.json'],inputs='Marked freeintegral receiver coefficient-changing/torsion questions and source existing-integralcoboundary requirement.',construction='NEW d2=(2,-2)^T,d1=(1,1) complex,f=(1/3,-2/3),actual integralδf2,witness(1,0), halfunit corrected(0,-1),sameδ anderror1/3≤1/2normd1.',falsifier='f=(1/2,0) hasintegral-valuedδ1 outsideintegralcoboundaries2Z; correction mustabstain. A finite liftingvolume cannot be inferred from real solvability.',remaining='Originalnative affine/cubical map, actual familyliftingvolume and allregistered integral higher comparisons remain absent.'),
'cell':dict(proof_sections=[9],receipts=['integral-source-controls-receipt-v1.json'],inputs='OpenAI312 elementary-expansion source and changed368 actualQproducer, universalhighermodule/degree4obstruction.',construction='New actualfiniteCW/freeface and endpointcomponent relativechain controls; preserved signedcover one→twoarrow incidencepushforward failure and attachments degree1versus2.',falsifier='Signpreservation/boundary equality/freecover nerve cannot define topologicalattachments or elementarycollapse; componentresolved relativeH1Z differs fromordinaryintervalH1zero.',remaining='Every native attachingmap/freeface collapse and originaladdress projection with universallocalcoefficients still required.'),
}
# Explicit receiver-facet assignment; comparisons below preserve every incidence record.
EXPLICIT={
'actual-contact-algebraic-compact-moment-carrier':'jet',
't361-actual-deck-crossed-carrier-seams':'prism',
't361-algebraic-eml-actual-operations':'eml_parity',
't361-chordless-ordered-central':'group_tree',
't361-coupled-central-polynomial-stokes':'bar',
't361-heis-native-filtered-comparisons':'lie_matching',
't361-heis-original-hseries-pbw':'bar',
't361-noncritical-auxiliary-polynomial-graph-compiler':'eml_parity',
't361-nonkoszul-integral-exterior':'exterior',
't361-nonlinear-zero-eml-and-steinsmooth-hostile':'eml_parity',
't361-source-filtered-localization-strictness':'filtered',
't361-source-halfline-neighbor-inverse':'history',
't361-source-nonlinear-zero-basepoint':'eml_parity',
't361-source-normal-compensated-metric':'analytic_separator',
't361-source-ordered-triangle-relator':'group_tree',
't361-source-quadratic-exterior-integral-segment':'exterior',
't361-source-selection-versus-cell-law':'prior',
't361-source-stack-scaled-central-ray':'building',
't361-source-stein-flat-test':'eml_parity',
't361-source-torsion-derived-cone':'power',
't361-source-transfer-pairing-index':'power',
't361-work2-mixed-common-sink':'work2',
't361-work2-unbalanced-uniform':'work2',
't362-faithful-filtered-heisenberg-forgets-pbw':'bar',
't362-nested-poisson-higher-density-tensor':'jet',
't362-prospective-query-operand-intent-feedback':'search',
't363-actual-exponential-eml-log-primitive':'eml_parity',
't363-halfline-full-neighbor-tail-recorder':'history',
't363-hsi-corrected-prime-grid-separation':'eml_parity',
't363-hsi-real-inverse-value-receiver':'eml_parity',
't363-kummer-affine-collar-section-charges':'prism',
't363-nambu-second-jet-algebraic-eml':'jet',
't363-regular-pbw-fox-filtration-receiver':'bar',
't363-selected-gamma-original-clock-laws':'analytic_separator',
't363-work2-balanced-mismatch-global-radius':'work2',
't364-analytic-germ-operation-congruence':'eml_parity',
't364-fermat-graph-hodge-tensor-compiler':'category',
't364-global-orientation-density-tensor':'jet',
't364-heisenberg-mapping-torus-three-cell':'bar',
't364-joint-intersection-all-S-affine-lift':'prism',
't364-joint-snc-all-conic-affine-lifts':'prism',
't364-native-graph-Heisenberg-higher-receiver':'bar',
't364-ordered-nambu-matrix-hostiles':'jet',
't364-original-clock-dirichlet-gamma-realization':'analytic_separator',
't364-original-selected-measure-Stein-characterization':'analytic_separator',
't364-positive-cut-FoxH-clock-mixture':'analytic_separator',
't364-real-EML-threejet-family':'jet',
't364-recorder-heisenberg-history-collision':'history',
't364-selected-branch-singular-prism-compiler':'prism',
't364-unequal-star-nonuniform-work2-radius':'work2',
't364-unital-HSI-enriched-Fold-boundary':'eml_parity',
't365-Heisenberg-central-killing-comparison-question':'lie_matching',
't365-all-branch-constraint-variance-question':'history',
't365-finite-FoxH-pole-multiplicity-question':'analytic_separator',
't365-free-Magnus-history-question':'history',
't365-full-field-energy-metric-question':'analytic_separator',
't365-full-native-twisted-cohomology-question':'power',
't365-hermitian-discriminant-gluing-question':'prior',
't365-log-analytic-Mellin-effective-evaluator-question':'analytic_separator',
't365-original-cubical-exterior-question':'exterior',
't365-original-cubical-global-prism-projection-question':'prism',
't365-original-native-coefficient-twist-question':'power',
't365-original-selected-total-variation-question':'prior',
't365-prime-to-characteristic-Milnor-observer-question':'field',
't365-real-polynomial-differential-inverse-boundary-question':'eml_parity',
't365-selected-compact-score-question':'prior',
't365-simultaneous-history-prism-question':'history',
't365-smooth-flat-germ-observer-obstruction-question':'eml_parity',
't365-three-star-original-work2-question':'work2',
't366-actual-Fermat-cube-volume-selection':'prior',
't366-actual-derived-P1-cone-Rees-strictness':'filtered',
't366-actual-inseparable-degree4-graded-Milnor':'field',
't366-all84-modular-initial-rays':'work2',
't366-common-selected-Fermat-prior-entropy':'prior',
't366-common-selected-geometric-entropy-adapter':'prior',
't366-effective-actual-literal-Mellin':'analytic_separator',
't366-general-integral-exterior-resolution':'exterior',
't366-initialized-rational-checkpoint-decoder':'history',
't366-literal-general5-seam-reduction':'category',
't366-native-exterior-periodic-Tor81':'power',
't366-positive-dimensional-first-cut-Nygaard':'filtered',
't366-smooth-dense-germ-operation-observer':'eml_parity',
't366-whole-unequal18-three-star-radius':'work2',
't366-wrap2-mod3-finite-index-sign':'power',
't367-Fermat-rank1-quantile-common-selection':'prior',
't367-Milnor-graded-Frobenius-crystalline-contrast':'field',
't367-actual-ambient7-shuffle-filler':'category',
't367-central-Laurent-derived-nonformality':'power',
't367-central-torus-index2-span':'power',
't367-constructed-force-work-coercivity':'analytic_separator',
't367-dense84-exact-upper-gap-witnesses':'work2',
't367-faithful-receiver-ring-return-and-equivariant-normalization':'bar',
't367-full95-integral-truncated-Milnor-adapter':'field',
't367-full95-mod2-rational-dlog-Cartier-receiver':'field',
't367-full95-punctured-torus-three-skeleton-pinch-hypothesis':'bar',
't367-general5-pole-phase-kernel-chain':'category',
't367-history-family-visibility-to-useful-action':'search',
't367-initialized-base49-reachability':'history',
't367-integral-unit-sign-derived-Tor':'power',
't367-inverse-enriched-xpowerx-polynomial-fibre':'eml_parity',
't367-mixed32-global-modular-optima':'work2',
't367-native-history-receiver-composition':'history',
't367-native-nygaard-receiver-composition':'filtered',
't367-projective-all-finite-higher-Nygaard':'filtered',
't367-residual-history-and-contract-display-binding':'search',
't367-supplied-smooth-effective-operations-undecidable-equality':'eml_parity',
't367-verifier-work-reuse-and-resource-bounded-search':'search',
't367-weighted-PDE-adjoint-source-hostile':'analytic_separator',
't368-Gamma-L2-allorder-difference-domain':'analytic_separator',
't368-Q-pinch-four-extension-obstruction':'bar',
't368-actual-topological-power-boundary-matrix':'power',
't368-affine-period-local-Hamiltonian-moment-graph':'jet',
't368-characteristic-two-Milnor-Frobenius-nonnaturality':'field',
't368-compatible-prefix-no-universal-negative-event-certificate':'history',
't368-contact-Ricci-exact-spectral-trajectory':'analytic_separator',
't368-contact-nilmanifold-central-loop-connection-adapter':'bar',
't368-contact-nilmanifold-exact-Gamma-fulltensor-heat-adapter':'analytic_separator',
't368-dense84-three-exact-global-radii':'work2',
't368-enriched-Q-universal-higher-module':'bar',
't368-fixed-projective-Witt-coefficient-limit':'filtered',
't368-free-enriched-Heis-centralizer-hostile':'lie_matching',
't368-general5-apex6-choice-coherence':'category',
't368-general7-apex8-choice-coherence':'category',
't368-later-Nielsen-marked-connection-fullmetric-Gamma-intertwiner':'jet',
't368-later-actual-ruled-surface-nonlinear-third-jet-quotient':'jet',
't368-later-completed-Heisenberg-class3-augmentation-section-obstruction':'lie_matching',
't368-literal-refined-cover-integral-transfer':'power',
't368-marked-clock-history-moments':'history',
't368-naive-Q-power-naturality-obstruction':'power',
't368-original-sign-derived-coefficient-comparison':'power',
't368-power-parity-sign-local-system-variance':'power',
't368-rank-six-Fermat-law-tensor-with-fibres':'prior',
't368-restricted-EML-composition-field-boundary':'eml_parity',
't368-surprise-character-power-square-derived-simple-probe':'power',
't368-surprise-enriched-Q-character-polygraphic-resolution-separation':'bar',
't368-surprise-original-Gamma-Campanato-geometric-regularity-separator':'analytic_separator',
't368-whole-tagged-box-singular-prism':'prism',
}
assert set(EXPLICIT)=={x['facet_id']for x in I},(set(EXPLICIT)-{x['facet_id']for x in I},{x['facet_id']for x in I}-set(EXPLICIT))
# Every broad parent has its own literal primary completion test and newly tested operands.
PD={
'work2-original-nonuniform-radius':('work2','Three changed actual324cochain families have r0±1/100 certificate; arbitrary84-phase sharp radius and efficient globaloptimizer remain required.'),
'compiler-general-higher-fillers':('bar','Explicit fullGdegree4 p/β supplies a genuine comparison and +2signedboundary; originalfolk higherreceiver and every markedseam still require a nativecomparison.'),
'exterior-schreyer-general-transfer':('exterior','New integral2-coefficient rightmodule fullkernel/coker/mod2Tor hostile tests sourceSchreyer transfer; nativeintegral comparison and left↔right conversion still required.'),
'376-eml-affine-jet':('eml_parity','Actual nonlinear inverse/parity control and fullSjet kernel are new; supplied376 state-affine operation DAG and all native derivatives/branches remain missing.'),
'376-poly-whole-box-map':('cell','Endpointcomponent relativeH1 and fullsingular/cotriple copies test everyconstant face variance; original boxvertex projection/orderedattachment map is still required.'),
'376-object-retained-transition':('jet','FullactualSweight5jet/Q and ramification/cokernel are computed, plus new oldpositionfuture-law control; actual376 object transition retaining statuses/arity is missing.'),
'376-fold-full-tail-history':('history','Actual fullfinitegraph fibre law plus nestedMagnusdegree3 and all-tailprecision bound advances history distinction; initializedwhole376 tailinverse and admissiblehistory witnesses still required.'),
'376-compiler-swept-prism':('prism','Actual completedLie σ1/σ2 and wholeliteral radial singularprism are provided; markedoriginalcubical→singular address map and derivedfolk mate are missing.'),
't356-true-recorder':('history','New exactconditionalhistory fibre/future-law and stoppedtag49→56 domainaudit preserve native forcing/uniformseam deficits; one initializedrecorder observer with all histories is required.'),
't356-affine-native-chain':('correction','New actualmarked2coefficientchain integralcorrection and exactabstention control supplied; actualnative affine map plus original liftingvolume and integralfilling family missing.'),
't356-source-filtration':('filtered','New nonsplitAxy complex/maximalminors and incomingimage exactcontrol distinguish sourcecokernel and nonstrictfiltration; namednativefilteredcomplex and all transition/derivedlimit comparison missing.'),
't356-source-affine-preimage':('prism','Fullglobalnorm radialprism has actual domain and everyfacet; finitechain/orderedCW tests reject inferring originalaffine preimage/addresses from homology.'),
'hsi-polynomial-fibre-fold':('eml_parity','New algebraicinverse nonrationality and parity invariant tests extraoperationclosure; sourcepositiveexponential polynomialmarker/actualatom DAG not certified by this differentprimitive.'),
'ordered-circuit-work2-relift':('group_tree','NEWactualdiamond signedcircuits allk and bothorientations realized in F2×Z⊂fullG; alloriginalnativecircuit addresses/Work2chain map remain absent.'),
'group-tree-path-presentation':('group_tree','Actualdiamond clique-tree fullnonabelianRAAG construction and orientedrelifts supplied; generalnativepath certificates/Tietze↔AC legalmove expansion remain separate.'),
'eml-generator-laws':('eml_parity','New oddnonlinear globallyinvertiblef with thirdderivative6 satisfies allM laws yetstructuraloddterms block1/exp; generatingclassification/macrochain still not supplied.'),
'openai312-elementary-expansion':('cell','Actual finitefreeface/relativecomponent guards and changed fullGdegree4 boundary obstruct cover-to-attachment shortcut; actualoriginal312nativeattaching maps missing.'),
'poly-work2-polynomial-extension':('lie_matching','ACTUALweight-completedfreeLie resolution lowdegrees, σ1/σ2 and allmonotonevariablecopy-label homotopy supplied; full/integral/nativeextension and strictinverse remain unproved.'),
'recorder-simultaneous-routing':('history','Sameattainable fullgraph event/fibre gives exactconditional averaging and representative-lumpability failure; everyinitializednativebox/routing seam/currentfine law must still be supplied.'),
'compiler-general-five-fillers':('category','New actualRdegree0..2 construction tests whether apex6coherence can upgrade to resolution; nofolk/polygraph addressmap/Conduche identity and uniquecomposition lifts on originalfivefaces supplied.'),
'compiler-general-seven-fillers':('category','Sourceunique-factorization guard inspected against actualnewσ2matching map; linearresolution/apex8H8 do not provide freeoriginalpolygraph/allsevenfaces comparison.'),
'poly-log-metric-cell-adapter':('prism','Actualglobalradialnorm singularhomotopy and normalizedtheta/fullmetric jet changes retain affineperiod/cocycle markings; originalnativeintegral logarithm cellmap with everylooplift missing.'),
'eml-generator-completeness-invariant':('eml_parity','NEW nontrivial oddf=x+x³ obstruction strengthens identity-only candidate: inverseexists, jetsrich, alltermsodd/closed0 nevertheless. Fullclassification and actualadmittedsignature remain separate.'),
'dispatch-recorder-native-compiler-adapter':('history','New stoppedtagmin49→56 includes marker/digit0Horner/nonzero-domain audit and fullfibre futurelaw; exactrho/state floorseams and initialized376transition map not supplied.'),
'recorder-native-chain-forcing-observer':('history','NestedMagnusdegree3 and new fullgraph conditionalfuturelaw preserve forcing/fullhistory obligations; actualphysicalPDE forcing/nativechain observer must be supplied independently.'),
'discrete-lie-boundary-building':('building','NEWnonextendableHsign/transport and rank7signedmodule on actualSL3index7 rationalflag span; fullstackyfan/frame and nativepropertyT/rigidity producer still required.'),
'prismatic-filtered-native-receiver':('filtered','NEWnonsplitfiniteAxy perfectcomplex has2/3branchlengths andvertical5 plusnonstrictxfiltration; actualAinfgeometric/Nygaard/semilinear/solidinfinite receiver not inferred.'),
't356-source-inseparable':('field','NEWactualF2(s,t)separabledegree4AS compositum versuspurelyinseparabledegree4squarefield andMilnor3weights distinguishes exactvariance; originalnativefield square/constants still required.'),
't356-source-cube-prior':('prior','NEWsourceN4polynomialvolume and SAMEevent prior distinction plusactualSfourrealchart fullJacobian; originalFermatcube map/commonselection still not supplied.'),
'search-prospective-cross-lineage':('search','All189fresh queries preserved; concrete coefficient-changing hostile rankreject keeps alternatives at equalbudget2; nativeSourceconstructor environment and temporal/lineage holdouts still missing.'),
}
assert set(PD)=={x['commitment_id']for x in P}
# Exact pair contexts are pinned, never replaced by the shared mathematical-family description.
facetrows=[]
for fid in sorted(EXPLICIT):
 family=EXPLICIT[fid];q=Q['facet.'+fid]
 facetrows.append(dict(facet_id=fid,mathematical_family=family,exact_query=q,full_current_interpretation_ref=dict(manifest=pin(O/'assigned-parent-view-v1.json'),json_pointer=q['context_pointer'],canonical_sha256=q['full_context_sha256'],full_record_preserved=True),question=q['query'],new_supplied_input=K[family]['inputs'],proposal=K[family]['construction'],probe_receipts=[localref(z)for z in K[family]['receipts']],receiver_local_falsifier=K[family]['falsifier'],feedback=K[family]['remaining'],broader_question_closed=False,original_facet_replaced=False))
FR={x['facet_id']:x for x in facetrows};parentrows=[]
for n,p in enumerate(P):
 pid=p['commitment_id'];fam,feedback=PD[pid]
 sourceactions=[r for r in SRC['source_actions']if r['parent']==pid]
 parentrows.append(dict(commitment_id=pid,question=p['question'],original_completion_test=p['completion_test'],full_inherited_parent_ref=dict(manifest=pin(O/'assigned-parent-view-v1.json'),json_pointer=f'/parents/{n}',canonical_sha256=sha(p),full_record_preserved=True),query=Q['parent.'+pid],mathematical_family=fam,new_supplied_input=K[fam]['inputs'],proposal=K[fam]['construction'],probe_receipts=[localref(z)for z in K[fam]['receipts']],receiver_local_feedback=feedback,all_current_facets=sorted(x['facet_id']for x in I if x['commitment_id']==pid),accepted_source_action_count=len(sourceactions),broader_parent_closed=False))
PR={x['commitment_id']:x for x in parentrows};pairrows=[]
for n,inc in enumerate(I):
 pid=inc['commitment_id'];fid=inc['facet_id'];fam=EXPLICIT[fid]
 pairrows.append(dict(commitment_id=pid,facet_id=fid,authority='advisory-receiver-local-construction-or-exact-guard-investigation',automatic_promotions=0,exact_operative_incidence_ref=dict(manifest=pin(O/'assigned-operative-incidences-v1.json'),json_pointer=f'/{n}',canonical_sha256=sha(inc),full_record_preserved=True),full_receiver_guard_remaining_operand_unchanged=True,facet_question=FR[fid]['question'],parent_question=PR[pid]['question'],parent_completion_test=PR[pid]['original_completion_test'],source_before_initial_constructor=dict(prospective_freeze=localref('prospective-retrieval-freeze-v1.json'),actual_query_ids=['parent.'+pid,'facet.'+fid]),new_supplied_input=K[fam]['inputs'],selected_prospective_probe=K[fam]['construction'],probe_receipts=[localref(z)for z in K[fam]['receipts']],specific_attached_facet_guard_test=K[fam]['falsifier'],receiver_local_feedback=PD[pid][1],facet_specific_remaining_operands=K[fam]['remaining'],parent_mathematical_family=PD[pid][0],facet_mathematical_family=fam,broad_completion_passed=False,local_subtest_only=True,automatic_facet_or_source_promotion=False))
# Accepted source actions get independent exact context-preserving pass records.
SR=[]
for a in SRC['source_actions']:
 pid=a['parent'];fam=PD[pid][0];ff=PD[pid][1]
 # Use operative newly executed source-specific construction where it differs from broad parent family.
 if pid=='376-object-retained-transition':fam='history';ff='New exactsource(-4,E)futureacceptance r>0 versus(-5,E)zero is status-sensitive despiteidenticalclippedscore; actual376distinguishedobject/transition observer stillrequired; fullSjets do notsupplythat map.'
 if pid=='hsi-polynomial-fibre-fold':ff='Actualnonrationalcubicinverse and parity test show enrichedinverse/signature closure needs proof. They do notreplay or certify the sourceHSIquotient onits own positiveatom family; fullpolynomialmarker andargumentDAG remain required.'
 if pid=='openai312-elementary-expansion':fam='cell'
 if pid=='poly-work2-polynomial-extension':fam='lie_matching'
 SR.append(dict(parent=pid,full_original_source_action_ref=a['original_source_action_ref'],full_original_action_context_ref=dict(manifest=pin(O/'assigned-parent-view-v1.json'),json_pointer=a['full_context_pointer'],full_record_preserved=True),source_anchors=a['source_anchors'],source_guards=a['source_guards'],receiver_specific_guard=a['receiver_specific_guard'],new_source_investigation=K[fam]['inputs'],actual_new_prospective_action=K[fam]['construction'],probe_receipts=[localref(z)for z in K[fam]['receipts']],feedback=ff,source_hypotheses_retained=True,source_imports_independently_certified=False,source_action_remains_pending=True,existing_parent_only=True,automatic_promotions=0))
for name,rows,sc in [('facet-investigations-v1.json',facetrows,'Theory369IntegralHistoryFacetInvestigations-v1'),('parent-feedback-v1.json',parentrows,'Theory369IntegralHistoryParentFeedback-v1'),('pair-coverage-v1.json',pairrows,'Theory369IntegralHistoryActualPairCoverage-v1'),('source-action-feedback-v1.json',SR,'Theory369IntegralHistoryAcceptedSourceActionFeedback-v1')]:
 (O/name).write_text(json.dumps(dict(schema=sc,baseline='7db0dad2',automatic_promotions=0,record_count=len(rows),records=rows),ensure_ascii=False,sort_keys=True,indent=2)+'\n')
R=dict(schema='Theory369IntegralHistoryAdvisory-v1',baseline='7db0dad2',automatic_promotions=0,status='BOUNDED_ADVISORY_COMPLETE_ROOT_ADJUDICATION_REQUIRED',mathematical_families=K,proof=pin(O/'advisory-proof-v2.md'),source_verification=pin(O/'source-verification-v1.json'),parents=30,unique_facets=137,actual_parent_facet_pairs=420,accepted_source_actions=22,broad_parents_closed=0,full_Source_calls=0,native_constructor_calls=0,formal_kernel_claims=0,authority='Written receiver-local derivations plus selected independent exact computations; source assertions/imports remain source-scoped, native adapters remain distinct.',coverage=[pin(O/x)for x in ['facet-investigations-v1.json','parent-feedback-v1.json','pair-coverage-v1.json','source-action-feedback-v1.json']],preferred_checks=['check_power_and_jets_v3.py','check_bar_matching_history_v1.py','check_integral_source_controls_v1.py','check_twisted_building_v1.py','check_generic_jet_kernel_v1.py','check_fibre_square_jet_v1.py','check_additional_source_native_v1.py','check_eml_parity_v1.py'],retained_failures=['retrieve-corpus-failed-v1.py: blankJSONL input fixed by explicitskip, failedattemptpreserved','check_power_and_jets_v1.py: unavailablekronecker_product correctedtotensor_product','check_power_and_jets_v2.py: omitted3kappa²v1⁴v2 exactjetterm detectedandcorrected inpreferredv3'],source_theorems_automatically_promoted=0,new_original_native_ports=0,trajectories_one_mathematical_family_per_kernel=True,trajectory_no_training_or_learned_gain_claim=True)
(O/'advisory-v1.json').write_text(json.dumps(R,ensure_ascii=False,sort_keys=True,indent=2)+'\n');print('PASS produced bounded advisory',len(pairrows),'pairs',len(facetrows),'facets',len(SR),'sourceactions')
