"""Conservative recurring receipts; no source contact is a native binding."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

SOURCES=[
 ('2609.36909v1','Generalized_Franchetta_22,_Sep_29-2.tex',[135,197,290],'projective codimension2 injectivity with RC and H3 guards'),
 ('2609.36034v1','main_v5.tex',[338,411,491],'fixed-component/chamber mechanism; native F1 bundle proof'),
 ('2609.03976','CZ26_1_.tex',[159,747,889],'all-degree PDE criterion; archive content pin, version not inferred'),
 ('2609.36040v1','template.tex',[704,2004,2423,2732],'full Fitting support and base change before scalar orders'),
 ('2609.37665v1','Li-Newell-V1-20260929-stretching_plus_bending.tex',[444,483],'overlap coercivity before graph reconciliation'),
 ('2609.36163v1','new_proof.tex',[59,79,104],'variational symmetrization separate from flip checker'),
 ('2609.36089v1','inverse_limits_note.tex',[110,219],'ordinary injective limits; native derived calculation separate'),
 ('2609.36509v1','2_nd_Paper.tex',[1223,3370,3582],'polar direct-sum counterexample; noncanonical functional repair'),
 ('2609.34664v1','comparison_theorem_preprint.tex',[258,314],'false generic comparison/scalar guard; specialized theorem not refuted'),
 ('2609.28141v2','LocallyAnalyticRepresentations.tex',[511,1767],'source-scoped norm/stack mechanism; actual site adapter still absent')]

DISPOSITIONS={
 'Q1':'cycle/correspondence schema contact; no pinned X or full target; new actual product producer supplied manually',
 'Q2':'section/invariant-lift contact; not the weighted F1 chamber receiver; no section basis binding',
 'Q3':'cap/refinement near-match; inherited finite homotopy relevant, but no Laurent-cover support binding',
 'Q4':'actual cut separator and contour/pole near-match; obstruction retained, no finite-part normalization cast',
 'Q5':'higher-coherence vocabulary contact; actual basepoint J/N maps must be supplied',
 'Q6':'lexical inverse/moment contact; not a declared actual A1 H01 Dirichlet producer',
 'Q7':'gauge/quotient near-match; no coercive overlap observations supplied',
 'Q8':'ordinary/derived tower distinction relevant; no literal S-fracture maps supplied by these contacts',
 'Q9':'homogeneous/degree vocabulary contact; no all-degree PDE family or isolated-gradient receiver',
 'Q10':'scalar/order/ideal near-match; no full native Laurent Fitting ideal or coefficient specialization'}

def build():
    source_rows=[]
    for paper,name,anchors,mechanism in SOURCES:
        p='../poly-assist/sources/arxiv/'+paper+'/source/'+name
        source_rows.append({'paper':paper,'tex':pin(p),'anchors':anchors,
                            'mechanism':mechanism,'authority':'source-scoped; transfer adjudicated separately'})
    install('theory330-corpus.json',json_data({'schema':'Theory330Corpus-v1',
       'sources':source_rows,'source_repair_argument':pin('theory330-source-repairs.md'),
       'local_adapter_packet':pin('theory330-work2-metric-corpus.json'),
       'blind_freeze':pin('theory330-blind-halo.json'),
       'fresh_roles':['blind sentinel followed by exact-source/Hodge reader','post-draft exact-source skeptical challenge'],
       'reused_roles':['completion adapter/source reviewer','Work2/metric adapter/source reviewer'],
       'freshness_and_sequence_disclosed':True,'mirror_modified':False,'automatic_promotions':0}))
    deck=read('theory330-source-probes.json');contacts=[];cache={}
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
    install('theory330-source-adjudication.json',json_data({'schema':'Theory330SourceAdjudication-v1',
        'probe':pin('theory330-source-probes.json'),'contacts':contacts,
        'source_declaration_contacts_checked':len(contacts),'unreviewed_declaration_contacts':0,
        'full_atlas_adjudication_claimed':False,'first_origin_discovery_count':0,
        'source_casts':0,'automatic_promotions':0}))
    parent='theory329-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
    deltas={'classical-hodge':'Actual Chow projector, chamber producers and cut-local finite part; full cycle exhaustion and normalized ambient regulator remain.',
       'categorical-kahler':'Actual basepoint J and triple N; global cover/naturality/arity and categorical realization remain.',
       'discrete-lie':'No change: torus support is not a native Lie/building/lattice trigger.',
       'condensed-perfectoid':'Original polynomial D(S) fracture and explicit injective-tower lim1; solid/perfectoid comparison remains.'}
    for c in clients:
        c.update(route_change_class='unchanged' if c['client_id']=='discrete-lie' else 'scoped advance',
           route_change_scope='receiver-local construction only',blind_result='fresh combined four-client packet frozen before conditioning',
           delta=deltas[c['client_id']],typed_trigger_outcome=deltas[c['client_id']],
           residual_after=deltas[c['client_id']],hard_gate_status='unchanged-open',
           conditioned_deep_attack=c['client_id']!='discrete-lie',
           frontier_evidence=[pin('theory330-main-integration.md')])
    install('theory330-conditioned-halo.json',json_data({'schema':'Theory330ConditionedHalo-v1',
        'clients':clients,'parent':pin(parent),'blind':pin('theory330-blind-halo.json'),
        'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    hm=deepcopy(read('halo-deltas/theory329/manifest.json'));hm.pop('previous_manifest',None)
    hm.update(schema='Theory330HaloManifest-v1',parent_manifest=pin('halo-deltas/theory329/manifest.json'),
       active_parent_receipt=pin(parent),conditioned_receipt=pin('theory330-conditioned-halo.json'),
       packets=[pin('theory330-blind-halo.json'),pin('theory330-corpus.json')])
    install('halo-deltas/theory330/manifest.json',json_data(hm))
    native=read('theory330-native-probes-v1.json');sketch=read('theory330-sketch-feedback-v1.json');episodes=[]
    groups={'geometry':'geometric-cycle-PDE','work2':'cover-support','hodge':'cut-pointed-comparison',
            'metric':'actual-metric','completion':'coefficient-completion'}
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(native[key]):
            episodes.append({'id':f't330-{kind}-{i}','origin_family':groups[e['origin_family']],
               'question_pre_proof':False,'execution_post_proof':True,
               **{k:e[k] for k in ('question','proposal','probe','feedback')},
               'source':pin('theory330-native-probes-v1.json'),'automatic_promotions':0})
    for f in sketch['families']:
        episodes.append({'id':'t330-sketch-'+f['family'],'origin_family':groups[f['origin_family']],
           'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
           'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probe'],'feedback':f['feedback'],
           'source':pin('theory330-sketch-feedback-v1.json'),'automatic_promotions':0})
    install('theory330-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in episodes))
    install('theory330-policy.json',json_data({'schema':'Theory330Policy-v1','source':pin('theory330-policy.md'),
        'trajectories':pin('theory330-trajectories.jsonl'),'raw_episodes':len(episodes),
        'conservative_origin_group_count':len(groups),'origin_groups_are_not_independence_claims':True,
        'effective_independent_sample_size':None,'temporal_learned_holdout':False,
        'whole_lineage_learned_holdout':False,'equal_checker_budget_learned_gain':None,
        'learned_hostile_abstention':None,'deterministic_rejections':len(native['hostile_events']),
        'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
        'weights_written':False,'readiness_gate':'closed','automatic_promotions':0}))
    install('theory330-current-config.json',(ROOT/'search-current.json').read_bytes())
    install('theory330-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    spec=read('theory330-publication-spec-v1.json');contracts=[]
    for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
        component=next(c for c in spec['components'] if c[0]==slug)
        contracts.append({'id':'T330-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
           'source':pin(component[2]),'remaining':component[5],
           'authority':'reviewed supplied local analysis' if i<5 else 'written/source scoped schema, not execution',
           'default_record_binding':False,'automatic_promotions':0})
    install('theory330-mechanism-contracts.json',json_data({'schema':'Theory330PortableMechanisms-v1',
         'contracts':contracts,'native_feedback':pin('theory330-native-probes-v1.json'),
         'sketch_feedback':pin('theory330-sketch-feedback-v1.json'),'automatic_promotions':0}))
    print('PASS source contacts and recurring records',len(contacts),len(episodes))
if __name__=='__main__':build()
