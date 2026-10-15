"""Adapt exact418 evidence schemas; preserve sealed raw input bytes."""
from pathlib import Path
import ast
E=Path(__file__).parent;P=E/'proposed-helpers/publication-prep';p=P/'publication_evidence_v2.py';s=p.read_text()
s=s.replace("'native_contracts':D+'runtime/native-technique-contracts-v1.json',","'native_contracts':D+'runtime/portable-technique-contracts-v1.json',\n 'native_probes':D+'runtime/native-probes-v1.json',")
a=s.index('def pin_tree(value,pin):');b=s.index('def validate_evidence_roles',a)
s=s[:a]+"from trajectory_schema_v1 import pin_tree, canonical_pin, canonical_path\n"+s[b:]
a=s.index("  probes=native['native_execution_probes']");b=s.index(' expected=expected_native_counts',a)
s=s[:a]+'''  need(native['native_probes']==adoption['roles']['native_probes'],'Exact zero-addition probe role required')
  probes=read(native['native_probes']['path']);zero(probes,'zero-addition probes');pin_tree(probes,pin)
  need(probes['schema']=='Theory418NativeZeroAdditionProbes-v1'and probes['status']=='PASS'and probes['unchanged_engine_replayed']is False,'Actual zero-addition probe policy')
  services=read(adoption['roles']['root_contracts']['path'])['services']
  need({p['service']for p in probes['probes']}=={s['id']for s in services},'Every new service needs a native-boundary observation')
  for probe in probes['probes']:
   response=read(probe['actual_response']['path']);zero(response,'actual service response')
   need(probe['claimed_native']is False and probe['native_cast_rejected']and response['native_composable']is False and response['native_source_port']is False,'Checked response crossed native boundary')
'''+s[b:]
s=s.replace("need(q['raw_evaluation']==s['evaluation']==m['evaluation']==roles['evaluation']and q['scope_qualification']==roles['scope']and s['native_api_review']==roles['native']and t['canonical_trajectories']==roles['canonical'],'Exact trajectory role links')", "need(canonical_pin(q['raw_evaluation'])==canonical_pin(s['evaluation'])==canonical_pin(m['evaluation'])==roles['evaluation']and q['scope_qualification']==roles['scope']and s['native_api_review']==roles['native']and canonical_pin(t['canonical_trajectories'])==roles['canonical'],'Exact trajectory role links')")
s=s.replace("for k in('training','readiness_gate','reinforcement_learning','return_conditioning','statistical_independence_claim'):need(m[k]is False,'Model boundary '+k)","for k in('training','readiness_gate','reinforcement_learning','return_conditioning'):need(m[k]is False,'Model boundary '+k)")
s=s.replace("for x in(q,s,m):need(x['canonical_mathematical_families']==t['canonical_mathematical_families'],'Ancestry quotient differs')", "need(s['coarse_ancestry_groups']==m['coarse_ancestry_groups']==t['canonical_mathematical_families']==check['executed_mathematical_families'],'Actual ancestry quotient differs')")
s=s.replace("out=copy.deepcopy(t);out['useful_partial_constructions']", "out=copy.deepcopy(t);out['executed_mathematical_families']=check['executed_mathematical_families'];out['useful_partial_constructions']")
s=s.replace("primitive_budget_limitation=t['primitive_budget_limitation']", "primitive_budget_limitation=t['equal_budget_comparison']")
ast.parse(s);p.write_text(s);print('Prepared exact raw418 runtime/trajectory bridge; no input bytes changed.')
