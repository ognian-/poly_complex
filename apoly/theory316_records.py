"""Main-owned source, four-client, trajectory and mechanism records."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p):return json.loads((ROOT/p).read_text())

def pre_records():
 blind=['theory316-blind-hodge-kahler.md','theory316-blind-lie-condensed.md']
 install('theory316-blind-halo.json',json_data({'schema':'Theory316BlindHalo-v1','packets':[pin(p) for p in blind],
  'baseline':pin('theory316-baseline.json'),'blind_boundary':'two fresh paired packets frozen in1c6328f87 before conclusions and corpus; reused transfer reader not counted as blind',
  'standing_clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
  'authority':'advisory; root receiver-local integration required','automatic_promotions':0}))
 packets=['theory316-corpus-'+n+'.md' for n in ('geometry','hodge','transfer','orthogonal')]
 paths=['../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex',
  '../poly-assist/sources/arxiv/2609.23238v1/source/main.tex',
  '../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex',
  '../poly-assist/sources/arxiv/2609.21043/source/main.tex']
 install('theory316-corpus.json',json_data({'schema':'Theory316Corpus-v1','packets':[pin(p) for p in packets],
  'source_pins':[pin(p) for p in paths],'scope':pin('theory316-corpus.md'),
  'web_primary_sources':['https://stacks.math.columbia.edu/tag/02TV','https://stacks.math.columbia.edu/tag/0FI4',
   'https://www.math.stonybrook.edu/~dennis/publications/PDF/DS-pub-0024.pdf',
   'https://math.ucr.edu/home/baez/octonions/node14.html'],
  'web_scope':'specific primary statements read; no local source hash invented',
  'mirror_read_only':True,'mirror_downloads':0,'automatic_promotions':0}))

def build():
 pre_records()
 parent='theory315-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
 deltas={'classical-hodge':'Actual normalized-product cycle-class minimal fields and trace cycles; native-channel descent and generic Hodge still open.',
 'categorical-kahler':'Active differential filtered formality plus separate real projective-bundle companion; rational filtered geometric DB absent.',
 'discrete-lie':'Adjacent diffuse law spectral/stability diagnostic; no native ambient rigidity or group action producer.',
 'condensed-perfectoid':'No applicable new producer; unbounded comparison and realization obligations unchanged.'}
 for c in clients:
  delta=deltas[c['client_id']]
  c.update(blind_result='fresh paired four-client sentinel before corpus',
   conditioned_deep_attack=c['client_id'] in ('classical-hodge','categorical-kahler'),
   delta=delta,residual_after=delta,receiver_residual_after='All broad hard gates remain open.',
   hard_gate_status='unchanged-open',frontier_evidence=[pin('theory316-main-integration.md')])
 install('theory316-conditioned-halo.json',json_data({'schema':'Theory316ConditionedHalo-v1','clients':clients,
  'parent':pin(parent),'blind':pin('theory316-blind-halo.json'),'corpus':pin('theory316-corpus.json'),
  'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
 manifest=deepcopy(read('halo-deltas/theory315/manifest.json'))
 manifest.update(schema='Theory316HaloManifest-v1',parent_manifest=pin('halo-deltas/theory315/manifest.json'),
  active_parent_receipt=pin(parent),conditioned_receipt=pin('theory316-conditioned-halo.json'),
  packets=[pin('theory316-blind-halo.json'),pin('theory316-corpus.json')])
 install('halo-deltas/theory316/manifest.json',json_data(manifest))
 probes=read('theory316-native-probes.json');rows=[]
 for kind,key in [('result','events'),('hostile','hostile_events')]:
  for i,e in enumerate(probes[key]):
   rows.append({'id':f't316-{kind}-{i}','origin_family':e['origin_family'],
    'question_pre_proof':False,'execution_post_proof':True,
    'question':e['question'],'proposal':e['proposal'],'probe':e['probe'],'feedback':e['feedback'],
    'source':pin('theory316-native-probes.json'),'automatic_promotions':0})
 sketches=read('theory316-sketch-feedback.json')
 family_map={'W':'Work2','M':'metric','S':'RDIC','O':'quotient'}
 for f in sketches['families']:
  assert sum(f['constructor_calls'])<=64
  rows.append({'id':'t316-sketch-'+f['family'],'origin_family':family_map[f['family']],
   'question_pre_proof':False,'execution_post_proof':True,'question':f['before'],
   'proposal':f['after'],'probe':f['probe'],'feedback':f['feedback'],
   'first_origin':f['first_origin'],'positive_completion':f['positive_completion'],
   'source':pin('theory316-sketch-feedback.json'),'automatic_promotions':0})
 install('theory316-trajectories.jsonl',b''.join(json.dumps(x,sort_keys=True).encode()+b'\n' for x in rows))
 install('theory316-policy.json',json_data({'schema':'Theory316Policy-v1','source':pin('theory316-policy.md'),
  'trajectories':pin('theory316-trajectories.jsonl'),'raw_episodes':len(rows),
  'origin_family_count':len({r['origin_family'] for r in rows}),
  'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
  'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
  'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
  'sketch_completions':sum(f['positive_completion'] for f in sketches['families']),
  'sketch_native_separators':1,'source_review':pin('theory316-source-adjudication.json'),
  'prospective_questions':pin('theory316-prospective-questions.json'),
  'leakage_audit':'pre-proof prose/interface questions, but all new native ASTs and sketches post-proof; no trained policy',
  'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
  'weights_written':False,'readiness':'closed','automatic_promotions':0}))
 config=read('search-current.json');assert config['backend']=='theory316_live_search_current'
 install('theory316-current-config.json',json_data(config))
 install('theory316-search-manual-snapshot-v1.md',(ROOT/'search-manual.md').read_bytes())
 spec=read('theory316-publication-spec-v2.json');contracts=[]
 for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
  comp=next(c for c in spec['components'] if c[0]==slug)
  contracts.append({'id':'T316-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
   'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
   'authority':'reviewed literal implementation' if i<11 else 'guarded mathematical schema, not executable',
   'automatic_promotions':0,'default_record_binding':False})
 install('theory316-mechanism-contracts.json',json_data({'schema':'Theory316PortableMechanisms-v1',
  'contracts':contracts,'native_feedback':pin('theory316-native-probes.json'),
  'sketch_feedback':pin('theory316-sketch-feedback.json'),
  'first_origin':'manual, independent and source-assisted mathematics','automatic_promotions':0}))
 print('PASS recurrent lanes, grouped trajectories, contracts and snapshots',flush=True)
if __name__=='__main__':build()
