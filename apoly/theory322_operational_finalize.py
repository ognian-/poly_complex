"""Append reviewed metadata corrections; never rewrite first receipts."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory154_atlas import fast_materialize
from atlas_delta_adapter import digest_value

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def records():
    probes=read('theory322-native-probes.json');rows=[]
    parents={e['example_prefix']:f't322-result-{i}' for i,e in enumerate(probes['events'])}
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(probes[key]):
            row={'id':f't322-{kind}-{i}','origin_family':e['origin_family'],
                 'question_pre_proof':False,'execution_post_proof':True,
                 **{k:e[k] for k in ('question','proposal','probe','feedback')},
                 'source':pin('theory322-native-probes.json'),'automatic_promotions':0}
            if 'feedback_parent' in e:
                row['feedback_parent']=e['feedback_parent'];row['parent_episode_id']=parents[e['feedback_parent']]
            rows.append(row)
    for f in read('theory322-sketch-feedback-v2.json')['families']:
        rows.append({'id':'t322-sketch-'+f['family'],'origin_family':f['origin_family'],
          'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
          'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probes'],
          'feedback':f['feedback'],'first_origin':f['first_origin'],
          'coefficient_profile':f['coefficient_profile'],'record_binding':False,
          'source':pin('theory322-sketch-feedback-v2.json'),'automatic_promotions':0})
    assert len(rows)==19 and len({r['origin_family'] for r in rows})==4
    assert sum('parent_episode_id' in r for r in rows)==1
    install('theory322-trajectories-v2.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
    policy=read('theory322-policy.json');policy.update(schema='Theory322Policy-v2',
       previous_receipt=pin('theory322-policy.json'),clarifications=pin('theory322-operational-clarifications.md'),
       trajectories=pin('theory322-trajectories-v2.jsonl'),
       hostile_classes={'unknown_field':5,'coefficient_mismatch':3,'budget_stop':1},
       preserved_feedback_parent_count=1)
    install('theory322-policy-v2.json',json_data(policy))
    mechanisms=read('theory322-mechanism-contracts.json')
    for row in mechanisms['contracts']:
        assert row['id'].startswith('T321-mechanism-')
        row['id']=row['id'].replace('T321-mechanism-','T322-mechanism-',1)
    mechanisms.update(schema='Theory322PortableMechanisms-v2',
       previous_receipt=pin('theory322-mechanism-contracts.json'),
       clarifications=pin('theory322-operational-clarifications.md'),
       sketch_feedback=pin('theory322-sketch-feedback-v2.json'))
    install('theory322-mechanism-contracts-v2.json',json_data(mechanisms))
    install('theory322-current-config-v2.json',json_data(read('search-current.json')))
    install('theory322-search-manual-snapshot-v2.md',(ROOT/'search-manual.md').read_bytes())

def publication():
    original='atlas-deltas/theory322/atlas/manifest.json'
    m=deepcopy(read(original));target=fast_materialize(original)
    o=m['top_level_overlay']
    o['active_search']['immutable_configuration']=pin('theory322-current-config-v2.json')
    o['active_search']['manual_snapshot']=pin('theory322-search-manual-snapshot-v2.md')
    o['operational_corrections']={'clarifications':pin('theory322-operational-clarifications.md'),
        'mechanisms':pin('theory322-mechanism-contracts-v2.json'),
        'policy':pin('theory322-policy-v2.json'),'sketches':pin('theory322-sketch-feedback-v2.json')}
    m['supersedes_same_campaign']=pin(original)
    target.update(o);m['target_semantic_digest']=digest_value(target)
    install('atlas-deltas/theory322/atlas/manifest-v2.json',json_data(m))
    p=read('theory322-publication-v1.json');p.update(schema='Theory322Publication-v2',
       supersedes_same_campaign=pin('theory322-publication-v1.json'),
       original_publisher=p['publisher'],publisher=pin('apoly/theory322_operational_finalize.py'),
       operational_corrections=o['operational_corrections'])
    p['current']['atlas']='atlas-deltas/theory322/atlas/manifest-v2.json'
    install('theory322-publication-v2.json',json_data(p))
    assert digest_value(fast_materialize(p['current']['atlas']))==digest_value(target)
    print('PASS reviewed v2 operational metadata; original evidence preserved',flush=True)

if __name__=='__main__':records();publication()
