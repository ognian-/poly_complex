"""Conservative recurring receipts; no source contact is a native binding."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

SOURCES=[
 ('2609.37665v1','Li-Newell-V1-20260929-stretching_plus_bending.tex',[315,420,444,483],'invertible normal chart before localization; no imported spherical metric'),
 ('math-0409116v1','AJKLM.tex',[846,990],'currents require test-form convergence, marked logarithms and proper real cuts'),
 ('2609.28141v2','LocallyAnalyticRepresentations.tex',[411,711,1748],'solid default and Tate norm-stack guards; not ordinary section transport'),
 ('2403.08472v3','general_solid.tex',[1,115,163],'ordinary embedding need not preserve infinite products; compact solid tensor has bounds')]

DISPOSITIONS={
 'Q1':'Schubert source, cubic response and octic Tate schemas have different carriers; no actual residual surface producer bound',
 'Q2':'T144 rational smoothing pencil is not a principal divisor certificate on this actual cubic',
 'Q3':'actual parent cut recovered; use as necessary input to normal chart, not ambient smoothing or normalization',
 'Q4':'bounded Cech and Kummer Gersten contacts are adjacent but not the actual signed common-center Hom comparisons',
 'Q5':'Tor/excess and actual parent torus cover contact; cylinder deck specialization must be constructed, toric-ray theorem unrelated',
 'Q6':'harmonic tower and covariance residual are not actual A1 trace quotient/DtN; interface-count coordinate is lexical',
 'Q7':'Mahler continuous tail and Haar log-tail have different coefficients; parent polynomial fracture lacks supplied topology/section lift',
 'Q8':'actual stationary/Roos parent schema recovered; section functor does not automatically commute with the quotient',
 'Q9':'relative boundary fold is a candidate Schur motif, not actual analytic conormal input; K2 vertical correction has different receiver',
 'Q10':'retained scalar and Schubert/braid fibre contacts do not supply full native coefficient or incidence transport'}


def build():
    source_rows=[]
    for paper,name,anchors,mechanism in SOURCES:
        p='../poly-assist/sources/arxiv/'+paper+'/source/'+name
        source_rows.append({'paper':paper,'tex':pin(p),'anchors':anchors,
                            'mechanism':mechanism,'authority':'source-scoped; transfer adjudicated separately'})
    install('theory331-corpus.json',json_data({'schema':'Theory331Corpus-v1',
       'sources':source_rows,'source_review_argument':pin('theory331-corpus.md'),
       'local_adapter_packet':pin('theory331-hodge.json'),
       'blind_freeze':pin('theory331-blind-hodge-kahler.json'),
       'fresh_roles':['four-client blind sentinel followed by exact-source/Hodge reader'],
       'reused_roles':['completion adapter/source reviewer and independent geometry challenge','metric constructor and skeptical Hodge/completion challenge'],
       'freshness_and_sequence_disclosed':True,'mirror_modified':False,'automatic_promotions':0}))
    deck=read('theory331-source-probes.json');contacts=[];cache={}
    for q in deck['questions']:
        for row in q['result']['metadata']['portfolio']:
            p=row['source']['path'];assert file_sha(ROOT/p)==row['source']['sha256'],p
            if p not in cache:
                cache[p]={}
                def index(v):
                    if type(v)==dict:
                        if 'id' in v:cache[p][v['id']]=v
                        for z in v.values():index(z)
                    elif type(v)==list:
                        for z in v:index(z)
                if p.endswith('.jsonl'):
                    for line in (ROOT/p).read_text().splitlines():index(json.loads(line).get('payload'))
                else:index(read(p))
            payload=cache[p][row['id']]
            contacts.append({'question':q['id'],'id':row['id'],'source':row['source'],'exact_payload':payload,
               'manual_disposition':DISPOSITIONS[q['id']],
               'review_level':'exact declaration payload and receiver compatibility; not full historical proof revalidation',
               'native_binding':False,'automatic_promotions':0})
    assert len(contacts)==30
    install('theory331-source-adjudication.json',json_data({'schema':'Theory331SourceAdjudication-v1',
        'probe':pin('theory331-source-probes.json'),'contacts':contacts,
        'source_declaration_contacts_checked':len(contacts),'unreviewed_declaration_contacts':0,
        'full_atlas_adjudication_claimed':False,'first_origin_discovery_count':0,
        'source_casts':0,'automatic_promotions':0}))
    parent='theory330-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
    deltas={'classical-hodge':'Actual residual surface with six integral Chow divisors, ambient normal-pole separator and weak boundary-flux gluing; full exhaustion/regulator remain.',
       'categorical-kahler':'Actual signed finite common-center overlap totalization; arbitrary good-cover, all-arity and categorical realization remain.',
       'discrete-lie':'No change: torus support is not a native Lie/building/lattice trigger.',
       'condensed-perfectoid':'Continuous S-fracture, pointwise-invisible Roos obstruction and rank-one completed base change; unbounded/solid/perfectoid comparison remains.'}
    for c in clients:
        c.update(route_change_class='unchanged' if c['client_id']=='discrete-lie' else 'scoped advance',
           route_change_scope='receiver-local construction only',blind_result='fresh combined four-client packet frozen before conditioning',
           delta=deltas[c['client_id']],typed_trigger_outcome=deltas[c['client_id']],
           residual_after=deltas[c['client_id']],hard_gate_status='unchanged-open',
           conditioned_deep_attack=c['client_id']!='discrete-lie',
           frontier_evidence=[pin('theory331-main-integration.md')])
    install('theory331-conditioned-halo.json',json_data({'schema':'Theory331ConditionedHalo-v1',
        'clients':clients,'parent':pin(parent),'blind':pin('theory331-blind-hodge-kahler.json'),
        'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    hm=deepcopy(read('halo-deltas/theory330/manifest.json'));hm.pop('previous_manifest',None)
    hm.update(schema='Theory331HaloManifest-v1',parent_manifest=pin('halo-deltas/theory330/manifest.json'),
       active_parent_receipt=pin(parent),conditioned_receipt=pin('theory331-conditioned-halo.json'),
       packets=[pin('theory331-blind-hodge-kahler.json'),pin('theory331-corpus.json')])
    install('halo-deltas/theory331/manifest.json',json_data(hm))
    native=read('theory331-native-probes-v1.json');sketch=read('theory331-sketch-feedback-v1.json');episodes=[]
    groups={'geometry':'actual-residual-cycle','work2':'cylinder-cup','hodge':'normal-pole-finite-overlap',
            'metric':'boundary-flux-metric','completion':'continuous-coefficient-completion'}
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(native[key]):
            episodes.append({'id':f't331-{kind}-{i}','origin_family':groups[e['origin_family']],
               'question_pre_proof':False,'execution_post_proof':True,
               **{k:e[k] for k in ('question','proposal','probe','feedback')},
               'source':pin('theory331-native-probes-v1.json'),'automatic_promotions':0})
    for f in sketch['families']:
        episodes.append({'id':'t331-sketch-'+f['family'],'origin_family':groups[f['origin_family']],
           'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
           'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probe'],'feedback':f['feedback'],
           'source':pin('theory331-sketch-feedback-v1.json'),'automatic_promotions':0})
    install('theory331-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in episodes))
    install('theory331-policy.json',json_data({'schema':'Theory331Policy-v1','source':pin('theory331-policy.md'),
        'trajectories':pin('theory331-trajectories.jsonl'),'raw_episodes':len(episodes),
        'conservative_origin_group_count':len(groups),'origin_groups_are_not_independence_claims':True,
        'effective_independent_sample_size':None,'temporal_learned_holdout':False,
        'whole_lineage_learned_holdout':False,'equal_checker_budget_learned_gain':None,
        'learned_hostile_abstention':None,'deterministic_rejections':len(native['hostile_events']),
        'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
        'weights_written':False,'readiness_gate':'closed','automatic_promotions':0}))
    install('theory331-current-config.json',(ROOT/'search-current.json').read_bytes())
    install('theory331-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    spec=read('theory331-publication-spec-v1.json');contracts=[]
    for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
        component=next(c for c in spec['components'] if c[0]==slug)
        contracts.append({'id':'T331-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
           'source':pin(component[2]),'remaining':component[5],
           'authority':'reviewed supplied local analysis' if i<5 else 'written/source scoped schema, not execution',
           'default_record_binding':False,'automatic_promotions':0})
    install('theory331-mechanism-contracts.json',json_data({'schema':'Theory331PortableMechanisms-v1',
         'contracts':contracts,'native_feedback':pin('theory331-native-probes-v1.json'),
         'sketch_feedback':pin('theory331-sketch-feedback-v1.json'),'automatic_promotions':0}))
    print('PASS source contacts and recurring records',len(contacts),len(episodes))
if __name__=='__main__':build()

