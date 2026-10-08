"""Read-only continuity analysis; writes advisory packets in this directory only."""
from pathlib import Path
from hashlib import sha256
import json
import sys
import importlib.util
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT))
spec=importlib.util.spec_from_file_location('t359_scope_commitment_audit',ROOT/'apoly/research_commitments.py')
commitment_api=importlib.util.module_from_spec(spec)
spec.loader.exec_module(commitment_api)
project=commitment_api.project
validate_scope=commitment_api.validate_scope
OUT=Path(__file__).resolve().parent
SCOPE='campaign-code/theory359/execution-scope-v2.json'
SUCCESSOR='planning/after-theory358/scope-v3.json'
SOURCE='campaign-code/theory359/corpus/advisory-by-question.json'
REGISTRATION='campaign-code/theory359/corpus/original-registration-audit.json'
LEDGER='discovery-frontier/commitments-v1.jsonl'
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 b=(ROOT/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':sha256(b).hexdigest()}
def unique(xs):
 result=[];seen=set()
 for x in xs:
  key=json.dumps(x,sort_keys=True)
  if key not in seen: result.append(x);seen.add(key)
 return result
scope=read(SCOPE); previous=read(SUCCESSOR); source=read(SOURCE); registrations=read(REGISTRATION)
scope_snapshot='campaign-code/theory359/review/scope/opening-scope-reviewed-snapshot.json'
(ROOT/scope_snapshot).write_bytes((ROOT/SCOPE).read_bytes())
raw=(ROOT/LEDGER).read_bytes(); events=[json.loads(x) for x in raw.splitlines()]
opening={cid:item for cid,item in validate_scope(events,scope,raw).items() if item["status"]!="closed"}
assert len(opening)==63
by_source={x['commitment_id']:x for x in source['rows']}
by_registration={x['commitment_id']:x for x in registrations['all63_original_registrations']}
by_previous={x['commitment_id']:x for x in previous['questions']}
assert set(by_source)==set(by_registration)==set(by_previous)==set(opening)
next_actions={
'hodge-cubic329-producer-growth':'Construct an extension-valued characteristic-zero plane or another actual surface on the literal cubic329, compute its marked pairings and trace, and test independence from Qh²+Q[S]. Use the Hermitian full-plane/descent construction only as a changed-characteristic comparison with an explicit missing specialization/lifting map.',
'hodge-cubic329-target-membership':'Supply one rational Betti vector on the literal cubic329 with an independent Hodge certificate and its complete pairing/square data; test membership in the existing producer span before choosing a missing-cycle construction. Keep the Clifford/KS target and octic receiver separately marked.',
'compiler-global-retained-choice':'Build the original-s semistable specialization of the retained s=t² family, with integral marked cycles, both retained resolutions and deck/two-path comparison. Use the new local moment and Hermitian norm examples to test choice-sensitive diagrams; preserve reducible-boundary, nonflat-quotient and central-multiplicity hostiles.',
'object-variety-law-adapter':'Attach one actual original-poly/EML law to a named geometric carrier with its inverse branch, elliptic derivative/sheet, arity, grading, full metric and normalized state/domain maps. Use the direct cube chart and nonzero graded Milnor observer as separate comparison inputs; test a determinant-equal but energy-distinct law and the finite-Thorin-observer ambiguity.',
'work2-original-nonuniform-radius':'Move beyond the solved aligned single-star cone to a genuine two-star or mixed-sign phase class. Construct full f,h0,J0 with every integral/attachment constraint, optimize the actual objective and produce an exact dual obstruction; retain the all85-period checks and the broader rank84/all-degree polynomial obligations.',
'compiler-general-higher-fillers':'Choose a genuinely general ruling/ambient prescribed boundary and an actual higher comparison into the standing receiver. Compare all one-/two-endpoint attaching maps, coefficients, orientations and seam/norm controls; the new Work2 four-cell realization and local moment graph remain separate bounded inputs.',
'gamma-relative-optimal-entropy':'Extend the native density receiver to genuinely complex noncommuting Gram blocks and rank-deficient support-log domains, then optimize the relative/complete entropy ratio within the retained sharp bounds. Distinguish finite-ancilla companions, the new compact Gamma trace theorem and any infinite/diffuse amplification.',
'gamma-native-finite-ancilla':'Implement a complex support-log native interface with exact Hermitian, positivity, support and normalized trace checks, retaining E⊗identity and an entangled control. Test mismatched support and rank deficiency before using it for the optimal constant or diffuse amplification.',
'rdic-normalized-diffuse-gamma':'Transport the actual SNC closed Dirichlet form and Gamma Markov semigroup into the intended normalized RDIC carrier via explicit algebra/state/domain maps. Retain integral/period marks, ordered transport composition and noncommutation; test normalized volume versus Hilbert trace at u=3 and reject a Hilbert unitary as a unital algebra/trace map.',
'ricci-spectral-rdic-bridge':'Construct the geometric convergence witness and actual complex/metric/period map into one named normalized RDIC receiver, preserving the zero mode and fixed trace/domain. Compare the new compact metric/Gamma inequalities only after these maps, and retain cycle-dependent Ricci integral thresholds and the source product model.',
'foxh-positive-heat-producer':'Use the actual original clock negative-moment strip 0<Re(s)<u/2 to derive the inner Mellin function of one positive-a kernel, with principal branch, zero/gap and Bochner guards. Determine whether an actual Gamma quotient and justified inversion exist; test both strip endpoints and retain finite Thorin enclosures as distinct inputs.',
'exterior-schreyer-general-transfer':'Transport the new monic integral chosen Work2 module resolution through a concrete additional higher comparison, retaining its Laurent ring, based words and anticommutation signs. Compare one declared-field exterior segment with integral descent/localization and a coefficient-two hostile; a Koszul instance does not establish general integral Schreyer transfer.',
'retained-splitting-parallel-transfer':'Transport the complete complement/choice fibre through an actual integral cycle comparison, using both the rank24 torus index3^10 obstruction and the new Hermitian fixed/anti index2^11 example. Preserve the nonintegral half-norm pairing obstruction, norm-index2 degree condition and all parallel maps instead of selecting one rational projector.',
'hodge-kuga-satake-tensor':'Use the actual primitive boundary elliptic cycles and Eisenstein CM marking as source data, then supply rational surface/divisor maps, a normalized algebraic correspondence and the precise Clifford embedding, inverse polarization, cup-product and variance map to the specified KS tensor. The rank44 period family and nonzero CM periods are inputs, not the missing correspondence.',
'categorical-moment-floer-adapter':'Extend the actual exact local moment correspondence and integral small-graph Morse ranks to a genuine categorical/Floer receiver with disks/Novikov operations, Spin/gradation/orientations, units and closed cyclic trimodule element. Extend the momentum-only weak-Poisson cover to the required closed ambient carrier and provide every continuation/higher-homotopy support map before testing the same-carrier response.',
'discrete-lie-boundary-building':'Construct one named local-field lattice/building or boundary map with explicit finite-index subgroup correspondence, both multiplier conventions, probability trace and fixed-label recovery. Test representative dependence and action extension; neither the finite C2 example nor the new Work2 kernel resolution supplies this geometry.',
'prismatic-filtered-native-receiver':'Supply an actual prism and q-de Rham/filtered complex with semilinear φ(ξ), Nygaard maps and retained derived kernel/cokernel cohomology. Compare one noninjective wall and the new finite Hermitian Gram thickness only through an explicit map; preserve the separate infinite-tower/solid tensor obligation.',
'376-eml-affine-jet':'Use the literal source recorder table to compute values, Jacobian and Hessian on every admitted prefix with state/tag/tail and inverse-neighbour data. Test floor-seam and off-initialized inputs, then construct the original marked/global floor adapter or a declared universal table; retain smooth-versus-analytic domains.',
'376-rdic-smooth-core':'Supply the intended weighted/diffuse trace and domain map together with the original chain/meridian/orientation functor and universal processor/observer. Compare semantic work N with actual physical clock 6N≤T_N≤2N²+8N and ordered transport/Gamma/local-viscosity composition; do not infer entropy transfer from simulation or compact Hilbert trace.',
'376-poly-whole-box-map':'Construct a literal marked integral map from all admitted recorder boxes into the original poly/affine receiver, including each floor face, side face, meridian and orientation. Verify its complete signed boundary and retained choice comparison; initialized-equivalent source variants cannot be identified on arbitrary tapes.',
'376-object-retained-transition':'Construct a retained object-law map for the literal state/alphabet/transition table and compare two variants on the same uninitialized tape. Preserve state/history/arity and every inverse-neighbour guard, and distinguish the new degree1/degree2 field observer from a transition-law identification.',
'376-fold-full-tail-history':'Construct and invert a transition on a genuinely arbitrary admitted infinite tail with shrinking precision, retaining every state/tag/head/history and neighbour guard. Compare source variants and produce an explicit tail collision against any finite-history quotient; initialized finite tables remain partial.',
'376-compiler-swept-prism':'Triangulate one actual simultaneous full routed isotopy into the native receiver and verify the integral prism identity with all floor/support/side faces, endpoints and norm controls. Test omission of a seam and a changed receiver C4; the new Work2 four-cell extension is separately typed.',
 't356-true-recorder':'Extend the literal source alphabet/table across every admitted state/head/tag and arbitrary-tape inverse case, then route the full marked boxes with retained neighbourhood/history data. Keep universal-machine and all-time observer obligations explicit and use an off-initialized tape as a domain hostile.',
 't356-affine-native-chain':'Construct the missing literal meridian/deck cellular comparison and its norm/period maps to the actual affine carrier, using the new primitive rank44 cycle family where appropriate. Supply an inverse only when needed and retain its entire choice fibre; test signed boundaries rather than treating matching ranks as an adapter.',
 't356-source-filtration':'Instantiate the original H-series and weighted A-filtration on an actual named integral group-ring carrier, compute h−1 membership and the finite-degree kernel map, and preserve the Z[C2]→Q[C2] rational hostile. Compare the new Work2 finite Koszul contraction and Nygaard torsion cone through explicit filtered maps without substituting either for the original source.',
 't356-source-affine-preimage':'Supply the actual nonlinear compiler map and compatible retained constraint matrices, then test contravariant pullback against declared centres, empty fibres and basepoints. Retain smooth/global boundary and higher-choice maps; a compatible affine matrix example does not furnish the geometric preimage.',
 't356-source-inseparable':'Transport the newly constructed nonzero degree-two Milnor symbol through a declared original object/native observer map with explicit prime-to-p coefficient and degree1/degree2 scaling. Test the r=1,ℓ=5 wrong-inverse witness while allowing coefficient coincidences, and preserve the full algebraically-closed reconstruction and Hermitian changed-characteristic guards.',
 't356-source-cube-prior':'Extend the actual source-140 direct upper-chart dyadic prior to a declared Borel observation/conditioning kernel, proving the conditional law and cell masses with its surface Jacobian. Retain large-d source hypotheses and reject radial-cube, uniform-area, adaptive-cap and finite-Thorin-law identifications.',
 'search-prospective-cross-lineage':'Add explicit retained source identity and receiver-role context to the actual backend as advisory data, preserving the literal original query and 32-token bound separately. Test all63 full questions and historical/unexpected alternatives after activation under equal checker budgets, with prospective frozen proposal/probe/feedback and complete parent/facet conservation.',
 'hsi-polynomial-fibre-fold':'Implement an actual Fold comparison for shared-atom positive exponential-term fibres retaining coefficient content, multiplicity, polynomial summands and admitted operation congruences. Test x+x^x versus x^x, common atoms and positive factors with negative polynomial coefficients; extend to another angle rather than replacing this facet with odd inverse syntax.',
 'ordered-circuit-work2-relift':'Build the complete finite biconnected ordered-circuit/endpoint-quotient receiver and enumerate exact signed lift coverage, then map its based chords into the original Work2 attaching words. Test a chordless/nonclique graph; use the new free-kernel module and higher cells as comparisons without identifying the free group with Z4 or one star with all circuits.',
 'group-tree-path-presentation':'Construct a named nonclique tree-path/clique-spanner presentation, expand every legal genuine group move and compute a useful nonabelian invariant. Compare the based F14 kernel and new equivariant module resolution separately; preserve nonseparating graph-torus/Jacobian gluing choices as an additional guarded geometry route.',
 'eml-generator-laws':'Construct a genuinely different admissible primitive/inverse pair, retaining constants, arity, full domain and every generated macro. Compare the complete exp/log chain with cosine/arccos division and elliptic derivative/sheets, and test law/branch closure independently of generating classification.',
 'gamma-stein-jump':'Develop a convention-safe truncated/coercive Stein test class for the original continuous infinite-mean Gamma clock and prove tail/limit control and test-precomposition repair. Retain its new negative-moment strip and sharp trace thresholds, and falsify application of the source finite-first-moment theorem on the unrestricted law.',
 'gamma-stein-charts':'Compute intrinsic original-law cell masses and sufficient transform probes for a declared observer, retaining actual Thorin scale conventions, chart aliases and tail resources. Use the equal-mass/equal-one-derivative but unequal-transform atomic example as an exact identifiability hostile; do not replace the continuous law by one atomic representative.',
 'semigroup-difference-regularity':'Bind the corrected polynomial factorization to a genuinely nonfixed original-clock mode on the infinite receiver and prove the source/norm comparison with sectorial constants, justified absorption and approximants. Preserve the new fixed-time Sobolev gain u and trace threshold separately; test L∞/weak-star analyticity, endpoint and zero-sector guards.',
 'openai312-elementary-expansion':'Construct an elementary expansion involving an actual composite native cell with complete attaching map, realization, cutoff/tree/cylinder endpoints and chain comparison. Use the new chosen Work2 X3/Y3 four-cell maps as bounded input while testing every coherator/upper completion and rejecting a rank-only higher realization.',
 'object-jacobian-metric-gamma-rdic':'Bind one original variety/transition law to the new full SNC Gram, inverse metric, density and closed energy-domain comparison, and then to its actual normalized Gamma/RDIC response. Test equal determinant with different anisotropic energy and retain direct-cube Jacobian versus probability law, graded Milnor, branch and chart-identifiability guards.',
 'poly-affine-metric-distortion':'Construct the actual addressed-cellular to physical-SNC full tensor and L2-density map after its integral chain comparison, then prove two-sided norm/energy and inverse bounds across cover seams. Use the new compact metric/Gamma trace theorem only after these maps and test a path-length-only distortion claim.',
 'poly-affine-period-compactification':'Extend the now actual primitive rank44 family and all44 declared form evaluations by the remaining16 generic Pochhammer and24 surface producers, preserving six resonant overlaps. Construct all84 period entries and the integral compactification/weight/deck extension maps; retain the primitive elliptic CM basis as a source for later geometric correspondences.',
 'metric-attachment-response':'Transport the original Theory348 noncommuting metric/attachment detector along a new literal polynomial or SNC map, preserving rank4/rank80 harmonics and attachment loss. Compute heat and pseudodeterminant separately with the new full metric/domain data, and test equal determinant or spectral-only substitutions.',
 'poly-work2-polynomial-extension':'Transport one genuinely coupled native polynomial/cochain extension through an actual new higher/geometric comparison with all integer coefficients, attachment constraints and completed Stokes defect. Use the new aligned-star optimum and integral higher module resolution as bounded inputs; retain all-degree extension and declared-field exterior comparisons.',
 'recorder-simultaneous-routing':'Construct a genuinely simultaneous marked volume-preserving route for adjacent source/target boxes with common neighbourhoods, full history and every floor/support face, then transport the actual homotopy. Compare arbitrary-tape domains and semantic clock cost; reject overlapping unsupported paths or endpoint interpolation.',
 'compiler-general-five-fillers':'Produce one genuinely general ruling-triple prescribed five-boundary on the standing receiver and an actual oriented filler with complete coefficients, seams, norms and period guards. Compare higher source endpoint/choice and local moment data only through declared maps; retain successful local balls/thimbles as alternate bounded constructions.',
 'compiler-general-seven-fillers':'Construct a specified general ambient seven-boundary with all face-compatible standing-receiver maps, then seek an actual oriented integral filler and its norm/period controls. Test two-endpoint and upper-completion failures; do not substitute a changed local prescribed boundary or native Work2 four-cell.',
 'compiler-multi-rees-degeneration':'Construct the declared log-CY/ample-ring/valuation multi-Rees Proj family with finite generation, flatness and every central divisor component. Build actual compiler cycle-specialization maps, retaining irreducibility requirements for the geodesic source, nonflat quotient loss and Nygaard semilinear/derived-torsion comparison as separate guarded routes.',
 'compiler-genus2-jacobian-gluing':'Construct the universal separating-component sheaf-gluing and chamber map with rigidification, degrees, stability, component swap and base-line twists. Produce the six actual unmarked degree4 boundary/projective-bundle cycle images; test nonseparating graph b1/Gm corrections rather than replacing universal targets with the fixed E×E rank6 fibre.',
 'compiler-definable-algebraization':'Verify the actual primary 2610.00335 GAGA/Chow dependencies and textual inconsistency, then supply a proper complex definable incidence graph with explicit native equations/ideal and exact family hypotheses. Test real-definable/nonproper graphs and retain independent period-image inputs; a Hodge locus alone is not cycle algebraization.',
 'hermitian-integral-saturation':'Resolve the possible numerical index-two enlargement by an actual cycle or geometric obstruction on the literal Hermitian fourfold, then vary dimension/parameters with exact cycle maps. Preserve the new full891-plane lattice, finite-thickness kernels, actual F2 fixed-cycle descent and half-norm obstruction as distinct results; do not infer saturation, prime-to-p general descent or characteristic-zero KS transfer.',
 'ricci-integral-period-heat-bridge':'Retain the original P¹×E vertical harmonic and integral degree-two model and construct its actual product-heat/form/normalized-state comparison into the named RDIC receiver. Compare the cycle-dependent Ricci integer threshold and new compact Gamma trace threshold through explicit maps; reject an H3-period or all-cycles-uniform substitution.',
 'gamma-diffuse-torus-subordination':'Transport the new actual SNC closed-form Gamma semigroup and invariant normalized volume state into the intended retained torus/domain, adding the positive refresh form and an independently checked finite-complete entropy argument. Preserve constant1, original chain/recorder/observer obligations and ordered noncommutation; test u=3 Hilbert divergence separately from the state.',
 'ricci-normalized-spectral-trace-choice':'Construct the original fixed-weight infinite spectral probability state and determinant on the actual declared spectrum, preserving zero-mode normalization and weights through collapse. Compare with the new geometric Hilbert Gamma trace only on its trace-class range; test moving weights, discarded constants and collapse before any RDIC response identification.',
 'compiler-gale-higher-target-cycle-producer':'Extend the full marked Gale/Fermat source divisor and elliptic-product ruling actions to an actual retained cubic/octic/KS or non-Lefschetz target via a correspondence with complete pairings, variance and support. Retain radical/root monodromy and Q-descent obligations rather than treating complex roots as rational cycles.',
 'compiler-cm-primitive-field-extension':'Use the new actual Eisenstein CM elliptic basis and periods as a source example, then build a genuinely primitive-field/type switch with rational surface maps, divisor kernels and numerical coefficients on a marked non-Lefschetz target. Retain the existing Q(ζ5) and biquadratic alternatives, prime-to-p degree guards and the gap between period witnesses and actual maps.',
 'cubic329-planes-away-directrix':'Construct an explicit extension-valued/complex plane away from the directrix family or another actual surface on cubic329, with equations, trace and marked intersection vector. Preserve all-directrix-family/Q2/mod3 bounds and distinguish the Hermitian all-geometric-plane theorem as a characteristic-two comparison requiring a missing lift.',
 'poly-log-metric-cell-adapter':'Transport the now explicit physical SNC full Gram/inverse/density and closed quadratic form to addressed native cells via an actual marked chain realization. Prove inverse energy/norm and normalized trace/domain maps across anisotropic and cover/floor seams; no path-length or Hilbert-unitary shortcut supplies these maps.',
 'poly-snc-integral-weight-comparison':'Extend the primitive rank44 actual cycle/period family by16 generic Pochhammer and24 surface directions, retaining the six resonant overlaps, all84 declared forms and integral weight/deck extensions. Replace raw compact norm quotients by the correct primitive closure only in affected dependencies; preserve independent rank24/Gysin16 evidence and coefficient/characteristic/degree guards.',
 'eml-generator-completeness-invariant':'Find a primitive/inverse invariant stable under all admitted generated operations that excludes identity/subtraction and tests a genuinely different candidate with literal constants and domains. Revisit cosine/arccos division, bounded multiplication and elliptic derivative/sheets; keep one exp/log realization distinct from classification.',
 'dispatch-recorder-native-compiler-adapter':'Transport the literal nontrivial source recorder through the local rho/state adapter and construct the original marked nonlinear/global floor-chain comparison with all tail/tag/state seams. Test uninitialized tapes and branch-crossing derivatives, and retain analytic-cell versus smooth-global and universal-machine obligations.',
 'recorder-native-chain-forcing-observer':'Construct the native singular-chain/meridian/orientation functor for the actual simultaneous routed isotopy, with every prism face, then provide the universal processor, forcing and all-time observer-avoidance maps. Compare semantic and physical clocks and ordered Gamma/transport domains; a finite initialized computation or local viscosity remains partial.',
 'cosine-metric-gamma-native-adapter':'Provide an actual original-poly/EML object-law and inverse-branch map into the arcsine/Chebyshev metric/Gamma receiver with endpoint/selfadjoint domains and normalized state. Test branch seams, elliptic derivative/sheet loss and equal finite-observer data for distinct laws; retain the new SNC/direct-cube metric examples as separately guarded comparisons.',
 'affine-pochhammer-full-period-producer':'Construct the remaining16 generic lifted Pochhammer cycles and24 surface producers beyond the primitive rank44 family, with complete infinity/resonance repairs and native integral deck marking. Evaluate all84 declared forms, retain the six resonant overlaps and compact primitive closure, and test that every proposed relative chain closes in the actual affine carrier.'
}
assert set(next_actions)==set(opening)
proof_paths={
 'work2':'theory359-work2-adjudication.md',
 'metric':'theory359-metric-moment.md',
 'periods':'campaign-code/theory359/periods/actual-elliptic-tubes-proof.md',
 'descent':'campaign-code/theory359/descent/advisory-proof.md',
 'field':'campaign-code/theory359/review/corpus-math/receiver-local-review.md',
 'search':'campaign-code/theory359/search/advisory.json',
}
math={
 'aligned-star-exact-optimum':{
  'parents':['work2-original-nonuniform-radius','poly-work2-polynomial-extension'],
  'result':'For the actual aligned single-star cone with 2–8 positive faces and S≤1/2, supplied full f,h0,J0 realize the exact optimum S/8 and preserve every actual period; mixed-sign/two-star/arbitrary-rank84 and all-degree extensions remain separate.',
  'evidence':['work2']},
 'actual-chosen-work2-module-higher-koszul':{
  'parents':['exterior-schreyer-general-transfer','group-tree-path-presentation','ordered-circuit-work2-relift','poly-work2-polynomial-extension','t356-source-filtration','openai312-elementary-expansion'],
  'result':'The actual chosen F14→Z4 kernel has a monic Laurent-module resolution, explicit X2/X3/Y3 attaching maps and finite filtered Koszul contractions; the free kernel, abelianized module, source H-series and general exterior/higher realization are distinct.',
  'evidence':['work2']},
 'actual-snc-full-log-metric-domain':{
  'parents':['object-jacobian-metric-gamma-rdic','object-variety-law-adapter','poly-affine-metric-distortion','poly-log-metric-cell-adapter','poly-affine-period-compactification','rdic-normalized-diffuse-gamma','ricci-spectral-rdic-bridge','gamma-diffuse-torus-subordination'],
  'result':'The actual local SNC torus has full G=(2π)^2(I+uuᵀ+vvᵀ), inverse/volume/closed-domain and two-sided form/norm comparison; an addressed-native/global original-law or trace-algebra adapter remains missing.',
  'evidence':['metric']},
 'actual-snc-local-exact-moment':{
  'parents':['categorical-moment-floer-adapter','object-variety-law-adapter','compiler-global-retained-choice','compiler-general-higher-fillers'],
  'result':'The chosen intrinsic logarithmic symplectic carrier has an exact moment action graph, retained brane data, no contained nonconstant disks and an integral Morse complex of ranks1,3,3,1; global Floer/Novikov/curvature/descent and response are not supplied.',
  'evidence':['metric']},
 'actual-primitive-rank44-elliptic-periods':{
  'parents':['affine-pochhammer-full-period-producer','poly-snc-integral-weight-comparison','poly-affine-period-compactification','hodge-kuga-satake-tensor','compiler-cm-primitive-field-extension','t356-affine-native-chain'],
  'result':'90 actual closed elliptic tubes plus30 tori form a primitive rank44 lattice;44 algebraic forms evaluate on all120 cycles and respect all relations. The20 elliptic producer directions are supplied;16 generic plus24 surface directions, all84 evaluations and integral MHS/deck extension remain.',
  'evidence':['periods']},
 'compact-primitive-closure-correction':{
  'parents':['affine-pochhammer-full-period-producer','poly-snc-integral-weight-comparison','poly-affine-period-compactification','hodge-kuga-satake-tensor','compiler-cm-primitive-field-extension','retained-splitting-parallel-transfer'],
  'result':'The actual compact primitive elliptic basis differs from index-three augmentation differences. Current primary source corrects raw unsaturated norm quotients; only dependent claims reopen, while independently established rank24 torus/Gysin16 results stay intact.',
  'evidence':['periods']},
 'actual-hermitian-gram-thickness':{
  'parents':['hermitian-integral-saturation','prismatic-filtered-native-receiver','t356-source-filtration'],
  'result':'The literal Hermitian fourfold has891 geometric planes in a chosen rank23 determinant4 lattice and explicit finite 2-adic Gram kernels. The possible numerical index2 and actual prismatic/solid or original H-series maps remain missing.',
  'evidence':['field']},
 'actual-hermitian-galois-fixed-cycle-descent':{
  'parents':['hermitian-integral-saturation','retained-splitting-parallel-transfer','compiler-global-retained-choice'],
  'result':'On the frozen full-plane lattice fixture, actual coefficient conjugation has primitive fixed rank12/anti rank11, norm quotientZ/2 and eigensum index2^11. Fifteen F2 planes alone span6; fixed planes plus conjugate-pair cycles construct every class of the fixed plane-lattice overF2. A half-norm pairs1/2 with an actual plane and cannot enter any integral numerical overlattice. This is restricted F2 descent, not general invariant Chow descent or a characteristic-zero projector.',
  'evidence':['descent'],
  'pending_independent_root_review':True},
 'actual-direct-upper-cube-prior':{
  'parents':['t356-source-cube-prior','object-variety-law-adapter','object-jacobian-metric-gamma-rdic'],
  'result':'The actual source-140 direct upper chart has exact dyadic cube masses and full metric/area density; Borel conditioning and large-d source observation hypotheses remain, with radial-cube and uniform-area casts rejected.',
  'evidence':['field']},
 'actual-nonzero-milnor-degree2':{
  'parents':['t356-source-inseparable','object-variety-law-adapter','376-object-retained-transition','object-jacobian-metric-gamma-rdic','compiler-cm-primitive-field-extension'],
  'result':'The actual F2(s,t)→F2(s,u),t=u^(2^r) symbol has a nonzero iterated-residue witness and degree1/degree2 scaling. The r1/ℓ5 wrong inverse is detected; parameter coincidences and the general native/object/reconstruction map remain guarded.',
  'evidence':['field']}
}
for name,obj in math.items():
 assert set(obj['parents'])<=set(opening)
 obj['facet_id']='theory359-'+name
 obj['authority']='advisory mapping of separately written or independently checked local mathematics; root publication required'
 obj['evidence']=[pin(proof_paths[k]) for k in obj['evidence'] if (ROOT/proof_paths[k]).exists()]
questions=[]
for q in scope['questions']:
 cid=q['commitment_id'];sr=by_source[cid];reg=by_registration[cid]
 assert q['question']==sr['full_original_question_record']['question']==reg['original_question_verbatim']==opening[cid]['question']
 assert q['completion_test']==sr['exact_original_completion_test']==reg['original_completion_test_verbatim']==opening[cid]['completion_test']
 assert q==by_previous[cid]
 cross=[f for f in source['new_or_reopened_cross_lineage_facets'] if cid in f['parents']]
 actual=[x for x in math.values() if cid in x['parents']]
 inherited={k:q.get(k,[]) for k in ['retained_facets','new_facets_from_theory357','new_facets_from_theory358']}
 restoration=registrations['clear_restored_or_underexplicit_facets'].get(cid)
 facet_union=unique([x for arr in inherited.values() for x in arr]+sr['original_register_record'].get('facets',[])+[sr['new_or_reopened_facet']]+([restoration] if restoration else[])+[f"Source crossfacet {f['facet_id']}: {f['bounded_result']}" for f in cross]+[f"Local partial facet {f['facet_id']}: {f['result']}" for f in actual])
 questions.append({
  'commitment_id':cid,'opening_question_record':q,
  'question_verbatim':q['question'],'completion_test_verbatim':q['completion_test'],
  'original_registration_record':sr['original_register_record'],
  'original_registered_next_action_verbatim':reg['original_next_action_verbatim'],
  'opening_next_action_verbatim':q['next_action'],
  'opening_remaining_full_question_verbatim':q.get('remaining_full_question',q['next_action']),
  'inherited_facet_fields':inherited,
  'conserved_facet_union':facet_union,
  'source_crossfacets_under_this_parent':cross,
  'new_local_math_facets_for_root_adjudication':actual,
  'restored_original_obligation':restoration,
  'fresh_source_advisory':{k:sr[k] for k in ['source_ids','fresh_source_receiver_finding','receiver_mismatch_and_concrete_falsifier_or_next_construction','new_or_reopened_facet','parent_associations','query_evidence']},
  'proposed_successor_next_action':next_actions[cid],
  'proposed_status':'partial',
  'whole_question_closure_recommended':False,
  'original_action_status':'Conserved verbatim. Check historical accepted evidence for fulfilled portions; no inference that every old local action is still missing, and no replay ritual.',
  'dependencies':q['dependencies'],
  'retained_guards':unique(q.get('retained_guards',[])+sr['original_register_record'].get('guards',[])),
  'watch_lines':q['watch_lines'],'watch_inputs':q['watch_inputs'],
  'suggested_additional_watch_inputs':unique([f['facet_id'] for f in cross]+[f['facet_id'] for f in actual]),
  'root_review_required':['Adjudicate every receiver-local claim and exact original test before publishing authority.','Associate every crossfacet with every listed parent, including hostile-only changed receiver associations.','Complete the watched post-change current-backend pass after publication; this continuity packet alone is not execution evidence.'],
 })
parent_occurrences=sum(len(f['parents']) for f in source['new_or_reopened_cross_lineage_facets'])
associated=sum(len(q['source_crossfacets_under_this_parent']) for q in questions)
assert parent_occurrences==associated
checks={
 'all63_opening_questions_exact':True,'all63_original_completion_tests_exact':True,
 'all63_original_registration_actions_retained_verbatim':True,
 'all63_opening_question_records_equal_immutable_theory358_successor':True,
 'opening_pending_ids_equal_ledger_projection':True,
 'all_inherited_retained_theory357_theory358_facets_preserved':True,
 'all_nine_crossfacets_at_every_listed_parent':True,
 'crossfacet_count':len(source['new_or_reopened_cross_lineage_facets']),
 'crossfacet_parent_occurrences':parent_occurrences,
 'missing_source_crossfacet_parent_occurrences':0,
 'distinct_next_action_count':len(set(next_actions.values())),
 'whole_question_closures':0,'authoritative_mutations':0,
 'post_change_current_backend_attempts_generated':0,
 'original_obligation_warning_count':len(registrations['clear_restored_or_underexplicit_facets']),
}
packet={
 'schema':'Theory359ScopeIntegrationAdvice-v1','automatic_promotions':0,
 'authority':'Read-only subagent continuity and receiver-scope advice; root adjudication required',
 'scope_id':scope['scope_id'],'original_question_count':len(questions),
 'source_pins':[pin(x) for x in [scope_snapshot,SUCCESSOR,SOURCE,REGISTRATION]],
 'opening_descriptor_original_path':SCOPE,
 'opening_ledger_prefix':scope['opening_prefix'],
 'ledger_event_count_observed':len(events),
 'all_question_statuses':'All63 full questions remain pending/partial; local producers can shrink facets but cannot close their broader parent.',
 'root_math_overrides_needed':['Frozen corpus rows predate the completed rank44 elliptic family. Update affected root period verdicts with the actual20 supplied directions and remaining16+24 debt, keeping the corpus packet unchanged.','Frozen corpus Milnor wording uses the concrete r1/ℓ5 inverse4-versus3 witness. Parameterized native claims must allow q≡1modℓ coincidences.','The Hermitian Galois descent facet is a newly produced restricted fixed plane-lattice construction; pending independent review does not authorize generic Chow/numerical descent.'],
 'important_guarded_parent_routes':source['new_or_reopened_cross_lineage_facets'],
 'new_local_math_facets':list(math.values()),
 'questions':questions,'validation':checks,
 'suggested_root_integration_order':['Freeze source and local math root verdicts, then publish explicit typed outcomes with guards.','Append one integrated producer/source/search change event naming affected lines and inputs.','Run final current-backend full-question pass for every watched carried question and retain source-context identity misses.','Append one root attempt per original full question; outcome remains partial unless the original full test is actually adjudicated.','Build a complete successor at the final ledger prefix with these conserved facets and original actions; run coverage/closure and a separate facet-union comparison.']
}
(OUT/'integration-advice.json').write_text(json.dumps(packet,indent=2,ensure_ascii=False)+'\n')
(OUT/'validation.json').write_text(json.dumps({'schema':'Theory359ScopeAdviceValidation-v1','automatic_promotions':0,**checks,'packet':pin(str((OUT/'integration-advice.json').relative_to(ROOT)))},indent=2)+'\n')
print(json.dumps(checks,indent=2))
