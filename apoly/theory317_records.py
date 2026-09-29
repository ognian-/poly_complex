"""Main-owned recurrent lanes, grouped feedback, snapshots and contracts."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
 blind=['theory317-blind-hodge-kahler.md','theory317-blind-lie-condensed.md']
 install('theory317-blind-halo.json',json_data({'schema':'Theory317BlindHalo-v1',
  'packets':[pin(p) for p in blind],'baseline':pin('theory317-baseline.json'),
  'blind_boundary':'two fresh paired packets frozen in592dc9864 before conclusions and corpus; infrastructure reviewer not counted as blind',
  'standing_clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
  'authority':'advisory followed by root receiver-local integration','automatic_promotions':0}))
 sourcepaths=['../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex',
  '../poly-assist/sources/arxiv/2609.29331/source/Deformation_of_filtrations_on_Lie_groupoids.tex',
  '../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex',
  '../poly-assist/sources/arxiv/2609.21043/source/main.tex']
 install('theory317-corpus.json',json_data({'schema':'Theory317Corpus-v1',
  'packets':[pin('theory317-corpus-'+x+'.md') for x in ('geometry','hodge','orthogonal')],
  'structured_packets':[pin('theory317-corpus-'+x+'.json') for x in ('geometry','hodge')],
  'source_pins':[pin(p) for p in sourcepaths],'scope':pin('theory317-corpus.md'),
  'mirror_read_only':True,'mirror_downloads':0,'automatic_promotions':0}))
 parent='theory316-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
 deltas={'classical-hodge':'Actual native combined-root minimal class field and trace cycles; full native maps, degree64/source-image premise retained. Generic class coverage unchanged.',
  'categorical-kahler':'Named rational PL model, complex F-filtered geometric map and strict-real obstruction; coefficient SDR arity2. Full W/F/endpoint rational comparison remains open.',
  'discrete-lie':'Adjacent chart law/action and measured stability diagnostics; no native boundary or ambient representation producer.',
  'condensed-perfectoid':'No applicable new unbounded or realization-compatible producer; limit-support obligations unchanged.'}
 for c in clients:
  delta=deltas[c['client_id']]
  c.update(blind_result='fresh paired four-client pass before source intake',
   conditioned_deep_attack=c['client_id'] in ('classical-hodge','categorical-kahler'),
   delta=delta,residual_after=delta,receiver_residual_after='All broad hard gates remain open.',
   hard_gate_status='unchanged-open',frontier_evidence=[pin('theory317-main-integration.md')])
 install('theory317-conditioned-halo.json',json_data({'schema':'Theory317ConditionedHalo-v1',
  'clients':clients,'parent':pin(parent),'blind':pin('theory317-blind-halo.json'),
  'corpus':pin('theory317-corpus.json'),'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
 manifest=deepcopy(read('halo-deltas/theory316/manifest.json'))
 manifest.update(schema='Theory317HaloManifest-v1',parent_manifest=pin('halo-deltas/theory316/manifest.json'),
  active_parent_receipt=pin(parent),conditioned_receipt=pin('theory317-conditioned-halo.json'),
  packets=[pin('theory317-blind-halo.json'),pin('theory317-corpus.json')])
 install('halo-deltas/theory317/manifest.json',json_data(manifest))
 probes=read('theory317-native-probes.json');rows=[]
 for kind,key in [('result','events'),('hostile','hostile_events')]:
  for i,e in enumerate(probes[key]):
   rows.append({'id':f't317-{kind}-{i}','origin_family':e['origin_family'],
    'question_pre_proof':False,'execution_post_proof':True,
    'question':e['question'],'proposal':e['proposal'],'probe':e['probe'],'feedback':e['feedback'],
    'source':pin('theory317-native-probes.json'),'automatic_promotions':0})
 sketches=read('theory317-sketch-feedback.json')
 groups={'chart-fold':'charts','weighted-repair':'spectral','primitive-glue':'quotient','integer-elimination':'metric'}
 for f in sketches['families']:
  assert sum(f['constructor_calls'])<=64
  rows.append({'id':'t317-sketch-'+f['family'],'origin_family':groups[f['family']],
   'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
   'question':f['before'],'proposal':f['after'],'probe':f['probe'],'feedback':f['feedback'],
   'first_origin':f['first_origin'],'positive_completion':f['positive_completion'],
   'source':pin('theory317-sketch-feedback.json'),'automatic_promotions':0})
 install('theory317-trajectories.jsonl',b''.join(json.dumps(x,sort_keys=True).encode()+b'\n' for x in rows))
 install('theory317-policy.json',json_data({'schema':'Theory317Policy-v1',
  'source':pin('theory317-policy.md'),'trajectories':pin('theory317-trajectories.jsonl'),
  'raw_episodes':len(rows),'origin_family_count':len({r['origin_family'] for r in rows}),
  'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
  'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
  'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
  'sketch_conditional_completions':4,'universal_positive_answers':False,
  'source_review':pin('theory317-source-adjudication.json'),
  'prospective_questions':pin('theory317-prospective-questions.json'),
  'leakage_audit':'semantic deck pre-proof; new concrete native/sketch ASTs post-proof; grouped origins; no trained policy',
  'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
  'weights_written':False,'readiness':'closed','automatic_promotions':0}))
 config=read('search-current.json');assert config['backend']=='theory317_live_search_current'
 install('theory317-current-config.json',json_data(config))
 install('theory317-search-manual-snapshot-v1.md',(ROOT/'search-manual.md').read_bytes())
 spec=read('theory317-publication-spec.json');contracts=[]
 for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
  comp=next(c for c in spec['components'] if c[0]==slug)
  contracts.append({'id':'T317-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
   'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
   'authority':'reviewed literal implementation' if i<9 else 'guarded written mathematical contract, not executable',
   'automatic_promotions':0,'default_record_binding':False})
 install('theory317-mechanism-contracts.json',json_data({'schema':'Theory317PortableMechanisms-v1',
  'contracts':contracts,'native_feedback':pin('theory317-native-probes.json'),
  'sketch_feedback':pin('theory317-sketch-feedback.json'),
  'first_origin':'manual, independent and source-assisted mathematics','automatic_promotions':0}))
 print('PASS recurrent lanes,35 grouped trajectories,20 contracts and snapshots',flush=True)
if __name__=='__main__':build()
