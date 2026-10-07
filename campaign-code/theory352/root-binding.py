"""Root record binding; exact lane invariants, no mathematical promotion."""
import argparse,json,gzip
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
def read(p): return json.loads((R/p).read_text())
def pin(p): return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def bind(n):
 t=f'theory{n}'; h=read(t+'-conditioned-halo.json'); p=read(t+'-policy-lane.json'); b=read(t+'-blind-halo.json'); v=read(t+'-native-probes.json'); review=read(t+'-runtime-review.json')
 assert h['automatic_promotions']==p['automatic_promotions']==b['automatic_promotions']==0
 assert len(h['clients'])==len(b.get('clients', b.get('receipts', [])))==4
 gates=[]
 for c in h['clients']:
  r=c['no_change_receipt']; assert r['hard_discharges']==0 and r['automatic_promotions']==0
  for k in ['residual_digest','spec_digest','spec_file_sha256']: assert r[k+'_before']==r[k+'_after']
  for g in c['hard_gates']: assert g['hard_discharge'] is False and g['status']=='unchanged-open'; gates.append(g['id'])
 assert len(gates)==len(set(gates))==15
 assert p['execution']['equal_checker_budget_pass'] and p['execution']['expected_guard_outcomes_pass']
 budgets=[x['checker_budget'] for x in p['baselines']]; assert len(budgets)==2 and budgets[0]==budgets[1]==p['execution']['suite_rows']
 assert p['deterministic_replay']['all_exact_result_hashes_equal']
 assert p['readiness_gate']['learned_model'] is None and p['readiness_gate']['supervised_training_run'] is False
 assert p['effective_sample_size']['conservative_independent_campaigns']==1
 assert str(review.get('status', review.get('verdict', review.get('decision', '')))).startswith('PASS')
 for r in v['executions']: assert r['checker_budget']==1 and r['envelope']['translation']['status']=='bound' and r['result']['status'] in ('constructed','obstructed')
 d=dict(schema=f'Theory{n}RecurrentLanesRootBinding-v1',automatic_promotions=0,automatic_hard_discharges=0,standing_clients=4,standing_open_gates=15,actual_current_backend_modes=len(v['executions']),training_enabled=False,learned_model=None,
 binding='root confirms frozen advisory guard/trajectory outputs agree with reviewed activated literal ports; old packets remain immutable',
 effective_samples=p['effective_sample_size'],trajectory_execution=p['execution'],equal_checker_budgets=budgets,
 recurrent_lanes=dict(blind='fresh four-client packet frozen before conditioned reading',corpus='fresh pinned exact-source/adapter and orthogonal reading; read-only mirrors',independent='fresh receiver-local reconstruction and changed-runtime tamper audit',conditioned='four unchanged-open receipts,15hard gates',trajectory='exact guarded proposals, equal-budget symbolic baselines, deterministic replay; no training',deep_benchmark_attacks='no matching standing hard-gate producer supplied',formalization='Lean/lake unavailable; no kernel authority'),
 readiness='closed; correlated local families do not establish holdout training performance',producer=pin(str(Path(__file__).relative_to(R))))
 for key,suffix in [('blind_packet','-blind-halo.json'),('source_packet','-source-packet.json'),('conditioned_halo','-conditioned-halo.json'),('trajectory_policy','-policy-lane.json'),('mathematical_review','-independent-review.json'),('runtime_review','-runtime-review.json'),('runtime_manifest','-runtime-dependencies.json'),('native_probes','-native-probes.json')]: d[key]=pin(t+suffix)
 correction=t+'-policy-lane-correction.json'
 if (R/correction).exists(): d['policy_operational_correction']=pin(correction)
 if 'full_execution_archive' in v:
  archive=v['full_execution_archive']; assert pin(archive['path'])['sha256']==archive['sha256']
  raw=gzip.decompress((R/archive['path']).read_bytes()); assert len(raw)==archive['uncompressed_bytes'] and sha256(raw).hexdigest()==archive['uncompressed_sha256']
  full=json.loads(raw); assert len(full['executions'])==len(v['executions'])
  for row in v['executions']:
   ref=row['full_receipt_reference']; original=full['executions'][ref['execution_index']]
   digest=lambda value:sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()
   assert digest(original)==ref['canonical_execution_sha256'] and digest(original['result'])==ref['canonical_result_sha256'] and digest(original['envelope'])==ref['canonical_envelope_sha256']
  d['full_execution_archive']=archive; d['exact_native_archive_reconstruction_verified']=True
 d['producer_code']=[pin(str(x.relative_to(R))) for x in sorted((R/('campaign-code/'+t)).glob('*.py'))]
 out=R/(t+'-recurrent-lanes-root-binding.json'); assert not out.exists(); out.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n'); print('PASS root lane binding',n)
if __name__=='__main__':
 p=argparse.ArgumentParser(); p.add_argument('theory',type=int); bind(p.parse_args().theory)
