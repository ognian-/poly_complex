"""Fresh Theory364 canonical exports and bounded guard shadows, never promotion.

The action/rank freeze is preparation. Execution requires root's actual current
activation and complete postchange branch receipt. No Source query is replayed.
"""
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
from math import comb
from pathlib import Path
import gzip, json, platform, subprocess, sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
SCRIPT = str(Path(__file__).resolve().relative_to(ROOT))
BASELINE = '0194c748c1406454aece560637b831582abbe574'
PRE = 'campaign-code/theory364/discovery-prep/runs/prospective-v1/receipt.json'
POST = 'campaign-code/theory364/postchange/receipt.json'
MASKS = ['work/claim/facet identifiers', 'filenames and global addresses', 'proof and checker outcomes',
         'source authority', 'benchmark verdicts', 'successor prose', 'root adjudication labels']


def canonical(v): return json.dumps(v, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)
def digest(v): return sha256(canonical(v).encode()).hexdigest()
def read(p):
    p = ROOT / p
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == '.gz' else raw)
def pin(p):
    p = Path(p); p = p if p.is_absolute() else ROOT / p
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())
def write(name, value):
    p = OUT / name
    if p.exists(): raise ValueError('append-only output exists: ' + str(p))
    p.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + '\n')
    return pin(p)


FAMILIES = {
 'cm-graph-hodge': {'facet_ids':['t364-exact-fermat-deck-chow-matrix-algebra','t364-fermat-graph-hodge-tensor-compiler'],
  'source_sort':'NamedFermatRationalMiddleTensor', 'residual':'StandingTargetCorrespondenceIntegralEffectiveCycleAndNativePort',
  'guards':'Named X, certified supplied tensor coefficients, Q Hodge versus K-defined cycles, CM type and graded slots',
  'cases':[dict(m=2,slots=4,coefficient='Q',cycle_field='K',carrier='named-X',target_coefficients=True),
           dict(m=2,slots=4,coefficient='Q',cycle_field='Q-all-CM',carrier='named-X',target_coefficients=True),
           dict(m=2,slots=3,coefficient='Q',cycle_field='K',carrier='named-X',target_coefficients=True),
           dict(m=2,slots=4,coefficient='Q',cycle_field='K',carrier='different-CM-type',target_coefficients=True)]},
 'hermite-H9': {'facet_ids':['t364-equivariant-reynolds-hermite-chow-choice'],
  'source_sort':'ActualH9RationalReynoldsDefect', 'residual':'IntegralMarkedChoiceFullG81CommonResolutionAndNativeComparison',
  'guards':'Actual line stabilizer H9 on Y; Q averaging and Hermite correction; no raw average idempotence or integral cast',
  'cases':[dict(group='H9',ring='Q',receiver='actual-Y',correction='Hermite'),
           dict(group='G81',ring='Q',receiver='actual-Y',correction='Hermite'),
           dict(group='H9',ring='Z',receiver='actual-Y',correction='Hermite'),
           dict(group='H9',ring='Q',receiver='actual-Y',correction='raw-average')]},
 'all-S-affine': {'facet_ids':['t364-joint-intersection-all-S-affine-lift'],
  'source_sort':'IntegralSFamilyJointSingularChainChoices', 'residual':'Native84InverseTStrataPeriodCoordinates',
  'guards':'All S family, all ten pair strata and product boundary orientations; abstract integral singular-chain lift',
  'cases':[dict(family='S',pair_strata=10,orientation='opposite-circle-order',requested='abstract-lift'),
           dict(family='S',pair_strata=10,orientation='opposite-circle-order',requested='native84-inverse'),
           dict(family='T',pair_strata=10,orientation='opposite-circle-order',requested='abstract-lift'),
           dict(family='S',pair_strata=10,orientation='same-circle-order',requested='abstract-lift')]},
 'normal-araki-clock': {'facet_ids':['t364-quantitative-fullmetric-original-clock-entropy','t364-araki-normal-ancillary-clock-decay'],
  'source_sort':'ActualOriginalClockNormalStateArakiDomain', 'residual':'NativeEntropyPortOptimalConstantAndNonnormalExtension',
  'guards':'Actual full metric and original Thorin-integral clock; normal state/UCP; same omega E_R and finite D for informative bound',
  'cases':[dict(clock='actual-Thorin-integral',normal=True,D='finite',reference='omega-E_R',q='1',t0='3'),
           dict(clock='asinh-sqrt',normal=True,D='finite',reference='omega-E_R',q='1',t0='3'),
           dict(clock='actual-Thorin-integral',normal=False,D='finite',reference='omega-E_R',q='1',t0='3'),
           dict(clock='actual-Thorin-integral',normal=True,D='infinite-informative-request',reference='different-reference',q='1',t0='3')]},
 'beta-gem-selected': {'facet_ids':['t364-original-clock-dirichlet-gamma-realization','t364-original-selected-measure-Stein-characterization'],
  'source_sort':'ActualBeta1AlphaGEMTailSelectedInverseWeight', 'residual':'NativeOriginalLawFiniteFoxHAndGlobalProbabilityChart',
  'guards':'u>0 alpha=u/2, GEM not Beta(K,alpha) partial mass, p<1/2 and selected inverse-weight integrability',
  'cases':[dict(alpha='1',p='1/4',sticks=2,partial_mass='GEM',selected_inverse_weight='finite'),
           dict(alpha='1',p='1/4',sticks=2,partial_mass='Beta(K,alpha)',selected_inverse_weight='finite'),
           dict(alpha='1',p='1/2',sticks=2,partial_mass='GEM',selected_inverse_weight='finite'),
           dict(alpha='1',p='1/4',sticks=2,partial_mass='GEM',selected_inverse_weight='unknown')]},
 'orientation-paired-nambu': {'facet_ids':['t364-global-orientation-density-tensor','t364-ordered-nambu-matrix-hostiles'],
  'source_sort':'ScalarLocalizedOrientationLineSecondJets', 'residual':'CorrectedAllDimensionGrammarNativeObjectAndNoncommutingCoefficients',
  'guards':'Scalar real coefficients; pair two odd orientation blocks; positive density; input r+2 to output r',
  'cases':[dict(blocks=2,input_r=5,output_r=3,coefficient='scalar-real'),
           dict(blocks=1,input_r=5,output_r=3,coefficient='scalar-real'),
           dict(blocks=2,input_r=3,output_r=3,coefficient='scalar-real'),
           dict(blocks=2,input_r=5,output_r=3,coefficient='noncommuting')]},
 'unequal-full-cone': {'facet_ids':['T364-UNEQUAL-NONUNIFORM-FULL-CONE'],
  'source_sort':'LiteralThreeStarFull85UnequalRationalMarginals', 'residual':'Arbitrary84ThreeOrMoreStarsAllDegreePolynomialReceiver',
  'guards':'Nonnegative fourteen amplitudes; A+B>0; four phases in [0,1/2]; literal full retained receiver',
  'cases':[dict(A='1/8',B='1/4',D='1/16',receiver='literal324-486-85'),
           dict(A='-1/8',B='1/4',D='1/16',receiver='literal324-486-85'),
           dict(A='1/8',B='1/2',D='1/16',receiver='literal324-486-85'),
           dict(A='1/8',B='1/4',D='1/16',receiver='arbitrary84')]},
 'genuine-threecell-derived': {'facet_ids':['T364-HEIS-FULL-RESOLUTION-DERIVED-NATIVEGRAPH'],
  'source_sort':'ActualCellularShearIntegralHeisenbergResolution', 'residual':'OriginalCubicalHigherCellAndCoefficientCorrectStandingMap',
  'guards':'Actual third attaching cell, central z, integral full group ring; Z-free is not R-flat',
  'cases':[dict(third_cell='actual-mapping-torus',ring='Z-Heis',central='z',derived='retain',N=2),
           dict(third_cell='Fox-only',ring='Z-Heis',central='z',derived='retain',N=2),
           dict(third_cell='actual-mapping-torus',ring='Z-Heis',central='y',derived='retain',N=2),
           dict(third_cell='actual-mapping-torus',ring='Z-Heis',central='z',derived='erase-as-Z-free',N=2)]},
 'admitted-history-local-prism': {'facet_ids':['T364-ADMITTED-HISTORY-PRISM-FLOOR-METRIC'],
  'source_sort':'ActualAdmittedHistorySelectedBranchSingularPrism', 'residual':'InitializedEncodingAllBoxesFloorsSeamsNativeForceObserver',
  'guards':'Actual history admission, local selected prism, finite-horizon precision and freely chosen force; no initialized reachability claim',
  'cases':[dict(history_admitted=True,scope='selected-local-branch',force='chosen-from-flow',precision='finite-horizon'),
           dict(history_admitted=False,scope='selected-local-branch',force='chosen-from-flow',precision='finite-horizon'),
           dict(history_admitted=True,scope='simultaneous-all-boxes',force='chosen-from-flow',precision='finite-horizon'),
           dict(history_admitted=True,scope='selected-local-branch',force='prescribed-unforced',precision='all-time')]},
 'real-unital-eml-germ': {'facet_ids':['T364-EML-RAWTHREEJET-GERM-UNITAL'],
  'source_sort':'PositiveRealNamedPrimitiveDeclaredDerivativeOperations', 'residual':'NativePrimitiveGlobalEMLClassificationAndIndependentFullUnitalHSIProof',
  'guards':'Positive real branch, declared operations, a!=0 for log recovery; infinite analytic germ versus finite jet quotient',
  'cases':[dict(a='1',b='3',c='1/2',C='2',receiver='positive-real-analytic-germ',requested='log-recovery'),
           dict(a='0',b='3',c='1/2',C='2',receiver='positive-real-analytic-germ',requested='log-recovery'),
           dict(a='1',b='3',c='1/2',C='2',receiver='finite-jet-derivative-quotient',requested='log-recovery'),
           dict(a='1',b='3',c='1/2',C='2',receiver='positive-real-analytic-germ',requested='full-unital-Wilkie-proof')]},
}


def packets():
    result=[]
    for f,spec in FAMILIES.items():
        for operands in spec['cases']:
            ast=dict(op='bounded-typed-guard-shadow',family=f,operands=operands,native_realization=False,source_card_cast=False,automatic_promotions=0)
            result.append(dict(action_id=digest(ast),canonical_action_ast=ast,mathematical_family=f,
                source_sort=spec['source_sort'],target_sort='UsefulPartialOrExactGuardAbstention',
                retained_guards=spec['guards'],residual_ast=dict(op='unsupplied-receiver-map',sort=spec['residual']),
                root_family_ids=spec['facet_ids'],training_eligible=False))
    assert len(result)==len({r['action_id']for r in result})==40
    return result


def ingress_score(action):
    # Only literal supplied ingress tokens. No checker/adjudication/proof outputs.
    x=action['canonical_action_ast']['operands']
    preferred={'Q','K','named-X','H9','actual-Y','Hermite','S','opposite-circle-order','abstract-lift',
               'actual-Thorin-integral','finite','omega-E_R','GEM','scalar-real','literal324-486-85',
               'actual-mapping-torus','Z-Heis','z','retain','selected-local-branch','chosen-from-flow',
               'finite-horizon','positive-real-analytic-germ','log-recovery'}
    return sum(v is True or (type(v)is str and v in preferred) for v in x.values())

def orders(actions,heldout=None):
    return {'symbolic-canonical':[a['action_id']for a in sorted(actions,key=lambda a:canonical(a['canonical_action_ast']))],
            'typed-ingress-ranking':[a['action_id']for a in sorted(actions,key=lambda a:(-(0 if a['mathematical_family']==heldout else ingress_score(a)),canonical(a['canonical_action_ast'])))]}

def freeze():
    paths=[SCRIPT,'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','benchmark-halo-protocol.md',
           'campaign-code/theory364/blind/freeze-manifest.json',PRE,
           'campaign-code/theory364/discovery-prep/sealed-v1/execution-coverage-v1.json',
           'campaign-code/theory364/discovery-prep/prospective-portfolio-v1.json',
           'campaign-code/theory364/geometry/manifest-v2.json','campaign-code/theory364/rdic-density/manifest-v2.json',
           'campaign-code/theory364/work2-fold/recorder-history-prism-metric-v1.json',
           'campaign-code/theory364/trajectory/questions-actions-freeze-v1.json']
    receipt=read(PRE); assert receipt['status']=='PASS' and receipt['request_count']==146
    actions=packets()
    plan=dict(schema='Theory364FrozenTrajectoryActions-v5',created_utc=datetime.now(timezone.utc).isoformat(),
        baseline_commit=BASELINE,pins={p:pin(p)for p in paths},actions=actions,orders=orders(actions),
        whole_family_holdout_orders={f:orders(actions,f)for f in FAMILIES},family_count=10,
        feature_masks=MASKS,ranking_features='Literal AST/declared ingress only; unfitted finite-ranking diagnostic',
        checker_budget_per_arm=40,checker_calls_before_freeze=0,native_constructor_calls=0,
        root_labels_visible_to_ranker=False,mathematical_design_conditioned_on_advisory_guards=True,
        current_activation_and_complete_watched_receipt_required_before_checks=True,automatic_promotions=0)
    planref=write('questions-actions-freeze-v5.json',plan)
    write('prepared-v5.json',dict(schema='Theory364TrajectoryPrepared-v5',plan=planref,actions=40,orders=2,
        expected_prospective_actual_queries=146,postchange_actual_queries='All full-branch checkpoints from completed root receipt',
        local_guard_checks_executed=0,source_queries_executed=0,training_performed=False,automatic_promotions=0,
        companion_grouping={'tensor_rank3750_and_pair_products7500':'one graph-Hodge family',
            'unequal159_vertices_24new_135inputs':'one unequal-cone family', 'GEM105':'one law family',
            'all_recorder_rows':'one history/prism family'},effective_independent_training_samples=0))
    print(canonical(dict(prepared=True,frozen_actions=40,rank_orders=2,guard_checks=0)))


def need(condition,message):
    if not condition: raise ValueError(message)
def finite_check(ast):
    need(ast['op']=='bounded-typed-guard-shadow'and ast['native_realization']is False and ast['source_card_cast']is False and ast['automatic_promotions']==0,'shadow authority boundary')
    f,x=ast['family'],ast['operands']
    if f=='cm-graph-hodge':
        need(x['carrier']=='named-X'and x['cycle_field']=='K'and x['coefficient']=='Q'and x['target_coefficients']is True,'Named isotypic CM receiver, supplied rational coefficients and separate K-defined cycle guard')
        need(x['slots']==2*x['m'],'balanced tensor slots/cohomological grading retained')
        return dict(rational_middle_rank=comb(2*x['m'],x['m'])*5**(2*x['m']),cycle_basefield='K',coefficient_field='Q',Chow_dimension_computed=False,standing_target_map=False)
    if f=='hermite-H9':
        need(x==dict(group='H9',ring='Q',receiver='actual-Y',correction='Hermite'),'Actual H9 on Y and rational corrected projector required; G81/integral/raw-average cast rejected')
        # Hermite P2 evaluated exactly in Q[e]/(e^2), separately from written P4369.
        import sympy as S
        e=S.Symbol('e');P=lambda t:3*t*t-2*t*t*t
        need(S.rem(P(e),e**2,e)==0 and S.rem(P(1+e)-1,e**2,e)==0,'Hermite finite-shadow boundary identity')
        return dict(finite_shadow_nilpotence=2,endpoint_jets_killed=True,actual_written_nilpotence_replayed=False,integral_averaging=False)
    if f=='all-S-affine':
        need(x==dict(family='S',pair_strata=10,orientation='opposite-circle-order',requested='abstract-lift'),'All S joint strata and reversed circle orientation; abstract lift scope only')
        return dict(joint_pair_boundary=[1,-1],opposite_pair_coefficients=[1,1],exact_boundary_sum=1-1,native84_inverse=False,T_vertex_strata_supplied=False)
    if f=='normal-araki-clock':
        need(x['clock']=='actual-Thorin-integral'and x['normal']is True and x['D']=='finite'and x['reference']=='omega-E_R','Actual clock, normal spatial state, same expectation reference and finite informative Araki D')
        need(Q(x['q'])>0 and Q(x['t0'])>0,'positive heat/clock parameters')
        return dict(positive_parameters=True,original_clock_replaced=False,finite_initial_D=True,normal_state_guard=True,analytic_entropy_proof_executed=False,nonnormal_extension=False)
    if f=='beta-gem-selected':
        alpha,p=Q(x['alpha']),Q(x['p']);need(alpha>0 and 0<p<Q(1,2),'literal open heavy-tail moment range')
        need(x['partial_mass']=='GEM'and x['selected_inverse_weight']=='finite','Actual GEM stick mass and selected inverse-weight guard')
        need(type(x['sticks'])is int and x['sticks']>0,'positive finite stick budget')
        return dict(expected_remaining_mass=str((alpha/(alpha+1))**x['sticks']),fractional_tail_ratio=str(alpha/(alpha+p)),false_Beta_mass_remaining_at_alpha1_K2='1/3',infinite_first_moment_erased=False,infinite_law_sampler_executed=False)
    if f=='orientation-paired-nambu':
        need(x['coefficient']=='scalar-real'and x['blocks']==2,'Pair orientation-line blocks over scalar real coefficients')
        need(x['input_r']>=x['output_r']+2,'second-jet precision loss retained')
        return dict(orientation_parity=(-1)**x['blocks'],paired_global_orientation_free=True,input_output_precision=[x['input_r'],x['output_r']],native_categorical_arrow=False)
    if f=='unequal-full-cone':
        A,B,D=(Q(x[k])for k in ('A','B','D'));need(A>=0 and B>=0 and A+B>0,'nonnegative nonzero star masses')
        need(all(0<=v<=Q(1,2)for v in (A,B,A-D,B+D)),'all four centered phase guards')
        need(x['receiver']=='literal324-486-85','literal full native equation receiver; no arbitrary84 cast')
        return dict(formula_shadow=str(max(A/8,B/8,(A-D)/14,(B+D)/14)),whole159_vertex_proofs_replayed=False,full_raw_f_h0_J0_inferred=False,broader_radius_parent_closed=False)
    if f=='genuine-threecell-derived':
        need(x['third_cell']=='actual-mapping-torus'and x['ring']=='Z-Heis'and x['central']=='z'and x['derived']=='retain','Actual third cell/integral central coefficient required; Z-free does not authorize R-flatness')
        N=x['N'];need(type(N)is int and N>=0,'bounded PBW shadow degree')
        count=sum(i+j+2*k==N for i in range(N+1)for j in range(N+1)for k in range(N+1))
        return dict(top_weight_symbol_rank=count,N=N,full_resolution_proof_replayed=False,original_cubical_third_cell_supplied=False,derived_higher_homology_erased=False)
    if f=='admitted-history-local-prism':
        need(x==dict(history_admitted=True,scope='selected-local-branch',force='chosen-from-flow',precision='finite-horizon'),'Actual admission/local prism/chosen force/finite horizon; no reachability, global-box or unforced cast')
        mul=lambda a,b:(a[0]+b[0],a[1]+b[1],a[2]+b[2]+a[0]*b[1])
        def product(word):
            p=(0,0,0)
            for d in word:p=mul(p,((1,0,0),(0,1,0))[int(d)])
            return p
        a,b='0110','1001';code=lambda w:sum((int(v)+2)*49**i for i,v in enumerate(w))
        need(product(a)==product(b)==(2,2,2)and code(a)!=code(b),'positive-history collision check')
        recorded=read('campaign-code/theory364/work2-fold/recorder-history-prism-metric-v1.json')['positive_history_pair']
        actual_codes=[Q(v)for v in recorded['right_codes']]
        need(actual_codes[0]!=actual_codes[1]and actual_codes[0]-actual_codes[1]==Q(recorded['code_difference']),'actual admitted-code receipt arithmetic')
        return dict(Heis_products=list(product(a)),shadow_word_codes=[code(a),code(b)],actual_right_codes=[str(v)for v in actual_codes],actual_code_difference=recorded['code_difference'],actual_fixture=pin('campaign-code/theory364/work2-fold/recorder-history-prism-metric-v1.json'),metric_diagonal=['1/2401','2401','1'],determinant='1',is_Euclidean_isometry=False,initialized_reachability_claimed=False,full_prism_replayed=False)
    if f=='real-unital-eml-germ':
        a,b,c,C=(Q(x[k])for k in ('a','b','c','C'));need(C>0 and a!=0,'positive real coefficient and nonzero a for log recovery')
        need(x['receiver']=='positive-real-analytic-germ'and x['requested']=='log-recovery','Declared analytic operation domain; finite-jet quotient and source full-HSI proof casts rejected')
        l1,l2,l3=a+b+c,a-b,-a+2*b;aa,bb=2*l2+l3,l2+l3;cc=l1-aa-bb
        need((aa,bb,cc)==(a,b,c),'normalized third-jet coefficient reconstruction')
        return dict(recovered_a_b_c=[str(v)for v in (aa,bb,cc)],raw_third_jet_formula_shadow=True,global_operations_inferred=False,source_unital_Wilkie_proved=False)
    raise ValueError('unavailable typed action')


def state(context,ast,residual,guards,budget):
    return dict(**context,current_ast=ast,residual_ast=residual,native_realization_debt=residual,
                retained_guards=guards,remaining_checker_budget=budget,derivation_digest=digest(ast),automatic_promotions=0)
def event(context,ast,residual,guards,feedback,checker):
    before=state(context,dict(op='frozen-request'),residual,guards,checker.get('budget',0))
    after=state(context,ast,residual,guards,0);after['feedback_digest']=digest(feedback)
    return dict(state_before=before,state_before_sha256=digest(before),action=ast,checker_request=checker,
                feedback=feedback,state_after=after,state_after_sha256=digest(after))


def source_records(context,receipt_path,origin):
    receipt=read(receipt_path);need(receipt['status']=='PASS','incomplete actual source receipt')
    rows=receipt['requests'];need(len(rows)==receipt['request_count'],'incomplete actual request list')
    if origin=='prospective':
        frozen=read('campaign-code/theory364/discovery-prep/prospective-portfolio-v1.json');expected={p['request_id']:p for p in frozen['requests']}
        need(pin(frozen['baseline_configuration']['path'])==frozen['baseline_configuration'],'historical configuration byte drift')
        prefreeze=read(receipt['freeze']['path']);need(prefreeze['current_configuration']==frozen['baseline_configuration'],'prospective execution configuration differs from frozen portfolio')
    else:
        frozen=read('campaign-code/theory364/postchange/freeze.json');expected={p['id']:p for p in frozen['requests']}
        need(pin(frozen['configuration']['path'])==frozen['configuration'],'postchange frozen configuration byte drift')
    need(len(expected)==len(rows),'frozen request denominator differs from execution receipt')
    need({r.get('request_id',r.get('id'))for r in rows}==set(expected),'actual request IDs differ from frozen request set')
    if origin=='prospective':need(len(rows)==146 and receipt['new_public_source_calls']==146,'all146 prospective actual queries required')
    else:need(receipt['uncaptured_branches']==0 and receipt['fresh_root_query_calls']==len(rows),'all actual postchange branches required')
    result=[]
    for row in rows:
        rawref={k:row['raw'][k]for k in ('path','bytes','sha256')};need(pin(rawref['path'])==rawref,'changed source raw output')
        raw=read(rawref['path']);proposal=raw.get('frozen_proposal',raw.get('request',{}))
        output=raw.get('actual_query',raw.get('result'));error=raw.get('error')
        rid=proposal.get('request_id',proposal.get('id'))
        need(proposal==expected[rid]and rid==row.get('request_id',row.get('id')),'frozen request/raw/receipt projection mismatch')
        need(row['query']==proposal['query']and row['kind']==proposal['kind']and row['parents']==proposal.get('target_parent_ids',proposal.get('parents',[])),'raw/receipt query kind or parent mismatch')
        if origin=='prospective':need(row['frozen_proposal_sha256']==digest(proposal),'prospective proposal hash changed')
        parents=proposal.get('target_parent_ids',proposal.get('parents',[]));question=proposal['query']
        ast=dict(op='guarded-source-retrieval',question=question,limit_per_arm=proposal.get('limit_per_arm',4),explicit_intent=proposal.get('explicit_intent_arguments',{}))
        residual=dict(op='unsupplied-receiver-map',parents=sorted(parents))
        feedback=dict(actual_output=rawref,result_sha256=digest(output),captured_error=error,branch_captured=True,
            exact_context=raw.get('exact_context'),native_checker_calls=0,source_card_cast=False)
        branch='returned-full-portfolio'if output is not None else'bounded-literal-intent-rejection'
        if origin=='postchange':need(row['status']==branch and row['source_query_branch_captured']is True and raw['source_query_branch_captured']is True,'postchange row/raw branch status mismatch')
        if output is not None:need(output['automatic_promotions']==0,'source automatic promotion')
        else:need(error and error['reason']in ('declared-intent-not-visible','conflicting-declared-intent'),'unclassified missing source branch')
        record_context=dict(context,actual_source_origin=origin,actual_source_receipt=pin(receipt_path))
        if origin=='prospective':
            cfg=read('campaign-code/theory364/discovery-prep/prospective-portfolio-v1.json')['baseline_configuration']
            need(pin(cfg['path'])==cfg,'prospective baseline configuration pin changed')
            actual_cfg=read(cfg['path'])
            prior_pins=read('campaign-code/theory364/blind/attempt-v2/raw/backend-pins.json')['pins']
            for k in ('atlas','grammar','coordinates'):need(pin(actual_cfg['data'][k])['sha256']==prior_pins[actual_cfg['data'][k]],'historical context data byte drift')
            record_context.update({k:pin(actual_cfg['data'][k])for k in ('atlas','grammar','coordinates')})
            record_context.update(actual_backend=actual_cfg['backend'],visible_slice='Frozen pre364 Source view')
        result.append(dict(schema='AtlasTrajectory-v1',trajectory_id=digest(dict(origin=origin,request=proposal.get('request_id',proposal.get('id')),ast=ast)),
            **record_context,origin_class='actual-captured-source-'+origin,mathematical_family='question-parent-set:'+digest(sorted(parents)),
            parent_families=parents,request_id=proposal.get('request_id',proposal.get('id')),request_kind=proposal['kind'],
            canonical_construction_ast=ast,source_sort='FrozenGuardedQuestion',target_sort='SourcePortfolioOrLiteralIntentGuard',
            steps=[event(record_context,ast,residual,dict(source_card_executable=False),feedback,dict(kind='captured-Source-only',budget=0))],
            terminal_class='conditional',source_branch_status=branch,full_source_branch_captured=True,
            full_context=raw.get('full_context',proposal.get('full_context')),provenance=dict(proposal=proposal,actual_output=rawref),
            authority_before='guarded question',authority_after='Captured source-scoped output or exact literal-intent rejection only',
            blindness=False,retrieval=True,model=None,training_eligible=False,automatic_promotions=0,
            reopening_conditions=['changed guarded producer','changed receiver','changed source visibility or budget']))
    return result


def execute():
    plan=read(str((OUT/'questions-actions-freeze-v5.json').relative_to(ROOT)))
    for r in plan['pins'].values():need(pin(r['path'])==r,'changed frozen input: '+r['path'])
    post=read(POST);need(post['status']=='PASS'and post['uncaptured_branches']==0,'root watched receipt incomplete')
    config=read('search-current.json');need(config['backend'].startswith('theory364_live_search_current'),'actual current364 activation required')
    need(config['backend']==post['actual_backend'],'current backend does not match watched receipt')
    need((ROOT/'search-current.json').read_bytes()==(ROOT/'theory364-search-current-v1.json').read_bytes(),'current configuration alias drift')
    pub=read('theory364-publication.json');need(pub['automatic_promotions']==0,'publication boundary')
    root_paths=['theory364-main-integration.md','theory364-commitment-adjudication-v1.json','theory364-publication.json','theory364-publication-spec.json',POST,'campaign-code/theory364/postchange/freeze.json']
    execution=write('execution-freeze-v5.json',dict(schema='Theory364TrajectoryExecutionFreeze-v5',plan=pin(OUT/'questions-actions-freeze-v5.json'),
        root_inputs=[pin(p)for p in root_paths],all_postchange_outputs=[pin(r['raw']['path'])for r in post['requests']],
        current_configuration=pin('search-current.json'),current_manual=pin('search-manual.md'),native_checker_calls=0,guard_calls_before_execution=0,automatic_promotions=0))
    context=dict(campaign='Theory364',frozen_commit=BASELINE,actual_backend=config['backend'],
        observed_commit=subprocess.run(['git','rev-parse','HEAD'],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip(),
        **{k:pin(config['data'][k])for k in ('atlas','grammar','coordinates')},benchmark=pin('benchmark-clients/manifest.json'),
        environment=pin(SCRIPT),visible_slice='Root-published written receivers and actual complete source checkpoints')
    sources=source_records(context,PRE,'prospective')+source_records(context,POST,'postchange')
    proof_specs=[('deck-Chow-matrix','geometry','geometry/proofs/deck-matrix-chow-proof-v1.md'),
      ('Hermite-H9','geometry','geometry/proofs/equivariant-hermite-chow-proof-v1.md'),
      ('graph-Hodge-tensors','geometry','geometry/proofs/graph-tensor-compiler-proof-v1.md'),
      ('all-S-affine-lifts','geometry','geometry/proofs/joint-intersection-affine-lift-proof-v1.md'),
      ('normal-original-clock-entropy','rdic-density','rdic-density/quantitative-heat-normal-state-proof-v1.md'),
      ('original-clock-GEM-Stein','rdic-density','rdic-density/original-clock-density-Mellin-Stein-proof-v1.md'),
      ('orientation-paired-density','rdic-density','rdic-density/global-orientation-Nambu-proof-v1.md'),
      ('unequal-full-cone','work2-fold','work2-fold/advisory-proof-v1.md'),
      ('genuine-threecell-derived','work2-fold','work2-fold/advisory-proof-v1.md'),
      ('admitted-history-local-prism','work2-fold','work2-fold/advisory-proof-v1.md'),
      ('real-unital-eml-germ','work2-fold','work2-fold/advisory-proof-v1.md')]
    root_adjud=read('theory364-commitment-adjudication-v1.json');proofs=[]
    for family,directory,proof in proof_specs:
        ast=dict(op='root-recorded-written-family',family=family,native_executable=False)
        residual=dict(op='remaining-root-local-and-parent-obligations',root_adjudication=pin('theory364-commitment-adjudication-v1.json'))
        feedback=dict(root_integration=pin('theory364-main-integration.md'),root_adjudication=pin('theory364-commitment-adjudication-v1.json'),
            written_proof=pin('campaign-code/theory364/'+proof),root_labels_lossless_reference=dict(manifest=pin('theory364-commitment-adjudication-v1.json'),json_pointer='',record_canonical_sha256=digest(root_adjud)),
            proof_replayed_here=False,exporter_promotion=False)
        proofs.append(dict(schema='AtlasTrajectory-v1',trajectory_id=digest(ast),**context,origin_class='root-published-written-family',
            mathematical_family=family,dependency_group=directory,canonical_construction_ast=ast,
            source_sort='SuppliedActualReceiverAndImportedFoundations',target_sort='RootAdjudicatedScopedWrittenFamily',
            steps=[event(context,ast,residual,dict(native_port=False,parent_closed=False),feedback,dict(kind='root-written-evidence-export',budget=0))],
            terminal_class='conditional',authority_before='advisory family',authority_after='Exact root labels retained; no exporter authority change',
            training_eligible=False,model=None,independent_mathematical_family_increment=0,automatic_promotions=0,
            companion_independent_sample_increment=0,reopening_conditions=['Unresolved exact operands in preserved root adjudication']))
    actions={a['action_id']:a for a in plan['actions']};transcripts={};metrics={}
    for arm,order in plan['orders'].items():
        calls=[]
        for aid in order:
            a=actions[aid]
            try:output=finite_check(a['canonical_action_ast']);accepted=True;reason=None
            except ValueError as e:output=None;accepted=False;reason=str(e)
            feedback=dict(accepted=accepted,output=output,reason=reason,authority='Exact bounded shadow/guard only',native_constructor_calls=0)
            calls.append(dict(action_id=aid,family=a['mathematical_family'],feedback=feedback,terminal_class='useful-partial'if accepted else'invalid'))
        transcripts[arm]=calls
        metrics[arm]=dict(charged_checker_budget=40,actual_local_guard_calls=40,accepted=sum(r['feedback']['accepted']for r in calls),
            rejected=sum(not r['feedback']['accepted']for r in calls),calls_to_first_useful_partial=next((i+1 for i,r in enumerate(calls)if r['feedback']['accepted']),None),
            complete_native_routes=0,guard_retention=True,learned_metric=None)
    cached={r['action_id']:r for r in transcripts['symbolic-canonical']}
    need({r['action_id']:r['feedback']for r in transcripts['typed-ingress-ranking']}=={k:v['feedback']for k,v in cached.items()},'deterministic guard discrepancy')
    finite=[]
    for aid,a in actions.items():
        call=cached[aid];ast=a['canonical_action_ast'];feedback=call['feedback']
        finite.append(dict(schema='AtlasTrajectory-v1',trajectory_id=aid,**context,origin_class='fresh-bounded-guard-shadow',
            mathematical_family=a['mathematical_family'],canonical_construction_ast=ast,source_sort=a['source_sort'],target_sort=a['target_sort'],
            steps=[event(context,ast,a['residual_ast'],a['retained_guards'],feedback,dict(kind='exact-finite-guard',budget=1))],
            terminal_class=call['terminal_class'],authority_before='frozen proposal',authority_after='bounded exact computational shadow only',
            root_receiver_local_labels=pin('theory364-commitment-adjudication-v1.json'),training_eligible=False,model=None,native_realization=False,
            reopening_conditions=[a['residual_ast']['sort']],automatic_promotions=0))
    records=sources+proofs+finite
    aliases={'cm-graph-hodge':'graph-Hodge-tensors','hermite-H9':'Hermite-H9','all-S-affine':'all-S-affine-lifts','normal-araki-clock':'normal-original-clock-entropy','beta-gem-selected':'original-clock-GEM-Stein','orientation-paired-nambu':'orientation-paired-density'}
    crosswalk={}
    for r in records:
        r['initial_interfaces']=dict(source=r['source_sort'],target=r['target_sort'])
        r['dependency_partial_order']=dict(nodes=['frozen-context','typed-action','bounded-feedback'],edges=[['frozen-context','typed-action'],['typed-action','bounded-feedback']],executable_native_route=False)
        family=aliases.get(r['mathematical_family'],r['mathematical_family'])
        r['canonical_family_group']=family;crosswalk.setdefault(family,[]).append(r['trajectory_id'])
    need(len({r['trajectory_id']for r in records})==len(records),'trajectory identity collision')
    dataset=OUT/'canonical-trajectories-v1.jsonl';need(not dataset.exists(),'append-only dataset exists')
    dataset.write_text(''.join(canonical(r)+'\n'for r in records))
    transcripts_ref=write('finite-checker-transcripts-v1.json',dict(schema='Theory364FiniteGuardTranscripts-v1',arms=transcripts,actual_local_guard_calls=80,native_checker_calls=0,automatic_promotions=0))
    holdouts={}
    for family,arms in plan['whole_family_holdout_orders'].items():
        holdouts[family]={}
        for arm,order in arms.items():
            values=[cached[aid]for aid in order]
            holdouts[family][arm]=dict(charged_checker_budget=40,new_checker_calls=0,accepted=sum(r['feedback']['accepted']for r in values),
                calls_to_first_heldout_partial=next((i+1 for i,r in enumerate(values)if r['family']==family and r['feedback']['accepted']),None),
                family_masked_in_ranking_templates=True,learned_generalization_metric=None,scope='Cached deterministic order diagnostic')
    evaluation=write('evaluation-v1.json',dict(schema='Theory364TrajectoryEvaluation-v1',arms=metrics,equal_checker_budget_per_arm=40,
        actual_fresh_local_guard_calls=80,native_checker_calls=0,whole_lineage_holdouts=holdouts,
        temporal_holdout=dict(prospective_actual_events=146,postchange_actual_events=post['request_count'],training_on_current_campaign=False,learned_metric=None),
        hostile_abstention=dict(all_guard_rejections_retained=True,unknown_sources_are_not_negative_labels=True),
        leakage_audit=dict(features_masked=MASKS,outcomes_used_for_ranking=False,source_repeats_grouped=True,companion_sample_increment=0),
        effective_independent_training_samples=0,fitted_model=None,training_performed=False,weights_created=False,confidence_claims=False,
        readiness_gate='closed: no fit, no learned holdout gain/calibration, no independently eligible training samples',automatic_promotions=0))
    groups=write('family-groups-v1.json',dict(schema='Theory364TrajectoryFamilyGroups-v1',source_events=len(sources),prospective146=146,
        postchange_full_branch_events=post['request_count'],uncaptured_branches=0,proof_families=11,finite_action_records=40,
        companion_groups=dict(graph_Hodge=dict(middle_tensor_rank=3750,pair_product_candidates=7500,family_count=1),
          unequal_cone=dict(total_vertices=159,new_vertices=24,retained_inputs=135,family_count=1),
          GEM=dict(moment_controls=105,family_count=1),recorder=dict(all_rows_grouped=True,family_count=1)),
        trajectory_to_family_crosswalk=crosswalk,all_records_crosswalked_once=True,written_record_groups=11,independent_training_families=0,
        effective_independent_training_samples=0,raw_receipt_count_is_effective_sample_size=False,automatic_promotions=0))
    card=write('model-card-v1.json',dict(schema='Theory364UnfittedRankingModelCard-v1',policy='Unfitted symbolic canonical and literal ingress order',
        records=len(records),source_events=len(sources),proof_families=11,finite_actions=40,groups=groups,evaluation=evaluation,
        canonicalization=dict(serialization_order_quotiented=True,global_addresses_excluded_from_action_hash=True,
          alpha_binders_in_finite_actions=0,uncertified_commuting_orders_quotiented=False),
        rank_design_conditioned_on_advisory_guards=True,first_origin_discovery_claim=False,effective_independent_training_samples=0,
        training_performed=False,fitted_model=None,weights_created=False,return_conditioned_training=False,reinforcement_training=False,
        readiness='closed',confidence_gain_claimed=False,automatic_promotions=0))
    manifest=write('manifest-v1.json',dict(schema='Theory364TrajectoryManifest-v1',dataset=pin(dataset),records=len(records),
        source_events=len(sources),prospective_actual_events=146,postchange_actual_events=post['request_count'],full_branch_capture=True,
        proof_families=11,finite_actions=40,execution_freeze=execution,frozen_plan=pin(OUT/'questions-actions-freeze-v5.json'),
        transcripts=transcripts_ref,evaluation=evaluation,family_groups=groups,model_card=card,
        effective_independent_training_samples=0,local_guard_calls=80,native_checker_calls=0,source_queries_replayed=0,
        training_performed=False,weights_created=False,atlas_mutated=False,python=platform.python_version(),automatic_promotions=0))
    print(canonical(dict(manifest=manifest,records=len(records),prospective=146,postchange=post['request_count'],guard_calls=80,native_checker_calls=0)))

if __name__=='__main__':
    if sys.argv[1:]==['freeze']:freeze()
    elif sys.argv[1:]==['execute']:execute()
    else:raise SystemExit('freeze | execute')
