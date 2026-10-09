"""Individual complete receiver applications of the new higher-history packet.

Every assigned interpretation retains its exact operand and original scope
pointer. Shared evidence is reused, but each application names the different
receiver guard and missing producer. Nothing here changes atlas authority.
"""
import gzip,json,hashlib,time
from pathlib import Path
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
ctx=json.load(open(ROOT/'campaign-code/theory367/scope-design/higher_history-context-v1.json'))
assignment=json.load(open(ROOT/ctx['complete_assignment_view']['path']))
scope=json.load(open(ROOT/ctx['opening_scope']['path']))


def ref(path):
    p=ROOT/path;b=p.read_bytes();return {'path':path,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}


def deref(pointer):
    x=scope
    for p in pointer.split('/')[1:]:x=x[int(p)]if isinstance(x,list)else x[p]
    return x


families={
 'five':{'proof_section':1,'evidence':['general5-kernel-seam-receipt-v1.json','general5-named-realizations-supplement-v1.json','filler-resource-supplement-v1.json'],
         'result':'Literal pole/phase kernel correction E4 with dE=dD and F#E=0; G5=F#cone(D−E), dG5=the actual registered generalZ4.',
         'authority':'independently reconstructed written integral singular-map proof plus exact full-map finite checks',
         'residual':'Original native Work2 C4/higher comparison and universal weak-globular model transport are separate; other boundary families require their own full maps.'},
 'seven':{'proof_section':2,'evidence':['general7-transport-receipt-v1.json','filler-resource-supplement-v1.json'],
          'result':'Actual finite full-map shuffle descriptor G7=G5×p#K+rpm K×G5+H has boundary the registered ambient associativityZ6.',
          'authority':'written complete-map product/reduction proof with exact factor-chain equality and bounded expanded singular verification',
          'residual':'Different higher/filler choices need their retained comparison; no original fourth cell or universal coherator theorem cast.'},
 'central':{'proof_section':3,'evidence':['central-coherence-receipt-v1.json'],
            'result':'Actual Laurent deformation retract and derived nonformality: augmentationH1,2,2,1 differs from split1,3,3,1. Every ordinary Heis→originalπ1Z4 map kills centralcommutator.',
            'authority':'written integral derived and pi1 proofs plus exact full Laurent chain/homotopy equations',
            'residual':'Changed/enriched/groupoid/derived receivers remain open; no faithful original ordinary group map exists in this receiver class, and no building/arithmeticity adapter follows.'},
 'history':{'proof_section':4,'evidence':['initialized-reachability-receipt-v1.json','initialized-reachability-receipt-v2.json'],
            'result':'Full exact base49 ready checkpoint reachability by ordered reverse workhistory and independent actual microstep/complete affine replay; forged seam-valid histories rejected.',
            'authority':'written finite-domain soundness/completeness plus257fixtures/4556exact endpoint squares and precise budget guards',
            'residual':'Fixed literal machine and separately constant rational complete-cell tails only; arbitrary machines, prescribed force/numerical PDE sensing and faithful original native chains remain distinct.'},
 'work2':{'proof_section':5,'evidence':['mixed-multistar-receipt-v1.json','global84-window-receipt-v1.json'],
          'result':'32changed mixed/multistar global modular primal/dual certificates;5hostiles defeat all selected signed subsetcuts.3dense global84offset-window proposals reconstruct exact upperg/h/J with remaining certificate gaps.',
          'authority':'exact original324/486/85 equations and closed integral centered-dual checks; full84MILP optimality remains numerical proposal authority',
          'residual':'Whole mixed/global84 phase optimum and all-degree polynomial/native receiver maps pending; exact global gaps7/114,18/247,3/152 require a new exact certificate/branch mechanism.'},
 'operations':{'proof_section':6,'evidence':['enriched-inverse-fibre-receipt-v1.json'],
               'result':'Actual inverse-enriched x^x polynomialkernel(L−WI), faithfulR[X,W,I,A] onx>1; rational differential closure and genuine branch inverse laws. Full primitive signature makes log/exp-production an ineffective nongenerator exclusion.',
               'authority':'all-degree nested-growth proof and exact differential-ideal/rational checks',
               'residual':'Arbitrary composition/primitive closure needs more atoms; genericEML generatingclassification, HSI-only unital derivability and complex branch transport remain open.'},
 'effective':{'proof_section':7,'evidence':['enriched-inverse-fibre-receipt-v1.json'],
              'result':'Explicit uniformly computable flat diffeomorphism family reduces generic computableC∞ germ equality to nonhalting; effective operations require derivative moduli and inverse lower bounds.',
              'authority':'written halting reduction and effective operation arguments; no decision port for full smooth equality',
              'residual':'Narrow original finiteEML equality/normalization remains a separate question; finite rational checkpoint equality is decidable on its actual guarded domain.'},
 'adjoint':{'proof_section':8,'evidence':['enriched-inverse-fibre-receipt-v1.json','source-read-supplement-v1.json'],
            'result':'Fresh weightedinverse source has empty printed norm index set; circle drift sinx needs adjoint densityexp(−cosx), and ordinary meanzero pulsecosx leaves nondecaying projection.',
            'authority':'source-verified printed premise plus independent exact adjoint equation and stationary projection counterexample',
            'residual':'Repair norm/adjoint compatibility before prescribed-force transport; actual solenoidal constructed-flow identity is a different receiver and remains unchanged.'}}

facet_family={
't361-algebraic-eml-actual-operations':['operations','effective'],
't361-chordless-ordered-central':['central'],
't361-coupled-central-polynomial-stokes':['central','five','work2'],
't361-heis-native-filtered-comparisons':['central'],
't361-heis-original-hseries-pbw':['central'],
't361-nonkoszul-integral-exterior':['central','five'],
't361-nonlinear-zero-eml-and-steinsmooth-hostile':['operations','adjoint'],
't361-source-halfline-neighbor-inverse':['history'],
't361-source-nonlinear-zero-basepoint':['operations','effective'],
't361-source-normal-compensated-metric':['history','adjoint'],
't361-source-ordered-triangle-relator':['central'],
't361-source-quadratic-exterior-integral-segment':['central'],
't361-work2-mixed-common-sink':['work2'],
't361-work2-unbalanced-uniform':['work2'],
't362-faithful-filtered-heisenberg-forgets-pbw':['central','history'],
't363-actual-exponential-eml-log-primitive':['operations'],
't363-halfline-full-neighbor-tail-recorder':['history'],
't363-hsi-corrected-prime-grid-separation':['operations'],
't363-hsi-real-inverse-value-receiver':['operations'],
't363-regular-pbw-fox-filtration-receiver':['central'],
't363-work2-balanced-mismatch-global-radius':['work2'],
't364-analytic-germ-operation-congruence':['operations','effective'],
't364-global-orientation-density-tensor':['central','five'],
't364-heisenberg-mapping-torus-three-cell':['central'],
't364-native-graph-Heisenberg-higher-receiver':['central','five'],
't364-ordered-nambu-matrix-hostiles':['central','operations'],
't364-real-EML-threejet-family':['operations'],
't364-recorder-heisenberg-history-collision':['history','central'],
't364-selected-branch-singular-prism-compiler':['history','five','adjoint'],
't364-unequal-star-nonuniform-work2-radius':['work2'],
't364-unital-HSI-enriched-Fold-boundary':['operations','effective'],
't365-Heisenberg-central-killing-comparison-question':['central'],
't365-all-branch-constraint-variance-question':['history','central'],
't365-free-Magnus-history-question':['history'],
't365-full-native-twisted-cohomology-question':['central'],
't365-original-cubical-exterior-question':['central','five'],
't365-original-cubical-global-prism-projection-question':['history','five'],
't365-original-native-coefficient-twist-question':['central'],
't365-real-polynomial-differential-inverse-boundary-question':['operations'],
't365-simultaneous-history-prism-question':['history','five','adjoint'],
't365-smooth-flat-germ-observer-obstruction-question':['effective','operations'],
't365-three-star-original-work2-question':['work2'],
't366-all84-modular-initial-rays':['work2'],
't366-general-integral-exterior-resolution':['central','five'],
't366-initialized-rational-checkpoint-decoder':['history'],
't366-literal-general5-seam-reduction':['five','seven'],
't366-native-exterior-periodic-Tor81':['central'],
't366-smooth-dense-germ-operation-observer':['effective','operations'],
't366-whole-unequal18-three-star-radius':['work2']}

parent_application={
'work2-original-nonuniform-radius':'Apply changed exact mixed leaves and full84period offsets to the original radius question; derivedHeis invariants do not alter the norm or add original cells.',
'compiler-general-higher-fillers':'Use the actual new ruling5/ambient7 maps where the boundary matches; use central/pi1 separator where a faithful original noncommuting map is requested. Neither changes other native higher arities.',
'exterior-schreyer-general-transfer':'Test transport against actual nonformal Laurent coefficients and new integral sign cohomology; original E3 Tor81 is not identified with a local system by rank. General right-E resolutions need actual derived comparison maps, not ordinary nonflat basechange.',
'ordered-circuit-work2-relift':'The new ordinary pi1 obstruction rejects a faithful noncommuting relift into originalZ4; preserved ordered words and coefficient/fibre maps remain needed for changed receivers. Signed subset-cut hostiles delimit the additive certificate class.',
'group-tree-path-presentation':'The primary clique-path recipe requires an actual clique-supported tree and ordered disk maps; no ordinary original-target map preserves the Heis commutator. The new Laurent coherence and complete ready records preserve the information discarded by abelianization.',
'openai312-elementary-expansion':'New finite pole/phase common-map corrections supply geometric singular5/7 attachments on the named receiver; the source uppercompletion can be infinite and requires the actual coherator model. This is a new local construction, not a universal weak-globular/native equivalence.',
'poly-work2-polynomial-extension':'Use new exact mixed/globalg,h,J and integral5/7 maps with their distinct receivers; the ordinary originalgroup separator and derived coherence guard prevent casting a central polynomial or field construction to a faithful noncentral native extension.',
'compiler-general-five-fillers':'The registered positive-degree A triple now has an actual five-chain with literal polar and paired phase corrections; second ruling/conicpostcomposition retain branch/orientation/copime guards. Proposed local completion is root-adjudication only.',
'compiler-general-seven-fillers':'The registered ambient associativity defect receives the actual finite G7 from the same selectedA/G5 and retainedH; full map product signs and beforeallocation expansion bounds are checked. Other choice families are not silently replaced.',
'376-eml-affine-jet':'Full initialized replay compares actual complete affine endpoints; Jacobian/Hessian remain the inherited exact branch data. New inverse fibre and smooth equality boundary test extension beyond finite jets without promoting a scalar sample to an object map.',
'376-poly-whole-box-map':'Actual fixedmachine full-tail endpoints are now reachable and recover absolute history; geometric5/7 live in a separate singular receiver. A chain image for every original cubical address/face is still required, so rational point equality is not a native chain map.',
'376-object-retained-transition':'Retain recovered initialized tape, absolute head, exact ordered instruction records and complete tails; the new witness rejects forged histories that previous aligned objects admitted. It does not assert arbitrary machine-state equivalence.',
'376-fold-full-tail-history':'The exact rational initialized ready receiver now has injective full-history reconstruction and replay; new algebraic inverse fibre uses a different operation quotient. Arbitrary infinite tails/primitive-complete equality remain outside the finite codec.',
'376-compiler-swept-prism':'Reachable actual branch points and literal new geometric5/7 provide inputs for a comparison, but source cubical faces and coherent original floor seams have not been supplied. Keep the existing singular prism and native C4 distinction.',
't356-true-recorder':'The true16-cell/base49 fixed recorder now has an exact initialized reachability witness on separately constant rational tails and every actual microstep. All-machine compilation/force sensing are separate missing producers.',
't356-affine-native-chain':'Test source integral/derived transport against new genuine sign torsion and the ordinary groupfaithfulness separator; new reachable affinepoints still need a full original marked cubical chain image with boundaries.',
't356-source-affine-preimage':'Bind exact ready controls/tails and actual affine replay before constraint pullback; the global affine inverse does not imply every restricted fibre is inhabited. The root derived sign comparison requires its own coefficient/variance maps.',
'recorder-simultaneous-routing':'Every replay microstep is an actual branch of the simultaneous wholebox table with complete tails; the fixedmachine initialization result does not replace all-machine full neighbourhood/forcing/chain comparison obligations.',
'poly-log-metric-cell-adapter':'The new strict original fullmetric and cosine nonlumpability producer tests whether scalar/log charts actually intertwine the operator; determinant1 branch arithmetic and reachable rationalpoints do not establish originalmetric isometry or integral cubiccell realization.',
'dispatch-recorder-native-compiler-adapter':'Finite decoded reachability can bind actual dispatch floor/control interiors and full history; rejects control seams, invalid digits and fabricatedrecords. Native constraint/singular face and allmachine adapters remain separate, with bounded-stop semantics.',
'recorder-native-chain-forcing-observer':'Recovered rationalpoints/ordered history are exact finite observers; the adjoint-hostile source cannot certify prescribed-force inversion, and concurrent actualfullmetricbounds do not turn a chosenflow identity into a PDEsensor or faithful cubicalchain map.',
'hsi-polynomial-fibre-fold':'Use the complete new inverse-enriched polynomialkernel(L−WI) and differential operation square; preserve narrow originalHSI syntax as a separate relation. Infinite smooth equality and arbitrary primitive closure require their stated representation/guards.',
'eml-generator-laws':'New actual inverse/differential laws and four-atom faithfulfibre transport onx>1; source unital positivepolynomial theorem, generic generation and complex branches remain distinct. Full primitives make log-production an invalid exclusion invariant.',
'semigroup-difference-regularity':'Apply concurrent actualclock fixedalgebra/evaluator bounds and new correct-adjoint source separator; derivative/inverse effectiveness needs all-order moduli and cannot follow from polynomial equality or a repeated finite jet.',
'eml-generator-completeness-invariant':'The new nested-growth fibre is complete on its exact actual atoms; the enlarged primitive signature defeats the proposed log-absence test, and smooth halting reduction rules out generic equality. Narrow finiteEML generatingclassification remains registered.'}

shared={
't361-actual-deck-crossed-carrier-seams':('clock-object/fullmetric-spectrum-force-controls-proof-v1.md','Actual original fullmetric cosine nonlumpability shows equal scalar/log output can have distinct generator values; keep deckstate and fulltensor in poly-log comparison.'),
't361-noncritical-auxiliary-polynomial-graph-compiler':('geometry/weighted-CM7-toric-choice-and-nearby-proof-v1.md','New regular weightedCM7 charts retain60factor orders; auxiliary polynomial chart/choice data cannot become an originalEML global object law by normal-form agreement.'),
't361-source-filtered-localization-strictness':('orthogonal/sign-field-derived-comparison-proof-v1.md','The new genuine sign coefficient complex has2torsion and coefficient-dependent derived change; affine preimage variance does not supply a filtered coefficient isomorphism.'),
't361-source-transfer-pairing-index':('orthogonal/sign-field-derived-comparison-proof-v1.md','Integral doublecover transfer satisfies TP=2 and PT=id+deck; projector division by2 is unavailable integrally. This retains the exact transfer-index input required by the native affinechain comparison.'),
't362-nested-poisson-higher-density-tensor':('clock-object/fullmetric-spectrum-force-controls-proof-v1.md','Actual fullmetric state and strict invariant eigenvalue ceiling test the density/tensor receiver; the new singular5/7 attachments do not establish an original Nambu/Poisson operator intertwiner.'),
't363-kummer-affine-collar-section-charges':('geometry/weighted-CM7-toric-choice-and-nearby-proof-v1.md','New60ordered regular models retain chart/section/exceptional choices; Fold to an unordered global fibre would need an actual comparison. The inverse-enriched polynomial relation is a different function carrier.'),
't363-nambu-second-jet-algebraic-eml':('clock-object/fullmetric-spectrum-force-controls-proof-v1.md','The new scalar nonlumpability witnesses equal observed value and unequal generator; finite jet/Nambu equality cannot supply a full original operator law. Enriched smooth equality uses complete realizations/moduli.'),
't363-selected-gamma-original-clock-laws':('clock-object/positive-cut-evaluator-proof-v1.md','New certified actual positivecut evaluation and retained selectedclock branch laws can enter guarded finite values; they do not imply genericEML inverse/primitive equality or arbitrary normalized-state transport.'),
't364-fermat-graph-hodge-tensor-compiler':('orthogonal/sign-field-derived-comparison-proof-v1.md','New sign torsion/derived coefficient change tests coefficient-sensitive tensor/compiler transport; geometric singular5/7 are actual new producers but their Segre receiver is not the Fermat graph/Chow comparison.'),
't364-joint-intersection-all-S-affine-lift':('geometry/weighted-CM7-toric-choice-and-nearby-proof-v1.md','New weighted regular charts and factor orders retain literal affine transitions; neither fulltail Fold nor newruling5 equality drops the original allS mark/intersection fibre obligations.'),
't364-joint-snc-all-conic-affine-lifts':('geometry/weighted-CM7-toric-choice-and-nearby-proof-v1.md','Regular weighted models retain ordered blowup and localized overlaps; the new fivefiller conicpostcomposition supplies actual maps only for its named normalization, leaving allconic/native affine comparison separate.'),
't364-original-clock-dirichlet-gamma-realization':('clock-object/fullmetric-spectrum-force-controls-proof-v1.md','New strict eigenvalue trial and full original fixedalgebra bounds sharpen actualclock Dirichlet state; generated EML logarithm/inverse expressions do not produce the marked native metric/operator map.'),
't364-original-selected-measure-Stein-characterization':('clock-object/Fermat-quantile-phase-state-proof-v1.md','New actualselected quantile/phasestate retains full measure rather than scalar output; sourceadjoint compatibility and smooth operation moduli reject an unguarded Stein/EML law cast.'),
't364-positive-cut-FoxH-clock-mixture':('clock-object/positive-cut-evaluator-proof-v1.md','New positivecut errorbounds and native arithmetic evaluator retain selected mixture/branch; derivative-closed inversefibre does not identify that analytic mixture with an arbitraryEML atom.'),
't365-clock-channel-cb-approximation-question':('clock-object/fullmetric-spectrum-force-controls-proof-v1.md','New strict original gap interval sharpens possiblecb regularity comparison while nonscalar fixedalgebra and scalar nonlumpability persist; smooth derivative computations do not certify channel norm convergence.'),
't365-finite-FoxH-pole-multiplicity-question':('clock-object/positive-cut-evaluator-proof-v1.md','Fresh finitecollar/pole handling in actual positivecut evaluation retains residue order; the algebraic differential square is a different multiplicity observer and cannot erase analytic repeated-pole guards.'),
't365-full-field-energy-metric-question':('clock-object/fullmetric-spectrum-force-controls-proof-v1.md','New fullmetric strict spectral/force controls apply on the actualglobalfield; initialized rational history remains a point observer, and correctadjoint source bounds are required for any prescribed-force inverse.'),
't365-log-analytic-Mellin-effective-evaluator-question':('clock-object/positive-cut-evaluator-proof-v1.md','New certified log/Mellin interval evaluator supplies finite values and error; full smooth equality remains undecidable, so finite evaluation must not claim a nativefunction law or genericEML classification.'),
't365-original-selected-total-variation-question':('clock-object/Fermat-quantile-phase-state-proof-v1.md','New retained selecteddistribution/phasestate supplies actualmeasure data; fulltail/code equality and a shared polynomialfibre do not imply totalvariation equality for the originalclock.'),
't365-selected-compact-score-question':('clock-object/Fermat-quantile-phase-state-proof-v1.md','New actualquantile/state comparison retains score fibre and normalization; fullprimitive EML signature does not collapse different selectedmeasure scores without the actual observer map.'),
't366-effective-actual-literal-Mellin':('clock-object/positive-cut-evaluator-proof-v1.md','Current certified dyadic actualMellin evaluation is a finiteimplementation producer; its computable values do not decide arbitrarysmooth germ equality or fullEML generating laws.'),
't366-wrap2-mod3-finite-index-sign':('orthogonal/sign-field-derived-comparison-proof-v1.md','New integralunit sign has truncatedH0,Z2,Z2^3,Z81+Z2^3 and genuine index2transfer. Wrap2 remains nonunit integrally; rank81 exteriorTor cannot become this local system by numerical agreement.')}


def main():
    assert set(facet_family)==set(ctx['primary_unique_operative_facet_ids'])
    assert set(shared)==set(ctx['operative_facet_records'])-set(facet_family)
    records=[]
    family_refs={k:{**v,'proof':ref('campaign-code/theory367/higher-history/advisory-proof-v1.md'),
                      'evidence':[ref('campaign-code/theory367/higher-history/'+p)for p in v['evidence']]}
                 for k,v in families.items()}
    for facet,op in ctx['operative_facet_records'].items():
        for interpretation in op['owner_receiver_interpretations']:
            parent=interpretation['parent'];original=deref(interpretation['full_interpretation']['json_pointer'])
            assert parent in parent_application
            fs=facet_family.get(facet,[])
            notes=[];ev=[]
            if facet in shared:
                path,note=shared[facet];notes.append(note);ev.append(ref('campaign-code/theory367/'+path))
                if parent in ['eml-generator-laws','eml-generator-completeness-invariant','hsi-polynomial-fibre-fold']:fs=['operations','effective']
                elif parent=='recorder-native-chain-forcing-observer':fs=['history','adjoint']
                elif parent in ['376-fold-full-tail-history','t356-affine-native-chain']:fs=['history','central']
                elif parent=='semigroup-difference-regularity':fs=['adjoint','effective']
                else:fs=['central','five']
            notes.extend(families[f]['result']for f in fs)
            ev.extend(r for f in fs for r in family_refs[f]['evidence'])
            # Preserve the actual required operand, not a generated slogan.
            records.append({'schema':'Theory367HigherHistoryReceiverApplication-v1',
                            'automatic_promotions':0,'parent':parent,'facet_id':facet,
                            'facet_primary_owner':op['primary_owner'],
                            'full_original_interpretation_reference':interpretation['full_interpretation'],
                            'full_original_interpretation':original,
                            'exact_inherited_remaining_operand':original.get('current_remaining_operand'),
                            'original_historical_variants':op['all_full_historical_variants'],
                            'actual_new_substantive_pass':notes,
                            'receiver_local_application':parent_application[parent],
                            'new_family_ids':fs,'evidence':ev,
                            'full_prospective_parent_branch':ref('campaign-code/theory367/scope-design/runs/prospective-v1/queries/parent/'+parent+'.json.gz'),
                            'full_prospective_facet_branch':ref('campaign-code/theory367/scope-design/runs/prospective-v1/queries/facet/'+facet+'.json.gz') if (ROOT/('campaign-code/theory367/scope-design/runs/prospective-v1/queries/facet/'+facet+'.json.gz')).exists()else None,
                            'facet_query_may_postdate_constructor_not_first_origin':True,
                            'atlas_disposition':'proposed typed integral5/7 construction' if parent in ['compiler-general-five-fillers','compiler-general-seven-fillers']and facet=='t366-literal-general5-seam-reduction' else 'new scoped construction / guarded separator / explained unchanged receiver; root adjudication required',
                            'completion_of_broader_parent_claimed':False,
                            'retained_guards':['all exact original guards and historical variants survive','coefficient/domain/branch/orientation/grading/variance/effectivity/native realization retained','new finitepoint/geometricsingular/derivedLaurent/functionfibre receivers are distinct'],
                            'exact_missing_producers':[{'registered_commitment':parent,'required_operand':original.get('current_remaining_operand'),'new_boundary':families[f]['residual']}for f in fs],
                            'reopening':'An actual changed producer satisfying this retained receiver operand; no rank/spectral/source agreement promotion.',
                            'changes':['literal-general5-7-producer','initialized-reachability-producer','central-derived-nonformality','mixed-multistar-extra-duals','dense84offset-upper-witnesses','inverse-enriched-complete-fibre','effective-smooth-equality-boundary','root-integral-sign-derived-producer','shared-clock-geometry-current-producers'],
                            'attempt_after_all_these_local_producers':True})
    assert len(records)==234
    (OUT/'full-receiver-incidence-attempts-v1.json').write_text(json.dumps({'schema':'Theory367HigherHistoryAll234ReceiverAttempts-v1','automatic_promotions':0,'created_unix_ns':time.time_ns(),'records':records,'count':len(records),'primary_unique_facets':49,'assigned_unique_facets_including_shared':71,'all_original_variants_preserved':True},indent=2)+'\n')
    parents=[]
    for parent in ctx['primary_parents']:
        rows=[r for r in records if r['parent']==parent]
        parentref=assignment['parents'][parent]['full_parent'];original=deref(parentref['json_pointer'])
        parents.append({'parent':parent,'question':original['question'],'original_completion_test':original['completion_test'],
                        'full_original_parent_ref':parentref,'new_substantive_application':parent_application[parent],
                        'individual_receiver_attempt_count':len(rows),'individual_receiver_facets':[r['facet_id']for r in rows],
                        'evidence':'full-receiver-incidence-attempts-v1.json','result_authority':'advisory exact/written scoped families; independent root review mandatory',
                        'scope_status':'pending root adjudication; original broader question remains pending unless root judges complete',
                        'registered_missing_producer':parent,'precise_operand':original.get('current_parent_remaining_operand',original.get('remaining_full_question')),
                        'full_parent_source_branch':ref('campaign-code/theory367/scope-design/runs/prospective-v1/queries/parent/'+parent+'.json.gz'),
                        'automatic_promotions':0})
    (OUT/'parent-attempts-v1.json').write_text(json.dumps({'schema':'Theory367HigherHistoryAll25ParentAttempts-v1','automatic_promotions':0,'records':parents,'count':25},indent=2)+'\n')
    # Pending candidates/auxiliary requests are persistent questions, not
    #automatic promises of a new receiver or an ontology closure.
    candidate_rows=[]
    for kind,key in [('candidate','pending_candidate_records'),('auxiliary','auxiliary_test_route_action_records')]:
        for ident,r in ctx[key].items():
            if any(s in ident.lower()for s in ['fold','eml','history','work2','heis','ruling','central','native','wrap2','poly','moment','conic']):
                fs=['five','seven']if any(s in ident.lower()for s in ['ruling','conic'])else ['history','central']if any(s in ident.lower()for s in ['history','heis','native','wrap2'])else ['operations','work2']
                candidate_rows.append({'kind':kind,'id':ident,'full_context':r,'actual_pass':[families[f]['result']for f in fs],
                                       'precise_boundary':[families[f]['residual']for f in fs],
                                       'root_receiver_matching_required':True,'status':'advisory scoped investigation; original pending question remains retained'})
    (OUT/'pending-candidate-auxiliary-attempts-v1.json').write_text(json.dumps({'automatic_promotions':0,'rows':candidate_rows},indent=2)+'\n')
    packet={'schema':'Theory367HigherHistoryAdvisoryPacket-v1','automatic_promotions':0,
            'all25_parent_passes':True,'all49_primary_facets_passed':True,'all234_receiver_incidences_passed':True,
            'complete_scope':ref('campaign-code/theory367/scope-design/higher_history-context-v1.json'),
            'full_context':ref('campaign-code/theory367/higher-history/complete-inherited-contexts-v2.json.gz'),
            'proof':ref('campaign-code/theory367/higher-history/advisory-proof-v1.md'),
            'families':family_refs,
            'parent_attempts':ref('campaign-code/theory367/higher-history/parent-attempts-v1.json'),
            'receiver_attempts':ref('campaign-code/theory367/higher-history/full-receiver-incidence-attempts-v1.json'),
            'finite_native_port_candidate':'initialized fixedmachine rational fulltail reachability with explicitbits/prefix/work/microstep budgets and optional exact initialinput; all-machine/PDE/nativechain claims excluded',
            'large_native_port_candidate':'bounded5/7 only after full symbolic expansion estimate; generic positive-degree construction remains written recipe',
            'full_scope_closed':False,'root_integration_only':True,
            'lanes':{'fresh_mathematical_attacker':'ran','exact_source_reader':'ran; newprimaryspans pinned','orthogonal_historical_reopening':'ran; adjoint source hostile, derived nonformality and enrichedfibre','blind_halo':'root lane; frozen before intake','trajectory_policy':'root lane; supply bounded exact/hostile families, no learned promotion','selective_Lean':'deferred; no new stable formal kernel claimed'}}
    (OUT/'advisory-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
    print('frozen advisory:25parents49primary/71assignedfacets234individual receiver applications')


if __name__=='__main__':main()
