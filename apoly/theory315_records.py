"""Append-only four-client halo, origin-grouped traces and source contracts."""
import json,re
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p):return json.loads((ROOT/p).read_text())
def pre_records():
 blind=['theory315-blind-hodge-kahler.md','theory315-blind-lie-condensed.md','theory315-orthogonal-blind.md']
 install('theory315-blind-halo.json',json_data({'schema':'Theory315BlindHalo-v1','packets':[pin(p) for p in blind],
  'baseline':pin('theory315-baseline.json'),'blind_boundary':'all three packets frozen and committed before expected conclusions or literature exposure',
  'standing_clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
  'authority':'advisory independent questions; main receiver-local integration required','automatic_promotions':0}))
 packets=['theory315-corpus-hodge.md','theory315-corpus-geometry.md','theory315-corpus-hom.md']
 source_paths=['../poly-assist/sources/arxiv/2609.23124/source/SurfaceNew.tex',
 '../poly-assist/sources/arxiv/2609.22003v1/source/Alt.tex',
 '../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex',
 '../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex']
 install('theory315-corpus.json',json_data({'schema':'Theory315Corpus-v1','packets':[pin(p) for p in packets],
  'source_pins':[pin(p) for p in source_paths],'exact_scope':pin('theory315-corpus.md'),
  'transfer_source_review':pin('theory315-review-hom-transfer.md'),
  'read_only_mirror':True,'downloads':0,'automatic_promotions':0}))

def build():
 pre_records()
 parent='theory314-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
 deltas={'classical-hodge':'Supplied degree3 and mixed-degree maps produce two independent special-fibre cycle classes; uniform10635/4072 unchanged.',
 'categorical-kahler':'Same-object two-filtered commutative contraction and all-arity inclusion naturality; geometric/DB identification remains open.',
 'discrete-lie':'Actual Grushin operator spectrum/regularization and central trace modules, not an ambient rigidity theorem.',
 'condensed-perfectoid':'No applicable new native producer; standing unbounded comparison/realization obligations unchanged.'}
 for c in clients:
  delta=deltas.get(c['client_id'],'No broad hard-gate discharge; named local pilot only.')
  c.update(blind_result='fresh bounded four-client sentinel before corpus',conditioned_deep_attack=c['client_id']=='classical-hodge',
   delta=delta,residual_after=delta,receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
   frontier_evidence=[pin('theory315-main-integration.md')])
 install('theory315-conditioned-halo.json',json_data({'schema':'Theory315ConditionedHalo-v1','clients':clients,
  'parent':pin(parent),'blind':pin('theory315-blind-halo.json'),'corpus':pin('theory315-corpus.json'),
  'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
 manifest=deepcopy(read('halo-deltas/theory314/manifest.json'))
 manifest.update(schema='Theory315HaloManifest-v1',parent_manifest=pin('halo-deltas/theory314/manifest.json'),
  active_parent_receipt=pin(parent),conditioned_receipt=pin('theory315-conditioned-halo.json'),
  packets=[pin('theory315-blind-halo.json'),pin('theory315-corpus.json')])
 install('halo-deltas/theory315/manifest.json',json_data(manifest))
 probes=read('theory315-native-probes.json');rows=[]
 for kind,key in [('result','events'),('hostile','hostile_events')]:
  for i,event in enumerate(probes[key]):
   rows.append({'id':f't315-{kind}-{i}','origin_family':event['origin_family'],
    'question_pre_proof':bool(event.get('question_pin')),'execution_post_proof':True,
    'chronology':event.get('chronology','post-proof deterministic receiver exercise'),
    'question':event['question'],'proposal':event['proposal'],'probe':event['probe'],'feedback':event['feedback'],
    'source':pin('theory315-native-probes.json'),'automatic_promotions':0})
 install('theory315-trajectories.jsonl',b''.join(json.dumps(x,sort_keys=True).encode()+b'\n' for x in rows))
 install('theory315-policy.json',json_data({'schema':'Theory315Policy-v1','source':pin('theory315-policy.md'),
  'trajectories':pin('theory315-trajectories.jsonl'),'raw_episodes':len(rows),
  'origin_family_count':len({r['origin_family'] for r in rows}),
  'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
  'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
  'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
  'useful_partials':'one remaining native constructor on each two-stage path at checker budget1',
  'prospective_questions':pin('theory315-prospective-questions.json'),
  'leakage_audit':'two full questions pre-proof, all executions post-proof; no independently trained policy or ranking comparison',
  'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
  'weights_written':False,'readiness':'closed','automatic_promotions':0}))
 config=read('search-current.json');assert config['backend']=='theory315_live_search_current'
 install('theory315-current-config.json',json_data(config))
 install('theory315-search-manual-snapshot-v1.md',(ROOT/'search-manual.md').read_bytes())
 contracts=[];spec=read('theory315-publication-spec-v2.json')
 for name,ins,out,slug,guards in spec['schemas']:
  comp=next(c for c in spec['components'] if c[0]==slug)
  contracts.append({'id':'T315-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
   'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
   'authority':'reviewed literal implementation' if len(contracts)<10 else 'guarded mathematical schema, not executable',
   'automatic_promotions':0,'default_record_binding':False})
 install('theory315-mechanism-contracts.json',json_data({'schema':'Theory315PortableMechanisms-v1',
  'contracts':contracts,'question_probe_feedback':pin('theory315-native-probes.json'),
  'first_origin':'manual, independent and source-assisted mathematics','automatic_promotions':0}))
 print('PASS recurrent lanes, policy, contracts and snapshots',flush=True)
if __name__=='__main__':build()
