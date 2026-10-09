"""New Theory365 finite actions: fresh exact guards, no Source/model/promotion.

The written proofs and old receipt families are pinned, never replayed here.
Both transparent rankers receive identical charged local-checker budgets.
Whole-family and temporal orders are frozen before their fresh executions.
"""
from copy import deepcopy
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
import importlib.util, json, platform, subprocess, sys

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASELINE = 'f327d1b241c78a07a5a02bc30fb1e30521afd296'
AUTHOR = 'campaign-code/theory365/clock-object/exact_local_ports.py'
MASKS = ['claim/work/facet IDs', 'filenames/addresses', 'proof/checker outcomes',
         'source authority', 'benchmark verdicts', 'successor prose', 'root labels']


def canon(v): return json.dumps(v, sort_keys=True, separators=(',', ':'), allow_nan=False)
def digest(v): return sha256(canon(v).encode()).hexdigest()
def ref(p):
    p = Path(p); p = p if p.is_absolute() else ROOT / p
    b = p.read_bytes()
    return {'path': str(p.relative_to(ROOT)), 'bytes': len(b), 'sha256': sha256(b).hexdigest()}
def read(p): return json.loads((ROOT / p).read_text())
def write(name, v):
    p = OUT / name
    if p.exists(): raise ValueError('append-only output exists: ' + str(p))
    p.write_text(json.dumps(v, indent=2, sort_keys=True, allow_nan=False)+'\n')
    return ref(p)
def need(v, reason):
    if not v: raise ValueError(reason)
def serial(v):
    if isinstance(v, Q): return str(v)
    if isinstance(v, list): return [serial(x) for x in v]
    if isinstance(v, dict): return {k: serial(x) for k,x in v.items()}
    return v


FAMILIES = {
 'clock-marked': dict(source='PositiveMarkedGammaGEMState', target='MarkedGEMMapMetricArithmetic365',
   proof='campaign-code/theory365/clock-object/tv-sampling-channel-proof-v1.md',
   residual='NativeProbabilityCompletionAndOriginalComplexPolyMap', lineage='clock-object',
   cases=[dict(mode='marked_sampling',coefficient='Q',orientation='positive',clock='original',source_cast=False),
          dict(mode='marked_sampling',coefficient='Z',orientation='positive',clock='original',source_cast=False),
          dict(mode='marked_sampling',coefficient='Q',orientation='negative',clock='original',source_cast=False),
          dict(mode='marked_sampling',coefficient='Q',orientation='positive',clock='replacement',source_cast=True)]),
 'graph-metric': dict(source='ActualThreeUnitCirclePhases', target='OriginalGraphLocalMetricArithmetic365',
   proof='campaign-code/theory365/clock-object/fullmetric-variational-upper-proof-v1.md',
   residual='GlobalMarkedMetricQuadratureNativeHeatComparison', lineage='clock-object',
   cases=[dict(mode='graph_metric',coefficient='Q',r='1/12',branches=[0,1,2],clock='original'),
          dict(mode='graph_metric',coefficient='Q',r='1/3',branches=[0,1,2],clock='original'),
          dict(mode='graph_metric',coefficient='Q',r='1/12',branches=[0,1,3],clock='original'),
          dict(mode='graph_metric',coefficient='Q',r='1/12',branches=[0,1,2],clock='replacement')]),
 'clock-variational': dict(source='ActualAffineFourGeneratorMetricCeiling',target='OriginalClockVariationalArguments365',
   proof='campaign-code/theory365/clock-object/fullmetric-variational-upper-proof-v1.md',
   residual='OptimalConstantsGlobalQuadratureAndNativeEntropyPort', lineage='clock-object',
   cases=[dict(mode='variational_arguments',coefficient='Q',q='2/5',r='1/12',deck='affine4',clock='original'),
          dict(mode='variational_arguments',coefficient='Q',q='2/5',r='1/12',deck='projective',clock='original'),
          dict(mode='variational_arguments',coefficient='Q',q='0',r='1/12',deck='affine4',clock='original'),
          dict(mode='variational_arguments',coefficient='Q',q='2/5',r='1/12',deck='affine4',clock='replacement')]),
 'primitive-CM7': dict(source='ActualPrimitiveCM7ConjugateLabels',target='BalancedCM7PairTensorShadow',
   proof='campaign-code/theory365/geometry/proofs/primitive-cm7-graph-surface-proof-v1.md',
   residual='StandingTargetCorrespondenceAndIntegralPhysicalMarks',lineage='geometry',
   cases=[dict(labels=[1,6,2,5],type=[1,2,3],field='K7',target='actual-C7'),
          dict(labels=[1,1,2,5],type=[1,2,3],field='K7',target='actual-C7'),
          dict(labels=[1,6,2,5],type=[1,2,4],field='K7',target='actual-C7'),
          dict(labels=[1,6,2,5],type=[1,2,3],field='Q-defined-descent',target='standing329')]),
 'three-star': dict(source='Literal32448685UniformLeafMasses',target='SevenCutRadiusShadow',
   proof='campaign-code/theory365/higher-history/advisory-proof-v1.md',
   residual='ArbitraryNonuniform18AmplitudesAndPhaseFamily',lineage='higher-history',
   cases=[dict(masses=['1/6']*3,receiver='literal32448685',scope='uniform-six-leaves',cuts=7),
          dict(masses=['-1/6','1/6','1/6'],receiver='literal32448685',scope='uniform-six-leaves',cuts=7),
          dict(masses=['1/6']*3,receiver='literal32448685',scope='uniform-six-leaves',cuts=6),
          dict(masses=['1/6']*3,receiver='arbitrary84',scope='nonuniform18',cuts=7)]),
 'free-history': dict(source='CompletePositiveFreeWordExpansion',target='FaithfulFiniteWordShadow',
   proof='campaign-code/theory365/higher-history/advisory-proof-v1.md',
   residual='InitializedEncoderDecoderAndNativeCoherentObserver',lineage='higher-history',
   cases=[dict(word=[0,1,0,1],retained='complete',reachability='not-claimed'),
          dict(word=[0,1,0,1],retained='degree2',reachability='not-claimed'),
          dict(word=[0,1,0,1],retained='infinite-product',reachability='not-claimed'),
          dict(word=[0,1,0,1],retained='complete',reachability='initialized-universal')]),
 'wrap-two': dict(source='ActualFirstCircleIntegralFrontBackTwist',target='IntegralFirstCircleContractionShadow',
   proof='campaign-code/theory365/review/math/full-native-twist-reconstruction-v1.md',
   residual='BuildingGroupRepresentationAndNativeStandingMap',lineage='native-twist',
   cases=[dict(wrap=2,ring='Z',variance='cochain',receiver='auxiliary-tensor',claim='first-circle-inverse'),
          dict(wrap=1,ring='Z',variance='cochain',receiver='auxiliary-tensor',claim='first-circle-inverse'),
          dict(wrap=2,ring='Z',variance='chain',receiver='auxiliary-tensor',claim='first-circle-inverse'),
          dict(wrap=2,ring='Z',variance='cochain',receiver='original-no-C4',claim='all-degree-acyclic')]),
 'central-derived': dict(source='ActualHeisCentralCoverLaurentModule',target='RetainedCentralTorShadow',
   proof='campaign-code/theory365/higher-history/advisory-proof-v1.md',
   residual='OriginalCubicalFaithfulNativeMap',lineage='higher-history',
   cases=[dict(z=1,ring='Z[Tpm,Ypm]',third_cell='genuine',derived='retain'),
          dict(z=1,ring='Z[Tpm,Ypm]',third_cell='Fox-only',derived='retain'),
          dict(z=1,ring='Z[Tpm,Ypm]',third_cell='genuine',derived='erase-as-Z-free'),
          dict(z='Y',ring='Z[Tpm,Ypm]',third_cell='genuine',derived='retain')]),
 'CM7-Rees': dict(source='ActualCM7DependentTriplePoleFiltration',target='AllowedNormalMonomialReesShadow',
   proof='campaign-code/theory365/root/degeneration/CM7-triple-Rees-proof-v1.md',
   residual='IndependentValuationsLimitingMHSAndNativeTargetMap',lineage='degeneration',
   cases=[dict(a=3,b=1,degrees=[14,28,42],scales=[1,2,3],receiver='actual-C7',middle='retain-specialization'),
          dict(a=3,b=1,degrees=[12,28,42],scales=[1,2,3],receiver='actual-C7',middle='retain-specialization'),
          dict(a=3,b=1,degrees=[14,28,42],scales=[1,2,3],receiver='independent-rank3',middle='retain-specialization'),
          dict(a=3,b=1,degrees=[14,28,42],scales=[1,2,3],receiver='actual-C7',middle='smooth-middle-at-central')])}

# Clock arithmetic operations are grouped conservatively into one origin family.
# CM7 tensor and its Rees degeneration share an actual-curve dependency group.
ORIGIN_GROUPS = {'clock-object':['clock-marked','graph-metric','clock-variational'],
 'CM7-curve':['primitive-CM7','CM7-Rees'],
 'original-cubical':['three-star','wrap-two','central-derived'],
 'free-history':['free-history']}


def marked_goal():
    # Independent block inverse of J=[[m,w],[0,I]], not author output harvesting.
    m=Q(3,32); w=[Q(9,16),-Q(9,32)]
    J=[[m]+w,[Q(0),Q(1),Q(0)],[Q(0),Q(0),Q(1)]]
    H=[[m*m]+[m*t for t in w]]
    H += [[m*w[i]]+[Q(i==j)+w[i]*w[j] for j in range(2)] for i in range(2)]
    inv=[[(1+sum(t*t for t in w))/(m*m)]+[-t/m for t in w]]
    inv += [[-w[i]/m]+[Q(i==j) for j in range(2)] for i in range(2)]
    return serial(dict(output_sort='MarkedGEMMapMetricArithmetic365',alpha=Q(3,2),dimension=3,
     marks=[Q(1,2),Q(2)],scale=m,z=3*m,residual_stick_mass=Q(1,2),gradient=[Q(3,16),-Q(3,32)],
     jacobian=J,jacobian_determinant=m,metric=H,inverse_metric=inv,metric_determinant=m*m))


def graph_goal():
    # At phases (1,0), h=5/4, c=1/15. Sherman-Morrison: inverse I-ones/228.
    H=[[Q(i==j)+Q(1,225) for j in range(3)] for i in range(3)]
    inv=[[Q(i==j)-Q(1,228) for j in range(3)] for i in range(3)]
    return serial(dict(output_sort='OriginalGraphLocalMetricArithmetic365',epsilon_cubed=Q(1,12),
      phase=[[Q(1),Q(0)]]*3,theta_lift=[0,1,2],cover_sheet=1,h=[Q(5,4),Q(0)],
      c=[[Q(1,15),Q(0)]]*3,H=H,inverse_H=inv,metric_factor='4*pi^2',positive_volume_squared=Q(76,75),
      normalized_global_volume='requires actual integral Z'))


def variational_goal():
    return serial(dict(output_sort='OriginalClockVariationalArguments365',epsilon_cubed=Q(1,12),q=Q(2,5),
     C_squared=Q(1,27),volume_upper=Q(55,54),deck_marking='affine z1,z2,z3,z4 independent phase rotations',
     clock_arguments=[Q(11,5),Q(55,6)],entropy_prefactor=2,
     trial_functions=['cos(2*pi*theta1)','cos(6*pi*theta1)-actual_dm_mean'],
     interpretation='written proof needed; no optimal/eigenpair claim'))


def port_packet(o):
    clock='Psi(s)=1/2 integral_0^infinity exp(-x) log(1+3s/(4x^2)) dx' if o['clock']=='original' else 'asinh-sqrt'
    common=dict(coefficient=o['coefficient'],clock=clock,source_card_cast=o.get('source_cast',False))
    if o['mode']=='marked_sampling':
        return dict(common,kind='positive-marked-GEM-map',alpha='3/2',g=3,v=['1/2'],x=[2],
         state='independent Gamma(alpha,1); Beta(1,alpha) sticks; Exp(1) marks',orientation=o['orientation'],variance='coordinate pushforward'),marked_goal()
    if o['mode']=='graph_metric':
        return dict(common,kind='original-graph-local-metric',epsilon_cubed=o['r'],phase=[[1,0]]*3,
         phase_convention='exp(6*pi*i*theta); Arg in (-pi,pi]',theta_lift=o['branches'],cover_sheet=1),graph_goal()
    return dict(common,kind='original-clock-smooth-variational-ceiling',epsilon_cubed=o['r'],q=o['q'],
      rate_convention='I_Psi>=c*D_E; decay exp(-c*u)',deck_marking='affine z1,z2,z3,z4 independent phase rotations' if o['deck']=='affine4' else 'projective-three-generator'),variational_goal()


def magnus(word):
    p={():1}
    for x in word:
        nxt=dict(p)
        for w,c in p.items(): nxt[w+(x,)]=nxt.get(w+(x,),0)+c
        p=nxt
    return p


def local_check(action,author):
    family=action['family']; o=action['operands']
    if 'mode' in o:
        p,g=port_packet(o); result=getattr(author,o['mode'])(p,g)
        need(result['arithmetic']==g,'independent arithmetic goal disagreement')
        return dict(scope='fresh authored prototype call and independent exact goal',arithmetic=result['arithmetic'],
          analytic_proofs_executed=False,native_search_executor_used=False)
    if family=='primitive-CM7':
        need(o['type']==[1,2,3] and o['field']=='K7' and o['target']=='actual-C7','actual primitive CM type/field/target guard')
        lab=o['labels']; sums=[sum(1 if g*j%7 in o['type'] else -1 for j in lab) for g in range(1,7)]
        need(all(v==0 for v in sums),'every conjugate Hodge-sign sum must vanish')
        need(all(lab.count(j)==lab.count(7-j) for j in (1,2,3)),'actual opposite pair balance')
        return dict(conjugate_sign_sums=sums,pair_balance=True,standing_target_map=False)
    if family=='three-star':
        a=list(map(Q,o['masses']))
        need(len(a)==3 and all(v>=0 for v in a) and 0<sum(a)<=Q(1,2),'centered nonnegative three-mass domain')
        need(o['receiver']=='literal32448685' and o['scope']=='uniform-six-leaves' and o['cuts']==7,'literal full receiver, uniform leaves and all seven cuts')
        values=[a[0]/8,a[1]/8,a[2]/8,(a[0]+a[1])/14,(a[0]+a[2])/14,(a[1]+a[2])/14,sum(a)/18]
        need(max(values)==Q(1,36) and max(values[:6])<max(values),'new18face lower separator')
        return dict(radius=str(max(values)),seven_cut_values=list(map(str,values)),full_chain_constructor_replayed=False)
    if family=='free-history':
        need(o['retained']=='complete' and o['reachability']=='not-claimed','complete finite polynomial; no infinite product or initialized reachability cast')
        p=magnus(tuple(o['word'])); degree=max(map(len,p)); top=[w for w,c in p.items() if len(w)==degree]
        need(top==[tuple(o['word'])] and p[top[0]]==1,'unique top free word')
        return dict(reconstructed_word=list(top[0]),finite_only=True,native_observer_or_encoder=False)
    if family=='wrap-two':
        need(o==dict(wrap=2,ring='Z',variance='cochain',receiver='auxiliary-tensor',claim='first-circle-inverse'),'integral actual twist/variance/auxiliary receiver retained')
        A=[[-1,1,0],[0,-1,1],[2,0,-1]]; H=[[1,1,1],[2,1,1],[2,2,1]]
        mul=lambda M,N:[[sum(M[i][k]*N[k][j] for k in range(3))for j in range(3)]for i in range(3)]
        I=[[int(i==j)for j in range(3)]for i in range(3)]
        need(mul(A,H)==mul(H,A)==I,'two integral first-circle inverse identities')
        return dict(A=A,H=H,AH=I,HA=I,full_native_complex_replayed=False,original_C4_added=False)
    if family=='central-derived':
        need(o==dict(z=1,ring='Z[Tpm,Ypm]',third_cell='genuine',derived='retain'),'actual central Laurent derived-module guard')
        # New nonzero evaluation corroborates generator relations; not resolution exactness.
        T,Y=Q(2),Q(3); z=[Q(0),Q(1),Q(0)]; w=[1-T,Q(0),Y-1]
        rows=[[0,Y-1,0],[T-1,T,1-Y],[0,T-1,0]]
        need(rows[0]==[(Y-1)*v for v in z] and rows[1]==[T*v-t for v,t in zip(z,w)] and rows[2]==[(T-1)*v for v in z],'retained central generator relations')
        return dict(T=str(T),Y=str(Y),z=list(map(str,z)),w=list(map(str,w)),group_ring_flatness_claimed=False,exactness_reproved=False)
    if family=='CM7-Rees':
        need(o['receiver']=='actual-C7' and o['middle']=='retain-specialization' and o['scales']==[1,2,3],'dependent actual valuations and singular middle receiver')
        a,b=o['a'],o['b']; need(type(a)is int and a>=0 and b in (0,1),'normal monomial basis')
        weight=2*a+7*b; rem=[d-s*weight for d,s in zip(o['degrees'],o['scales'])]
        need(len(rem)==3 and all(r>=0 for r in rem),'nonnegative base factor exponents')
        gaps=[n for n in range(14) if not any(2*a+7*b==n for a in range(8)for b in range(3))]
        need(gaps==[1,3,5],'central cusp semigroup gaps')
        return dict(weight=weight,base_factor_exponents=rem,central_semigroup_gaps=gaps,flatness_or_topology_proved_here=False)
    raise ValueError('unavailable typed action')


def actions():
    out=[]
    for family,s in FAMILIES.items():
        for operands in s['cases']:
            ast=dict(op='finite-local-action',family=family,operands=operands)
            out.append(dict(action_id=digest(ast),**ast,source_sort=s['source'],target_sort=s['target'],
              residual_ast=dict(op='unsupplied-native-or-broader-receiver',sort=s['residual']),
              provenance_family=family,training_eligible=False))
    return out


def features(a):
    # Typed shape features, never proof labels/paths/IDs. Some are guard-informed,
    # so this is a conditioned baseline, not a blind first-origin experiment.
    o=a['operands']
    return dict(exact_coefficient=o.get('coefficient','Q') in ('Q','Z'),
     retains_original_clock=o.get('clock','original')=='original',
     declared_source_cast=o.get('source_cast',False),
     typed_source=a['source_sort'],typed_target=a['target_sort'],arity=len(o))


def order(values, arm, masked_families=()):
    if arm=='symbolic-canonical': return [a['action_id']for a in sorted(values,key=lambda a:a['action_id'])]
    def rank(a):
        if a['family'] in masked_families: return (0,a['action_id'])
        f=features(a)
        return (-int(f['exact_coefficient'])-int(f['retains_original_clock'])+int(f['declared_source_cast']),a['action_id'])
    return [a['action_id']for a in sorted(values,key=rank)]


def freeze():
    aa=actions(); pins=[ref(p)for p in sorted({AUTHOR,'theory365-baseline.json','campaign-code/theory365/blind/freeze-manifest.json',
     'campaign-code/theory364/trajectory/model-card-v1.json','campaign-code/theory365/recurrent/skeptic/leakage-advisory-v1.json',* [s['proof']for s in FAMILIES.values()]})]
    context=read('theory365-baseline.json')
    plan=dict(schema='Theory365FreshFiniteTrajectoryPlan-v1',created_utc=datetime.now(timezone.utc).isoformat(),
      frozen_commit=BASELINE,pins=pins,baseline_atlas=context['atlas'],baseline_grammar=context['grammar'],
      baseline_coordinates=context['coordinates'],benchmark=ref('benchmark-clients/manifest.json'),actions=aa,
      rank_features={a['action_id']:features(a)for a in aa},
      orders={arm:order(aa,arm)for arm in ('symbolic-canonical','typed-ingress-ranking')},
      whole_family_holdout_orders={f:{arm:order([a for a in aa if a['family']==f],arm,[f])for arm in ('symbolic-canonical','typed-ingress-ranking')}for f in FAMILIES},
      whole_lineage_holdout_orders={g:{arm:order([a for a in aa if a['family']in fams],arm,fams)for arm in ('symbolic-canonical','typed-ingress-ranking')}for g,fams in ORIGIN_GROUPS.items()},
      temporal_holdout_orders={arm:order(aa,arm,list(FAMILIES))for arm in ('symbolic-canonical','typed-ingress-ranking')},
      temporal_boundary='All new365 finite actions are held out from frozen364 no-fit reference; no training uses365 outcomes',
      masks=MASKS,origin_groups=ORIGIN_GROUPS,author_prototype_only=True,guard_design_conditioned=True,
      no_first_origin_claim=True,effective_independent_training_samples=0,automatic_promotions=0)
    print(canon(write('plan-v1.json',plan)))


def execute():
    plan=read(str((OUT/'plan-v1.json').relative_to(ROOT)))
    for p in plan['pins']:need(ref(p['path'])==p,'frozen dependency drift '+p['path'])
    sp=importlib.util.spec_from_file_location('_t365_fresh_arithmetic',ROOT/AUTHOR);author=importlib.util.module_from_spec(sp);sp.loader.exec_module(author)
    aa={a['action_id']:a for a in plan['actions']};traces={};records=[];calls=0
    context=dict(frozen_commit=BASELINE,campaign=365,atlas=plan['baseline_atlas'],grammar=plan['baseline_grammar'],
      coordinates=plan['baseline_coordinates'],benchmark=plan['benchmark'],environment=ref(__file__),
      visible_slice='Pinned new365 written families and authored arithmetic prototypes; no current Source runtime')
    def run(key,orders):
        nonlocal calls
        result={}
        for arm,ids in orders.items():
            rows=[]
            for aid in ids:
                a=aa[aid]; calls+=1
                before=dict(**context,current_ast={'op':'frozen-request'},residual_ast=a['residual_ast'],remaining_checker_budget=1,
                  guards=a['operands'],native_realization_debt=a['residual_ast'],derivation_digest=digest(a))
                try: output=serial(local_check(a,author)); accepted=True; reason=None
                except ValueError as error:output=None;accepted=False;reason=str(error)
                feedback=dict(accepted=accepted,output=output,reason=reason,authority='bounded computational local check only',
                  native_search_executor_calls=0,automatic_promotions=0)
                after=dict(before,current_ast={k:a[k]for k in ('op','family','operands')},remaining_checker_budget=0,feedback_digest=digest(feedback))
                row=dict(action_id=aid,family=a['family'],feedback=feedback,state_before_sha256=digest(before),state_after_sha256=digest(after))
                rows.append(row)
                if key=='main'and arm=='symbolic-canonical':
                    records.append(dict(schema='AtlasTrajectory-v1',trajectory_id=aid,**context,origin_class='fresh365-finite-check',
                     mathematical_family=a['family'],source_sort=a['source_sort'],target_sort=a['target_sort'],
                     canonical_construction_ast=after['current_ast'],dependency_partial_order={'nodes':['request','typed-action','local-check'],'edges':[['request','typed-action'],['typed-action','local-check']]},
                     steps=[dict(state_before=before,state_before_sha256=digest(before),action=after['current_ast'],checker_request={'budget':1,'kind':'fresh-local-check'},
                       feedback=feedback,state_after=after,state_after_sha256=digest(after))],
                     terminal_class='useful-partial'if accepted else'invalid',authority_before='conditioned proposal',
                     authority_after='bounded computational local check; written receiver labels unchanged',training_eligible=False,
                     blindness=False,retrieval=False,model=None,manual_decision=False,automatic_promotions=0,
                     provenance={'proof':ref(FAMILIES[a['family']]['proof']),'authored_receiver':ref(AUTHOR)if 'mode'in a['operands']else None},
                     reopening_conditions=[FAMILIES[a['family']]['residual'],'changed exact source/receiver guard']))
            traces[key+'/'+arm]=rows
            result[arm]=dict(charged_checker_budget=len(ids),actual_fresh_local_calls=len(ids),accepted=sum(r['feedback']['accepted']for r in rows),
              rejected=sum(not r['feedback']['accepted']for r in rows),calls_to_first_useful_partial=next((i+1 for i,r in enumerate(rows)if r['feedback']['accepted']),None),
              complete_native_routes=0,guard_retention=True,learned_metric=None)
        need({r['action_id']:r['feedback']for r in traces[key+'/symbolic-canonical']}=={r['action_id']:r['feedback']for r in traces[key+'/typed-ingress-ranking']},'ranker-independent exact feedback disagreement')
        return result
    main=run('main',plan['orders'])
    whole={f:run('family/'+f,orders)for f,orders in plan['whole_family_holdout_orders'].items()}
    lineages={g:run('lineage/'+g,orders)for g,orders in plan['whole_lineage_holdout_orders'].items()}
    temporal=run('temporal',plan['temporal_holdout_orders'])
    for p in plan['pins']:need(ref(p['path'])==p,'dependency drift during execution')
    dataset=OUT/'canonical-trajectories-v1.jsonl';need(not dataset.exists(),'dataset already exists')
    dataset.write_text(''.join(canon(r)+'\n'for r in records))
    transcript=write('transcripts-v1.json',dict(schema='Theory365FreshLocalCheckTranscripts-v1',actual_fresh_local_calls=calls,arms=traces,automatic_promotions=0))
    evaluation=write('evaluation-v1.json',dict(schema='Theory365FreshTrajectoryEvaluation-v1',arms=main,whole_family_holdouts=whole,whole_lineage_holdouts=lineages,
     temporal_holdout=dict(arms=temporal,all_new365_actions_masked=True,training_on365=False,learned_generalization_metric=None,scope=plan['temporal_boundary']),
     actual_fresh_local_calls=calls,native_search_executor_calls=0,equal_checker_budget_per_main_arm=len(aa),
     hostile_abstention=dict(rejected_unique_hostiles=sum(r['terminal_class']=='invalid'for r in records),unknown_sources_negative_labels=False,all_guard_rejections_retained=True),
     leakage_audit=dict(features=plan['rank_features'],outcomes_used_for_ranking=False,features_masked=MASKS,source_receipts_grouped=True,
       companion_independent_sample_increment=0,advisory_guard_conditioning=True,full_family_and_lineage_masking=True),
     effective_independent_training_samples=0,fitted_model=None,training_performed=False,weights_created=False,
     readiness_gate='closed: no fit, no learned holdout gain/calibration, no eligible independent training families',
     no_first_origin_claim=True,automatic_promotions=0))
    groups=write('family-groups-v1.json',dict(schema='Theory365ConservativeTrajectoryGroups-v1',raw_action_records=len(records),canonical_action_records=len(aa),
     finite_mathematical_action_families=len(FAMILIES),conservative_origin_dependency_groups=ORIGIN_GROUPS,split_dependency_components=len(ORIGIN_GROUPS),statistical_independence_certified=False,
     action_steps=len(records),duplicate_quotient_size=0,companion_sample_increment=0,raw_evaluation_calls_not_samples=True,
     training_eligible_records=0,effective_independent_training_samples=0,automatic_promotions=0))
    card=write('model-card-v1.json',dict(schema='Theory365UnfittedRankingCard-v1',policy='transparent symbolic canonical / typed ingress',
     frozen_reference=ref('campaign-code/theory364/trajectory/model-card-v1.json'),records=len(records),families=len(FAMILIES),origin_groups=len(ORIGIN_GROUPS),
     fitted_model=None,training_performed=False,weights_created=False,return_conditioned_training=False,reinforcement_training=False,
     canonicalization=dict(serialization_order_quotiented=True,global_addresses_excluded=True,alpha_binders=0,uncertified_commuting_order_quotient=False),
     guard_conditioned_rank_design=True,first_origin_claim=False,learned_holdout_gain_claim=False,effective_independent_training_samples=0,
     readiness='closed',evaluation=evaluation,family_groups=groups,automatic_promotions=0))
    manifest=write('manifest-v1.json',dict(schema='Theory365FreshTrajectoryManifest-v1',status='PASS',plan=ref(OUT/'plan-v1.json'),dataset=ref(dataset),
     transcripts=transcript,evaluation=evaluation,model_card=card,family_groups=groups,actual_fresh_local_calls=calls,native_search_executor_calls=0,
     proof_replays=0,source_backend_instances=0,source_queries_replayed=0,automatic_promotions=0,atlas_mutated=False,python=platform.python_version()))
    print(canon(manifest))


if __name__=='__main__':
    if sys.argv[1:]==['freeze']:freeze()
    elif sys.argv[1:]==['execute']:execute()
    else:raise SystemExit('freeze | execute')
