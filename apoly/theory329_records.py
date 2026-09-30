"""Main-owned recurring receipts, snapshots and conservative policy export."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
GROUPS={'scroll':'geometric-cycle','work2':'geometric-cycle','marked':'geometric-cycle',
        'hodge':'relative-regulator','metric':'actual-patch-metric','completion':'coefficient-completion'}
def build():
    packets=['theory329-hodge-corpus.json','theory329-metric-corpus.json','theory329-completion-corpus.json']
    install('theory329-corpus.json',json_data({'schema':'Theory329Corpus-v1','source':pin('theory329-corpus.md'),
       'blind_freeze':pin('theory329-blind-halo.json'),'reader_packets':[pin(p) for p in packets],
       'primary_web_checks':[
        {'url':'https://www.math.uni-bonn.de/people/huybrech/Notes.pdf','anchor':'Chapter6 section1.6 pages283-284','authority':'independent context; native normal proof derived separately'},
        {'url':'https://arxiv.org/pdf/1505.03970v2','version':'v2 7 August2017','anchors':['Theorem2.2','Theorem3.1','Proposition4.2'],
         'authority':'compatible semialgebraic triangulation/regularity/Stokes, with native fundamental-chain hypotheses checked'}],
       'mirror_modified':False,'automatic_promotions':0}))
    deck=read('theory329-source-probes.json');selected={'T328-ROUTE-marked','t328-marked','P45303','T328-ROUTE-relative','t328-relative','P45311','P45307','P45308'}
    contacts=[{'question':q['id'],**r} for q in deck['questions'] for r in q['result']['metadata']['portfolio']]
    rows=[]
    for r in contacts:
        if r['id'] not in selected:continue
        source=r['source'];assert file_sha(ROOT/source['path'])==source['sha256']
        payloads=[json.loads(s).get('payload') for s in (ROOT/source['path']).read_text().splitlines()]
        payload=next(p for p in payloads if p and p.get('id')==r['id'])
        rows.append({'question':r['question'],'id':r['id'],'source':source,'exact_payload':payload,
            'disposition':'useful scoped inherited mechanism; actual new receiver requires supplied proof',
            'binding':False,'automatic_promotions':0})
    assert len(rows)==8
    install('theory329-source-adjudication.json',json_data({'schema':'Theory329SourceAdjudication-v1',
       'prospective_probe':pin('theory329-source-probes.json'),'metadata_contacts':len(contacts),
       'selected_source_checked_contacts':rows,'unadjudicated_contacts':len(contacts)-len(rows),
       'full_contact_adjudication_claimed':False,'source_to_native_casts':0,'automatic_promotions':0}))
    parent='theory328-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
    delta={
       'classical-hodge':'Actual nonlinear scroll span growth, specific native section/cap chains, closed-period transport and explicit meromorphic-cut obstruction. No general Hodge exhaustion or old octic native lift.',
       'categorical-kahler':'Native anchor tensor homotopy and next coherence; pointed first singular integration product homotopy. Not strictification or global all-arity equivalence.',
       'discrete-lie':'No-change sentinel: no new native deck, building, representation or ambient extension. Inherited results remain unchanged.',
       'condensed-perfectoid':'Actual ordinary same-site cone and punctured pullback retaining completion defect; distinct from Theory271 solid exchange and not perfectoid transport.'}
    for c in clients:
        c['baseline_typed_trigger_outcome']=c.get('typed_trigger_outcome')
        c['baseline_route_change_class']=c.get('route_change_class')
        c['route_change_class']='unchanged' if c['client_id']=='discrete-lie' else 'scoped advance'
        c['route_change_scope']='receiver-local mechanism; standing broad gates unchanged-open'
        c.update(blind_result='fresh paired blind packets before conditioning',
          conditioned_deep_attack=c['client_id']!='discrete-lie',delta=delta[c['client_id']],
          residual_after=delta[c['client_id']],typed_trigger_outcome=delta[c['client_id']],
          receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
          frontier_evidence=[pin('theory329-main-integration.md')])
    install('theory329-conditioned-halo.json',json_data({'schema':'Theory329ConditionedHalo-v1','clients':clients,
       'parent':pin(parent),'blind':pin('theory329-blind-halo.json'),'corpus':pin('theory329-corpus.json'),
       'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    manifest=deepcopy(read('halo-deltas/theory328/manifest.json'));manifest.pop('previous_manifest',None)
    manifest.update(schema='Theory329HaloManifest-v1',parent_manifest=pin('halo-deltas/theory328/manifest.json'),
       active_parent_receipt=pin(parent),conditioned_receipt=pin('theory329-conditioned-halo.json'),
       packets=[pin('theory329-blind-halo.json'),pin('theory329-corpus.json')])
    install('halo-deltas/theory329/manifest.json',json_data(manifest))
    probes=read('theory329-native-probes-v2.json');sketch=read('theory329-sketch-feedback-v2.json');rows=[]
    parents={e['example_prefix']:f't329-{kind}-{i}' for kind,key in [('result','events'),('hostile','hostile_events')]
             for i,e in enumerate(probes[key])}
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(probes[key]):
            r={'id':f't329-{kind}-{i}','raw_origin_tag':e['origin_family'],'origin_family':GROUPS[e['origin_family']],
               'question_pre_proof':False,'execution_post_proof':True,
               **{k:e[k] for k in ('question','proposal','probe','feedback')},
               'source':pin('theory329-native-probes-v2.json'),'automatic_promotions':0}
            if 'feedback_parent' in e:r['parent_episode_id']=parents[e['feedback_parent']]
            rows.append(r)
    for f in sketch['families']:
        rows.append({'id':'t329-sketch-'+f['family'],'raw_origin_tag':f['origin_family'],'origin_family':GROUPS[f['origin_family']],
          'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
          'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probes'],'feedback':f['feedback'],
          'source':pin('theory329-sketch-feedback-v2.json'),'automatic_promotions':0})
    install('theory329-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
    install('theory329-policy.json',json_data({'schema':'Theory329Policy-v1','source':pin('theory329-policy.md'),
       'trajectories':pin('theory329-trajectories.jsonl'),'raw_episodes':len(rows),'origin_grouping':GROUPS,
       'origin_family_count':len({r['origin_family'] for r in rows}),'origin_groups_are_not_independence_claims':True,
       'effective_independent_sample_size':None,'temporal_learned_holdout':False,'whole_lineage_holdout':False,
       'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
       'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
       'leakage_audit':'semantic deck prospective; actual AST post-proof; companion origin groups retained; no learned model',
       'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
       'weights_written':False,'readiness':'closed','automatic_promotions':0}))
    install('theory329-current-config.json',(ROOT/'search-current.json').read_bytes())
    install('theory329-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    spec=read('theory329-publication-spec-v2.json');contracts=[]
    for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
        comp=next(c for c in spec['components'] if c[0]==slug)
        contracts.append({'id':'T329-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
          'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
          'authority':'reviewed supplied literal operation' if i<6 else 'written scoped proof schema, not execution',
          'default_record_binding':False,'automatic_promotions':0})
    install('theory329-mechanism-contracts.json',json_data({'schema':'Theory329PortableMechanisms',
       'contracts':contracts,'native_feedback':pin('theory329-native-probes-v2.json'),
       'sketch_feedback':pin('theory329-sketch-feedback-v2.json'),'automatic_promotions':0}))
    print('PASS recurring records',len(rows),'episodes',len(contracts),'contracts')
if __name__=='__main__':build()
