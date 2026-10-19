import json,re,hashlib,collections
from pathlib import Path
base=Path('literature/october-2026-wave46-scout'); out=base/'integral-group'
inv=[json.loads(l) for l in (base/'inventory-v1.jsonl').read_text().splitlines()]; by={r['arxiv_id']:r for r in inv}
shard=[json.loads(l) for l in (base/'screen-shard-1.jsonl').read_text().splitlines()]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
routes={
'geometry-hodge':r'Hodge|Tate conjecture|Calabi|K3|theta|Picard|Lefschetz|Abel|Jacobian|Segre|deformation|Cremona|Fermat|syzyg|cycle class|polariz|elliptic|algebraic.*cycl',
'integral-higher-group':r'cochain|homotop|operad|Postnikov|PBW|integral.*homolog|lattice|A.?infty|A_3|formality|groupoid|Gysin|Bockstein|Lie|braid|Nielsen|automata|Clifford|loop|Cayley|equivariant|Kummerian|2-group',
'condensed-perfectoid':r'perfectoid|prismat|solid|Frobenius|derived|Tor\b|completion|inverse limit|local homology|Mittag|flat module',
'analysis-information':r'entropy|Fisher|conditional expectation|quantum|Lindblad|trace|Cuntz|von Neumann|KMS|relative.entropy|spectral|Schr|Volterra|fractional|memory|Gamma|special function|Hahn|stochastic|McKean',
'optimization-metric':r'optim|stationary|stress|Wasserstein|Finsler|metric|curvature|Hessian|Jacobian|gradient|convex|active.set|quadratic program',
'search-policy':r'learning|neural|reinforcement|residual|algorithm|formaliz|Lean|computer.assist|certificate|decision|automata|language|semiring|Thue.Morse'}
# Candidate means a reason to ask an adapter question, never acceptance.
curated=set('2610.22156 2610.19161 2610.13939 2610.21272 2610.21065 2610.20801 2610.20466 2610.12748 2610.10230 2610.08655 2610.08290 2610.07543 2610.06884 2610.20478 2610.10206 2610.22162 2610.22074 2610.12255 2610.07017 2610.20300 2610.12296 2610.22078 2610.20183 2610.12675 2610.09833 2610.21593 2610.14044 2610.10561 2610.10078 2610.16938 2610.11497 2610.07528 2610.20915 2610.20329 2610.08857 2610.08581 2610.10365 2610.11390 2610.10072 2610.09475 2610.21981 2610.19653 2610.06531 2610.08016 2610.06987'.split())
screens=[]
for r in shard:
 s=r['title']+' '+r['abstract']; tags={k:re.findall(v,s,re.I)[:7] for k,v in routes.items()}; tags={k:v for k,v in tags.items() if v}
 missing=not r['title'].strip() or not r['abstract'].strip() or bool(re.fullmatch(r'\\(?:mytitle|papertitle|thesistitle)',r['title'].strip())) or '\\input{abstract}' in r['abstract']
 status='missing-metadata' if missing else 'candidate' if r['arxiv_id'] in curated else 'context' if tags else 'no-obvious-match'
 screens.append({'arxiv_id':r['arxiv_id'],'index':r['index'],'status':status,'title':r['title'],'routes':tags,'screening_method':'systematic title-and-abstract lexical pass across six project-line families; curated candidate triage; not a semantic exclusion','title_abstract_sha256':hashlib.sha256(s.encode()).hexdigest(),'reason':('Missing or macro-only metadata requires root repair; no exclusion.' if missing else 'Concrete mechanism vocabulary deserves receiver-specific follow-up.' if status=='candidate' else 'Related domain context; no exact adapter established.' if status=='context' else 'No obvious project-line interface in this bounded title/abstract pass; reopen on changed producer or receiver.'),'permanent_rejection':False,'automatic_promotions':0})
(out/'screening.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in screens))
leads=[]
def add(id,locs,mechanism,guards,receiver,question,test,falsifier,missing,overlap,priority='recommended'):
 r=by[id]; refs=[]
 for fname,a,b,label in locs:
  p=next(p for p in r['tex_files'] if Path(p).name==fname); ls=Path(p).read_text().splitlines()
  refs.append({'path':p,'line_start':a,'line_end':b,'locator':label,'file_sha256':sha(p),'selected_passage_sha256':hashlib.sha256('\n'.join(ls[a-1:b]).encode()).hexdigest()})
 leads.append({'arxiv_id':id,'title':r['title'],'status':'source-scoped-advisory-question','recommendation':priority,'mechanism':mechanism,'exact_source_passages':refs,'hypotheses_and_guards':guards,'receiver_parent_binding':receiver,'persistent_question':question,'first_concrete_future_test':test,'cheapest_falsifier':falsifier,'missing_interface':missing,'independent_overlap_assessment':overlap,'execution_readiness':'future receiver audit/pilot only; no adapter executed','authority':'targeted statement-and-proof-mechanism reading; source claims not independently proved','source_archive':r.get('source_archive'),'version':r['version'],'automatic_promotions':0})
add('2610.13803',[('Right-homotopies-short.tex',475,565,'Definition model; thm:R; prop:comparison'),('Right-homotopies-short.tex',790,870,'cor:sim-right; thm:MSS; cor:equiv')],
'Abstract interval comparison transports an A-infinity morphism to a compatible map of two interval models; comparison of Seidel and monochromatically constant operadic homotopies.',
['Commutative coefficient ring for prop:comparison; genuine interval axioms must be supplied.','Polynomial interval K[t,dt] requires Q subset K (thm:R509); homotopy-equivalence with operadic version likewise rational.','Unfiltered comparison; field hypotheses enter path-object category discussion.'],
['original-poly','categorical-kahler','t433-integral-gysin all-arity map F1,F2; review-analytic-integral/review-v1.md13-15'],
'Can integral abstract interval comparisons organize overlap homotopies for the actual sparse Gysin map without changing the fixed Hodge section?',
'Write the two actual overlap chain maps and a Z-linear cellular interval satisfying the source axioms; solve the arity2 homotopy equation retaining Beta correction.',
'An integral contraction requiring division, or overlap maps failing module/filtration compatibility, prevents this transfer.',
'Filtered logarithmic sheaf model, actual overlap maps and higher descent coherence.','Possible method-level overlap with existing all-arity Gysin work; source compares homotopies rather than constructs that map.')
add('2610.07769',[('Semifree_final.tex',175,310,'mthm1 and proof overview'),('Semifree_final.tex',1890,1955,'coretheorem1,coretheorem2,theorembc'),('Semifree_final.tex',2170,2200,'cortorfiber')],
'Brown twisted tensor construction refined to strict differential graded comodules, then dualized to cochain modules; finite-type nilpotent monodromy gives semifree resolution and fiber base change.',
['Arbitrary field coefficients in principal application; not a Z-integral comparison.','Serre fibration over path-connected based space; finite-type fiber homology for tensor identification; degreewise nilpotence for semifreeness.','Degreewise dual model exists without finite type but cannot silently replace completed products by tensor products.'],
['original-poly module-linear chain comparison','object-per-dimension actual transitions','categorical-kahler global cochain comparison'],
'Is there an actual receiver fibration whose Brown twisting model supplies module-linear chain lifts after scalar extension, and what obstructs integral descent?',
'Identify E→B and monodromy for one seam receiver; calculate the twisting differential over F3 and Q and compare the Beta correction and basepoint fiber.',
'Non-nilpotent monodromy or infinite-type dualization mismatch rejects the semifree specialization; disagreement across coefficients blocks integral inference.',
'Actual fibration and integral contraction/duality preserving both graded linking factors.','Structural overlap with module-linear cochain program, no literal theorem match to existing integral Gysin all-arity claim.')
add('2610.11390',[('An_formality_number_fields_Gereon_20261008.tex',475,575,'thm:compatible-defining-systems_intro; intro-weak; intro-main'),('An_formality_number_fields_Gereon_20261008.tex',3659,3725,'prop:killing-lemma'),('An_formality_number_fields_Gereon_20261008.tex',3885,3925,'thm:numberfield-nonformal')],
'Compatible finite embedding solutions characterize genuine A_n formality; fresh ramification kills extendability of any selected finite A3 solution despite solvability of each stage.',
['Profinite G with H^i(G,Fp)=0 for i≥3 in characterization.','Number field, odd p, mu_p not contained K for nonformality; weak A3 requires additional local cyclotomic hypothesis at p=3.','Finite solvability and compatible inverse-system solvability are distinct.'],
['condensed-perfectoid finite Frobenius/Tor transitions','original-poly higher A-infinity compatibility','object-per-dimension universal transition problem'],
'Can a receiver-specific compatibility obstruction be encoded as extension failure of finite solution sets rather than mistaken for finite-stage failure?',
'For the existing finite Frobenius/Tor tower, export solution spaces and transition maps before taking inverse limits; seek the first non-surjective restriction or a pro-zero obstruction.',
'The receiver is not Galois cochains with the source cohomological-dimension hypotheses, so the number-field theorem cannot be asserted for it.',
'A functor from receiver coherence equations to finite embedding problems; otherwise only a hostile comparison pattern.','Strong conceptual overlap with in-house finite-to-infinite warnings; no proof of independent discovery of same theorem or literal receiver overlap.')
add('2610.20466',[('RH_arxiv.tex',275,330,'thm:katz; lem:categorical_nakayama'),('RH_arxiv.tex',730,755,'prop:Gamma_mod_ff'),('RH_arxiv.tex',1146,1185,'thm:qdR_crys_Gamma_mod'),('RH_arxiv.tex',1261,1280,'thm:fgu_etale_desc')],
'Derived p-complete categorical Nakayama plus framed log q-de Rham evaluation: finitely generated unit Laurent crystals are equivalent to derived semilinear Gamma modules; strict etale descent globalizes qualified data.',
['Categorical Nakayama: derived p-complete idempotent-complete Perf(Zp)-linear stable categories and compatible exact functors, reduction mod p equivalence.','Framed log affine over W(k)[zeta_p], genuine prismatic Laurent crystal, unit Frobenius, continuous semilinear Gamma action.','General RH is contravariant and constructible p-Kummer stratified; Tor-boundedness is retained.','Not a Nygaard filtration comparison and not supplied by determinant identities.'],
['condensed-perfectoid actual finite Frobenius/Tor complex','categorical-kahler filtered/log comparison (different coefficients)'],
'Can the finite Frobenius tower be realized in a derived p-complete categorical family with compatible Gamma descent, permitting a genuine mod-p-to-integral comparison?',
'At p=3, identify a framed log affine and prism matching receiver matrices; construct the unit Frobenius and continuous Gamma action, then compute reduction and transition functors.',
'Nonunit Frobenius, missing derived completeness, incompatible transitions or absent log geometry invalidates the source comparison.',
'Geometric crystal realization, compatible categorical functor and filtrations; existing pro-zero Tor must remain visible.','Closest source-level interface to the condensed benchmark, but native composition is not ready.')
add('2610.12296',[('MAIN.tex',175,230,'Introduction strict vs strong'),('MAIN.tex',1217,1259,'thm:inv-lim-gpd-structure; thm:inv-lie-groupoid'),('MAIN.tex',1520,1605,'prop:source-fiber-homotopy; cor:ssc-limit; cor:source-fiber-ML')],
'Strict inverse-system charts give actual Lie groupoid limits commuting with Lie; source-simply-connectedness has a separate lim1 pi2 obstruction.',
['Compatible strict atlases, split-compatible source submersions and continuity of multiplication/inversion; levelwise integration alone is insufficient.','Source-fiber topological inverse-limit homeomorphism and locally trivial connecting bundles for lim1 sequence.','Real locally convex/Bastiani calculus, not a solid or perfectoid theorem; strong means correct inverse-limit topology.'],
['discrete-lie globalization/action-groupoid','object-per-dimension transitions','Fold higher-history inverse-limit question'],
'Can the native finite categorical/group data be placed into a strict geometric action-groupoid system with controlled stabilizers and limit topology?',
'Write source/target maps and compatible local charts for two consecutive receiver stages; compare strong topology and compute induced pi2 restrictions.',
'Failure of compatible charts or the source-fiber homeomorphism blocks globalization even when each finite groupoid exists.',
'Actual Lie structures/action realization; no L2/spectral or Cartan-defect comparison supplied.','Method-level overlap with existing globalization warnings; no literal in-house theorem equality.')
add('2610.22082',[('introduction.tex',1,170,'matching-main; cyclepoweraction; cyclepowerneighbors'),('oddmatching.tex',1,125,'lem:om-normalization; thm:om-exponent'),('framework.tex',1,72,'prop:orbittrace; prop:lowrank')],
'Explicit integral cycle embeddings distinguish saturation from equivariant-section defects; divided-power/Pfaffian cycles attain 2-power denominators, and signed chain maps retain dihedral action.',
['Matching-complex theorem applies to K_(2k+1) top homology and specified normalized Bouc map.','Circulant scalar-lift minima depend on actual quotient map, not just ambient rational representation.','Fixed-point/Tate gluing requires free homology concentrated in one degree; ordinary homotopy periods need not be equivariant.'],
['original-poly index81 and graded linking','C49 integral98 marking/Work2 action','object-per-dimension higher/cyclic construction'],
'Can the actual integral receiver action and specified quotient be audited by scalar-lift/Smith data rather than rational character agreement?',
'Use actual action matrices and quotient q, solve qa=d Id with equivariance over Z; distinguish saturation index from section minimum without substituting the paper complex.',
'Identical rational traces with distinct integral gluing, or quotient-specific lift minima differing, falsify a character-only adapter.',
'Explicit chain map from actual receiver to one of the source cycle presentations; no generic transfer from matching to Gysin lattices.','Substantive shared arithmetic phenomenon, not exact same receiver; possible independent overlap limited to denominator/splitting methods.')
add('2610.21953',[('mainresults.tex',1,43,'Main-results Postnikov pullback and integration theorems')],
'Rational minimal L-infinity Postnikov layers are pullbacks of universal dg-Lie fibrations; integration preserves the corresponding homotopy pullback and gives filtered CE-to-group cohomology transformation.',
['Q coefficients, nonnegative minimal L-infinity algebra, completeness for integration.','Minimal replacement may lose naturality; local-coefficient CE-to-group map is explicitly not known to be an isomorphism in general.','Main-results paragraph has n+1/n+2 index discrepancy; use body definitions before coding.'],
['object-per-dimension Postnikov','original-poly coefficient Bockstein vs true attaching invariant','discrete-lie higher integration'],
'Can an actual rational receiver L-infinity algebra supply the missing attaching/Postnikov maps while exposing integral torsion lost under rationalization?',
'Extract first actual higher bracket and module action; compare its CE cocycle to a chain-level attaching map, reconciling the source indexing first.',
'Coefficient Bockstein with zero cohomology class or missing attaching data cannot be relabeled a Postnikov invariant.',
'Actual L-infinity receiver and integral/cyclic lifts; source only gives a rational construction.','Possible rational model for an in-house pending parent, not a solution to integral index/carry guards.')
add('2610.09945',[('CW_App.tex',238,329,'thmm:cwapp; corm:rect; thmm:preshemb')],
'Cellularize higher homotopies while keeping object spaces, then strictify using monadic two-sided bar realization.',
['Unital nonsymmetric colored operad in sets, topological homotopy algebra with every object a CW complex.','Finite CW diagram refinement requires finite composition setting; no general finite model promised.','No integral pairing, cyclic orientation or prescribed source-marking compatibility follows automatically.'],
['object-per-dimension coherent transitions','original-poly higher operad','Fold paired-history composition'],
'Can a pre-existing coherent receiver diagram be cellularized without losing prescribed action or pairing data?',
'Present two adjacent dimensions and their transition homotopies as a WP algebra and test a cellular horn filler against the original chain marking.',
'No WP algebra or noncellular object invalidates the starting input; cyclic/pairing mismatch rejects intended adapter.',
'Actual coherent diagram; CW replacement cannot manufacture missing homotopies.','Method-level overlap, with clear input burden rather than object construction.')
add('2610.12839',[('dca_intro.tex',20,125,'thm:delta intro; lambda intro; Bin intro; deriving-plethories-intro; extending-monad-intro')],
'Derived plethory comparison reconciles simplicial-cosimplicial, monadic, and Frobenius/Adams-operation definitions of derived delta/lambda/binomial/Boolean structures.',
['Commutative derived rings with specified extra monadic structure; associative A-infinity data alone is insufficient.','Flat plethory and technical right-extension/coskeletal-totalization conditions; unipotent essential-image characterization assumes regular base.','Equivalences preserve forgetful underlying derived ring, not arbitrary receiver filtrations or pairings.'],
['original-poly integral cochains','object-per-dimension integral homotopy models','condensed-perfectoid Frobenius enhancement'],
'Is a coherent derived binomial or lambda structure available on the actual cochain receiver, and does comparison preserve the required marked operations?',
'Check divided powers/Adams compatibility on the actual cochains before selecting one of the equivalent models; test carry-sensitive operations integrally.',
'A rational-only operation or absent commutative derived refinement cannot be promoted by a category equivalence.',
'Actual extra monad action and marked filtration/pairing compatibility.','Potential integral-model overlap; generic terminology alone does not identify the sparse associative Gysin map.')
add('2610.13877',[('arxiv_v1.tex',270,290,'intro-existence and inconsistent inf'),('arxiv_v1.tex',1200,1260,'general-existence; pval-def uses sup')],
'Moy-Prasad depth above 1/(p−1) yields saturated p-valuations and concrete Lazard Lie structures over Zp/Fp[epsilon].',
['p>2; connected reductive group over finite K/Qp; weakly induced maximal torus.','Restrict to G_(x,1/(p−1)+); arbitrary full pro-p Iwahori is not covered.','Intro line276 inf conflicts with body1245 sup; exact body definition resolves local transcription discrepancy.'],
['discrete-lie native group/building globalization','integral group graded comparison'],
'Can an actual receiver admit a reductive p-adic realization whose filtration enters the saturated range and preserves its coefficient/action data?',
'Attempt a rank-one receiver realization and compare actual subgroup depths using body sup definition; compute associated graded brackets.',
'Depth ≤1/(p−1), p=2, missing reductive realization or weakly induced torus blocks this theorem.',
'Actual native group-to-p-adic/building functor, Cartan-defect and L2 comparison.','Source provides a genuine group/Lie bridge under substantial hypotheses, no ready bridge from finite matrices.')
add('2610.19434',[('SymRibLemmaArxiv.tex',245,320,'thm:ourmain; thm:examples; empty GSp graph warning')],
'Bruhat-Tits building and primitive symplectic lattice constraints govern extension graphs; full GL connectivity can coexist with empty symplectic extension graph.',
['Odd residue characteristic; irreducible symplectic representation with G-stable primitive lattice and absolutely irreducible residual factors.','Residual multiplicity free; an element with distinct residual eigenvalues; duality involution has no fixed factors for main theorem.','Conclusion only disjoint union of at most d/2 strongly connected components, not global strong connectivity.'],
['discrete-lie building realization','original-poly polarization-compatible integral action','C49 lattice/Work2 action'],
'Can polarization-compatible lattice moves on the actual receiver be encoded by a symplectic extension graph, and do they remain connected?',
'Test stable primitive lattice and residual self-duality decomposition at one odd prime; compute allowed lattice edges rather than unconstrained GL edges.',
'A self-dual residual factor or lost primitivity invalidates source connectivity conclusion; connected GL graph is no substitute.',
'Actual irreducible p-adic symplectic representation and receiver-to-building map.','Specific hostile control for preserving polarizations; not a general finite-group globalization theorem.')
add('2610.07195',[('Quasi_P_BV.tex',1060,1100,'contracting operator h and exactness'),('Quasi_P_BV.tex',1154,1205,'higher Jacobiator Proposition; recursion'),('Quasi_P_BV.tex',1255,1308,'Main Theorem mu_hbar and Lie-infinity corollary')],
'An explicit contraction recursively solves higher Jacobiator obstructions for a quasi-Poisson G-manifold, yielding a formal homotopy Poisson/BV-infinity structure on its CE dg manifold.',
['Lie algebra with invariant nondegenerate scalar product and actual quasi-Poisson action.','Over real/super geometric setting; recursion divides by 2(2n+3), so no integral all-arity result.','Formal hbar series; convergence, cyclic pairing and geometric receiver maps are separate.'],
['object-per-dimension higher structures','categorical-kahler response/pairing','discrete-lie action realization'],
'Can an actual receiver quasi-Poisson defect be represented by the universal Cartan Jacobiator and corrected recursively without losing its intended pairing?',
'Write actual Lie action, invariant form and bivector; check [pi,pi] against the Cartan trivector, then compute first higher correction and its denominator.',
'No Lie action or failed quasi-Poisson identity rejects the source; denominators forbid direct integral transport.',
'Actual action/bivector and comparison to Gysin/cyclic pairing; rational/formal construction only.','Higher-obstruction-solving method resembles in-house higher structures but proves a different geometric structure.')
add('2610.20801',[('nilpotent_deformations.tex',400,505,'ultrasolid definition; nilpotent FMP; tangent equivalence'),('nilpotent_deformations.tex',550,575,'adic completeness theorem')],
'Nilpotent moduli over non-Artinian bases require ultrasolid tangent objects; bounded nilpotent surjections decompose into layers controlled by partition Lie algebroids, with adic completeness under explicit boundedness.',
['Nilpotent FMP preserves pi0-surjective pullbacks and kappa-filtered colimits; tangent lives in ultrasolid modules.','Ultrasolid is not automatically Clausen-Scholze solid over arbitrary fields; compact projective product description cited only Q or Fp for solid.','Completeness theorem: eventually coconnective fiber and nilpotent pi0 kernel.'],
['condensed-perfectoid infinite solid bridge','object-per-dimension filtered transitions','Hodge deformation tangent comparison'],
'Can the intended receiver deformation functor meet nilpotent-FMP conditions and carry its topology, rather than replacing an infinite tangent object by finite matrices?',
'Define the receiver functor on a square-zero extension k⊕V with V bounded but infinite dimensional, then verify pullback and accessibility axioms.',
'Failure of nilpotence/boundedness or unsupported ultrasolid-to-solid identification blocks the bridge.',
'Actual deformation functor and tangent map, then comparison to the specific geometric solid/Nygaard receiver.','Strong topical interface to pending infinite bridge; no literal perfectoid or integral-Gysin realization.')
add('2610.21065',[('RH_Robba.tex',2967,3005,'thm:decompletion'),('RH_Robba.tex',4296,4345,'thm:RH correspondence'),('RH_Robba.tex',4865,4883,'thm:prismatic RH'),('RH_Robba.tex',5486,5510,'prop:technique proposition')],
'Small semilinear representations decomplete to period-ring connections; Frobenius-compatible prismatic lifts preserve cohomology; a uniformly bounded Banach-complex comparison controls tensor/cohomology exchange.',
['Liftable semistable formal scheme and actual v-site period sheaves; small/overconvergent representations.','Closed interval I⊂(1/(p−1),p), quantitative smallness thresholds; decompletion theorem uses lambda>p^(1/(p−1)).','Frobenius comparison requires a prismatic lifting and compatible interval restrictions.','Banach-complex proposition requires uniformly bounded complexes, continuous maps and finite-dimensional colimit cohomology; not arbitrary inverse-limit exchange.'],
['condensed-perfectoid geometric comparison','categorical-kahler connection/cochain comparison'],
'Can actual finite Frobenius data be lifted to small period-ring representations with controlled radii and a compatible prismatic connection?',
'For p=3 and one formal chart, exhibit the representation norm and permitted interval, then compare Frobenius and connection on an actual marked module.',
'No smallness bound/prismatic lift or failure of finite-dimensional cohomology prevents invoking decompletion/comparison.',
'Geometric period ring and actual representation; no direct map from finite determinant data.','Complementary to2610.20466: analytic smallness versus unit-crystal framework, not interchangeable source theorem.')
add('2610.06531',[('sstress_arxiv.tex',97,145,'thm:main; cor:landscape'),('sstress_arxiv.tex',257,290,'lem:stresspsd'),('sstress_arxiv.tex',360,451,'rowdirection; propagation'),('sstress_arxiv.tex',503,540,'Formal statement and verification')],
'For complete exact uniformly weighted squared-distance stress, one extra embedding dimension removes all positive-residual second-order stationary points; proof propagates zero curvature through full Hessian.',
['Unrestricted real coordinates, exact all-pairs Euclidean distances from dimension ell, candidate k>ell.','Full Hessian PSD, not just coordinate Hessians; no noisy/incomplete/weighted/constrained extension.','Lean ancillary proof is a source-reported verification claim; this scout did not kernel-check it.'],
['metric/Jacobian/Cayley-Menger actual chain interface','Work2 optimization (guarded comparison only)'],
'Can an actual metric subproblem be expressed as complete squared-distance stress in one extra dimension, with receiver marks transported through the exact zero-residual result?',
'Check Euclidean centered Gram rank of the actual distance matrix and all-pair equal weights before comparing one small receiver stress Hessian.',
'Curved S7×R metric, missing pairs, nonuniform Work2 weights or sector constraints violate hypotheses; never use this theorem as the Work2 next-wall proof.',
'Actual Euclidean distance realization and map back to original period/Floer/state receiver.','Concrete optimization/metric method overlap, but different objective from 85-period324-coordinate Work2; no novelty conclusion.')
add('2610.21981',[('draft.tex',87,107,'topological equivalence and Aut(G)-braid action'),('draft.tex',145,177,'Methods and pair split'),('draft.tex',289,315,'group-order holdout'),('draft.tex',383,405,'Discussion leakage, invariance and no new theorem')],
'Twin neural architecture compares generating vectors; exact Sage orbit computations produce labels and order holdout examines limited extrapolation.',
['Classifier predicts topological equivalence modulo Aut(G) and orientation-preserving homeomorphism, coarser than fixed based/original ribbon marking.','Pair-disjoint ordinary splits do not establish whole-lineage or temporal independence; order holdout still shares group elements as source393 admits.','Cross-group easy negatives improve aggregate discrimination; source405 explicitly does not enforce orbit invariance; source401 extracts no theorem.'],
['C49 six inner Nielsen choices and original98 ribbon marking','Atlas Trajectory Synthesis verifier-constrained ranking'],
'Can typed braid/Nielsen moves be ranked usefully on actual C49 choices under exact orbit and integral-marking verification, with whole-lineage holdouts?',
'Freeze six candidate tuple classes and exact allowed marking-preserving moves; compare symbolic search with a ranking proposal under equal exact-checker budget and hostile Aut(G)-merged pairs.',
'A confidently merged pair differing in required based marking or high accuracy driven by cross-group negatives rejects success on the actual task.',
'Exact receiver action masks, witness-producing search, whole-lineage/temporal holdouts and useful partial-construction metrics.','Specific overlap in generating-vector problem; learned binary prediction supplies neither based-cover selection nor original98 marking.')
add('2610.19653',[('Calabi_metric_on_k-Hessian_potentials.tex',160,189,'thm:introduction-main'),('Calabi_metric_on_k-Hessian_potentials.tex',526,581,'prop:Tk-bijection; linearization; prop:dTk-isomorphism')],
'Complex k-Hessian density map is bijective modulo constants; its linearization pulls Fisher-Rao geometry back to potentials and square-root density gives a positive L2 sphere model.',
['Compact connected Kahler manifold, smooth k-admissible potentials, k between1 and complex dimension; strictly positive densities of fixed mass.','Weak Riemannian metric; quotient by constants, elliptic linearization, actual Hessian solvability.','Full density Fisher geometry does not identify finite81 score readout or curved S7×R direction/log-radius carrier.'],
['metric/Jacobian/Cayley-Menger chain interface','categorical-kahler metric realization','Gamma/Fisher finite-readout comparison'],
'Is an actual receiver family a k-Hessian potential family, allowing its Jacobian to be compared to Fisher density geometry while preserving normalization?',
'Write the actual density and its derivative; test D(T_k)u=F_phi Delta_phi^(k)u and the mass-zero tangent condition before metric comparison.',
'Missing compact Kahler carrier, nonpositive density, unquotiented constant direction or finite-readout Fisher loss blocks an isometry claim.',
'Actual potential-to-density map and original period/state marking, distinct from a formal finite Gram matrix.','Concrete potential/density/Jacobian method overlap; no literal match to original receiver shown.')
pins=[]
for x in leads:
 for r in x['exact_source_passages']:
  pins.append({'arxiv_id':x['arxiv_id'],**r,'read_scope':'selected theorem/hypotheses and nearby proof mechanism, not whole-paper verification'})
(out/'source-read-pins.json').write_text(json.dumps({'schema':'Wave46SelectedSourceReadPins-v1','archive_version_uncertainty':'All inventory versions are unversioned retrieval snapshots; archived content digests identify bytes, not verified arXiv v-number.','reads':pins},indent=2)+'\n')
report={'schema':'Wave46IntegralGroupPreCampaignScout-v1','authority':'advisory reconnaissance only','automatic_promotions':0,'campaign_opened':False,'corpus_modified':False,'mathematical_execution':False,'coverage':{'inventory_rows_searched':len(inv),'shard_rows_screened':len(screens),'screening_counts':dict(collections.Counter(r['status'] for r in screens)),'targeted_source_papers':len(leads),'screening_limit':'All440 shard title/abstract records passed six-family lexical scan and curated title triage. This is not semantic deep reading of all440 abstracts. Missing metadata remains with root.','deep_read_limit':'17 targeted source-mechanism reads; selected statements, hypotheses, proof architecture, not full independent proof checking or full corpus read.','search_family_patterns':routes},'baseline_pins':[{ 'path':p,'sha256':sha(p)} for p in ['AGENTS.md','corpus-observatory.md','theory428-433-batch-synthesis-v1.md','next-campaign-after-theory433-v1.md',str(base/'blind-frontier.json'),str(base/'inventory-v1.jsonl'),str(base/'screen-shard-1.jsonl')]],'leads':leads,'retained_context_questions':[{'arxiv_id':r['arxiv_id'],'title':r['title'],'routes':r['routes'],'question':'Does this title/abstract mechanism supply an actual missing receiver map or a hostile guard after exact-source verification?','authority':'screening-only candidate; source read pending'} for r in screens if r['status']=='candidate' and r['arxiv_id'] not in {x['arxiv_id'] for x in leads}], 'negative_search_bounds':[{'line':'Work2','finding':'No direct parametric lexicographic QP active-set continuation theorem identified in the1321-row title/abstract inventory search. Stress optimization is distinct.','reopen':'Changed inventory, broader terminology or receiver reformulation.'},{'line':'original-poly integral linking','finding':'No paper read supplies both actual graded linking factors, marked shifted-dual geometry and module-linear integral chain lifts.','reopen':'Actual chain realization or matching coefficient/variance theorem.'},{'line':'benchmarks','finding':'No benchmark gate closes; p-adic, ultrasolid and groupoid interfaces require actual receiver realizations.','reopen':'Typed producer establishing geometric/continuous action/derived-complete realization.'}]}
(out/'findings.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
md=['# Integral/group wave46 reconnaissance','', 'Advisory pre-campaign packet; automatic_promotions=0. No receiver mathematics executed, campaign opened, corpus mutation or commit.','',f'Coverage: {len(screens)}/440 shard records processed across all project families; {len(inv)} inventory records searched;17 targeted source-mechanism reads. The screen combines systematic full title/abstract lexical processing and curated title triage, not deep semantic reading of every abstract. All source versions remain unversioned retrieval snapshots pinned by archive and TeX digests.','', 'Strongest mechanisms: integral abstract A-infinity interval comparison (not integral polynomial intervals); true finite-solution versus compatible-limit separation; derived-p-complete categorical Nakayama and prismatic unit-crystal descent; strict Lie-groupoid inverse limits with independent lim1 obstruction; explicit integral saturation versus equivariant-section arithmetic.','']
for x in leads:
 md += [f"## {x['arxiv_id']} — {x['title']}",'',x['mechanism'],'',f"Question: {x['persistent_question']}",'',f"Receiver: {'; '.join(x['receiver_parent_binding'])}.",'',f"First future test: {x['first_concrete_future_test']}",'',f"Falsifier: {x['cheapest_falsifier']}",'',f"Missing: {x['missing_interface']}",'',f"Overlap: {x['independent_overlap_assessment']}",'', 'Guards: '+' '.join(x['hypotheses_and_guards']),'', 'Source: '+'; '.join(f"{Path(r['path']).name}:{r['line_start']}–{r['line_end']} ({r['locator']})" for r in x['exact_source_passages'])+'.','']
md += ['All remaining candidate questions survive in findings.json. No direct Work2 wall-continuation source was identified; none of these papers supplies the full integral linking, filtered global Gysin, native discrete-Lie, or solid/Nygaard bridge. Source-local issues retained:2610.13877 intro inf/body sup,2610.21953 main-results n+1/n+2 indexing. Source Lean claims were read but not independently kernel-checked.','']
(out/'findings.md').write_text('\n'.join(md))
print(json.dumps(report['coverage'],indent=2));print('artifacts written',out)
