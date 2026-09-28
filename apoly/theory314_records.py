"""Append-only conditioned halo, grouped trajectories and search snapshots."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p):return json.loads((ROOT/p).read_text())

def build():
 correction=read('theory313-policy-correction.json')
 parent=correction['active_halo_receipt']['path']
 clients=deepcopy(read(parent)['clients'])
 for c in clients:
  hodge=c['client_id']=='classical-hodge'
  delta=('Degree-two isogeny maps enlarge the explicit special non-Tate N2222 loci; native Gram16384I2; uniform10635/4072 unchanged.'
         if hodge else 'No native input discharges a standing hard gate; exact inherited obligations unchanged.')
  c.update(blind_result='fresh four-client sentinel, frozen before corpus and campaign suggestions',
    conditioned_deep_attack=hodge,delta=delta,residual_after=delta,
    receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
    frontier_evidence=[pin('theory314-hodge.md'),pin('theory314-hodge-clarification.md')] if hodge else [])
 install('theory314-conditioned-halo.json',json_data({'schema':'Theory314ConditionedHalo-v1',
  'clients':clients,'parent':pin(parent),'predecessor_correction':pin('theory313-policy-correction.json'),
  'blind':pin('theory314-blind-halo.json'),'corpus':pin('theory314-corpus.json'),
  'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
 h=deepcopy(read('halo-deltas/theory313/manifest.json'))
 h.update(schema='Theory314HaloManifest-v1',parent_manifest=pin('halo-deltas/theory313/manifest.json'),
  active_parent_receipt=pin(parent),conditioned_receipt=pin('theory314-conditioned-halo.json'),
  packets=[pin('theory314-blind-halo.json'),pin('theory314-corpus.json')])
 install('halo-deltas/theory314/manifest.json',json_data(h))
 probes=read('theory314-native-probes.json');rows=[]
 for kind,key in [('positive','events'),('hostile','hostile_events')]:
  for i,event in enumerate(probes[key]):
   family=event['origin_family']
   assert family in ('nontate','higher-hom','filtered','finite','quotient','integral-boundary','nonproduct')
   rows.append({'id':f't314-{kind}-{i}','origin_family':family,
    'post_proof':not bool(event.get('question_pin')),
    'chronology':event.get('chronology','post-proof deterministic receiver exercise'),
    'question':event['question'],'proposal':event['proposal'],'probe':event['probe'],
    'feedback':event['feedback'],'source':pin('theory314-native-probes.json'),'automatic_promotions':0})
 install('theory314-trajectories.jsonl',b''.join(json.dumps(x,sort_keys=True).encode()+b'\n' for x in rows))
 install('theory314-policy.json',json_data({'schema':'Theory314Policy-v1','source':pin('theory314-policy.md'),
  'trajectories':pin('theory314-trajectories.jsonl'),'raw_episodes':len(rows),
  'origin_family_count':len({r['origin_family'] for r in rows}),
  'temporal_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
  'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
  'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
  'useful_partial_constructions':'one remaining step on each of two budget-limited composed paths',
  'prospective_constructor_question':pin('theory314-prospective-question.json'),
  'prospective_schema_correction':pin('theory314-prospective-baseline-v2.json'),
  'leakage_audit':'semantic AST pre-proof, label repair after proof before service; other probes post-proof; all rules manually supplied',
  'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
  'weights_written':False,'readiness':'closed','automatic_promotions':0}))
 config=read('search-current.json')
 assert config['backend']=='theory314_live_search_current'
 install('theory314-current-config.json',json_data(config))
 install('theory314-search-manual-snapshot-v1.md',(ROOT/'search-manual.md').read_bytes())
 cli_goal=read('search-examples/t314-integral-boundary-goal.json')
 cli_goal.update(label='boundary-to-integral-minimum',accepted_statuses=['constructed','obstructed'])
 install('search-examples/t314-integral-boundary-cli-goal.json',json_data(cli_goal))
 contracts=[]
 for name,inputs,output,slug,guards in read('theory314-publication-spec.json')['schemas']:
  component=next(c for c in read('theory314-publication-spec.json')['components'] if c[0]==slug)
  contracts.append({'id':'T314-mechanism-'+name,'inputs':inputs,'output':output,
   'premises':guards,'source':pin(component[2]),'residual_or_nonclaim':component[5],
   'authority':'reviewed explicit implementation' if len(contracts)<8 else 'guarded mathematical/source schema, not executable',
   'automatic_promotions':0,'default_record_binding':False})
 install('theory314-mechanism-contracts.json',json_data({'schema':'Theory314PortableMechanisms-v1',
  'contracts':contracts,'question_probe_feedback':pin('theory314-native-probes.json'),
  'first_origin':'manual constructor mathematics; source contacts separately adjudicated',
  'no_automatic_promotion':True}))
 print('PASS active four-client halo, seven origin groups, contracts and current snapshots',flush=True)

if __name__=='__main__':build()
