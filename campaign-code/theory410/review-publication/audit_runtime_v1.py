"""Independent arithmetic/contract/pin audit; never imports runtime implementations."""
import json,gzip,hashlib
from pathlib import Path
from fractions import Fraction
from collections import Counter
import sympy as S
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;T=R/'campaign-code/theory410/runtime';checks=[];pins={}
def load(p):return json.loads((R/p).read_text())
def need(ok,label):
 checks.append(dict(check=label,passed=bool(ok)))
 if not ok: print('FAIL:',label)
def pinok(x):
 k=x['path'];p=R/k
 if k not in pins:
  b=p.read_bytes();pins[k]=(len(b),hashlib.sha256(b).hexdigest())
 return pins[k]==(x['bytes'],x['sha256'])
def walk(v):
 if isinstance(v,dict):
  if {'path','sha256','bytes'}<=v.keys():need(pinok(v),'pin '+v['path'])
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
pol=load(T/'trajectory/eight-contract-policy-v1.json');fr=load(T/'trajectory/frozen-eight-contract-cases-v1.json');ev=load(T/'trajectory/eighth-contract-evaluation-v1.json');oracle=load(D/'router-oracle-before-outcomes-v1.json')
need(pol['contracts'][:7]==load('campaign-code/theory409/root/runtime87/policy-v1.json')['contracts'],'seven inherited contract objects identical')
features=fr['features'];byid={x['id']:x for x in fr['cases']};oldoracle={x['id']:x for x in oracle['cases']};rows=[]
data=load('campaign-code/theory410/root/marking/catalog-Chow-data-v2.json');G=S.Matrix(data['generator_Hodge40']);B=S.Matrix([[S.Rational(x)for x in r]for r in data['Hodge40_basis_integral134']])
need(G.shape==(352,40)and G.rank()==40,'generator matrix rank 40 over Q');need(B.shape==(40,134)and B.rank()==40,'integral134 basis injection rank 40 over Q')
coords={}
for c in fr['cases']:
 if 'input'not in c or c['id']=='chow-hostile':continue
 q=load(c['input']['path']);delta=S.Matrix(1,352,[a-b for a,b in zip(q['left'],q['right'])]);a=delta*G;b=a*B
 coords[c['id']]=dict(residual40=[int(x)for x in a],residual134=[str(x)for x in b],equal=not any(a))
 need((not any(a))==(not any(b)),c['id']+' 40/134 zero agreement')
 need(not coords[c['id']]['equal']or not any(list(delta)[-4:]),c['id']+' graph and fixed-axis coefficient guard')
for row in ev['rows']:
 c=byid[row['case_id']];vis=list(range(7))if c['visibility']=='temporal'else[0]if c['visibility']=='whole-lineage'else list(range(8))
 hits=[i for i in vis if all(pol['contracts'][i][k]==c['request'][k]for k in features)]
 fc=0;pos=0;reads=0
 for i in vis:
  for k in features:
   a=pol['contracts'][i][k].encode();b=c['request'][k].encode();fc+=1;pos+=max(len(a),len(b));reads+=len(a)+len(b)
 need(row['literal_field_comparisons']==fc and row['byte_positions_compared']==pos and row['declared_utf8_byte_reads']==reads and row['visible_contracts']==vis,c['id']+' independent full scan '+row['policy'])
 expected='bounded-abstention'if not hits else'historical-contract-retained-not-reexecuted'if c['kind']=='historical'else'typed-partial-not-executed'if c['kind']in['partial','zero-budget']else'guard-rejected'if c['id']=='chow-hostile'else'checked-equal'if coords[c['id']]['equal']else'checked-unequal'
 need(expected==row['status']and row['checker_calls']==oldoracle[c['id']]['checker_calls'],c['id']+' decision/calls '+row['policy'])
 if c['id']in coords:
  out=json.loads(gzip.decompress((R/row['output']['path']).read_bytes()));x=coords[c['id']]
  need(out['cohomology_residual40']==x['residual40']and out['cohomology_residual134']==x['residual134']and out['equal_in_catalog_Chow']==x['equal'],c['id']+' independently reconstructed coordinates '+row['policy'])
 rows.append(dict(case=c['id'],policy=row['policy'],expected_status=expected,checker_calls=row['checker_calls']))
# Verify inverse substitutions; do not trust the compatibility view's self-test booleans.
compat=load('campaign-code/theory410/review-runtime/compatibility-routing-qualification-v1.json')
replacements={p['after']['path']:p['before']for p in compat['pairs']}
def inverse(v):
 if isinstance(v,dict):
  if set(v)=={'path','bytes','sha256'}and v.get('path')in replacements:return replacements[v['path']]
  return{k:inverse(x)for k,x in v.items()}
 if isinstance(v,list):return[inverse(x)for x in v]
 return v
for p in compat['pairs']:
 need(pinok(p['before'])and pinok(p['after']),'compatibility pins '+p['role'])
 before=(R/p['before']['path']).read_bytes();after=(R/p['after']['path']).read_bytes()
 need(before==after if p['kind']=='exact-byte-path-alias'else json.loads(before)==inverse(json.loads(after)),'inverse alias '+p['role'])
roles=load('campaign-code/theory410/review-runtime/publication-role-map-v1.json');walk(roles)
for ref in roles['roles'].values():
 if ref['path'].endswith('.json'):walk(load(ref['path']))
reg=load('campaign-code/theory410/runtime/proposed-service-registry-v2.json');prev=load('atlas-deltas/theory409/checked-source-services-v1.json');services=load('campaign-code/theory410/runtime/candidate-service-contract-proposals-v3.json')['services']
need(len(prev['services'])==241 and len(reg['services'])==244,'241 inherited / 244 proposed services')
need(reg['services'][:241]==prev['services'],'all 241 inherited service objects identical without replay')
need(reg['services'][241:]==services,'three appended services match reviewed contracts')
for s in services:
 walk(s);need(s['automatic_promotions']==0 and not s['native_composable']and not s['native_source_port'],s['id']+' detached authority')
 if s['id']=='t410-uniform-literal-seven-rule':need(any(r['path']=='campaign-code/theory398/root/marked-flux-metric-v1.json'for r in s['dependencies']),'uniform repaired transitive metric pin')
oper=load(T/'trajectory/evaluation-v2.json');vals=list(oper['policy_results'].values());need(oper['canonical_cases']==28 and oper['raw_trajectory_records']==56 and oper['executed_mathematical_families']==3 and oper['actual_checker_calls']==30,'operational 28 states / 56 traces / 3 executed families / 30 calls')
for a,b in zip(vals[0]['outcomes'],vals[1]['outcomes']):
 for key in ['case','checker_budget','checker_calls','terminal_class','field_comparisons','utf8_positions','utf8_bytes_read']:need(a[key]==b[key],'equal-policy '+a['case']+' '+key)
 if a['execution']:
  for key in ['exit_code','raw_stdout_sha256','raw_stdout_bytes','primitive_execution_counts']:need(a['execution'][key]==b['execution'][key],'equal-policy '+a['case']+' '+key)
need(all(oper[k]is False for k in ['training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed'])and oper['training_effective_sample_size']==0,'no learned model/gain and ESS zero')
need(load(T/'uniform-dependency-repair-v2.json')['cumulative_policy_calls']==40,'40 cumulative operational calls after repair')
native=load(T/'native-api-review-v1.json');need(native['current_entrypoint_rule_union']==430 and native['current_entrypoint_interface_union']==440 and native['new_native_rules']==native['new_native_interfaces']==0,'native counts 430/440 unchanged')
result=dict(schema='Theory410IndependentRuntimeArithmeticAudit-v1',status='PASS'if all(c['passed']for c in checks)else'FAIL',checks=checks,unique_pins_verified=len(pins),router_rows=rows,coordinate_cases=coords,oracle_taxonomy_qualification='The frozen pre-outcome oracle classified zero-budget as bounded abstention; the runtime preserves its matched contract as an unexecuted typed partial. Both make zero calls and no authority change. Historical contracts are retained provenance, not current missing-producer claims.',automatic_promotions=0,old_services_replayed=0)
(D/'independent-runtime-arithmetic-audit-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items()if k not in['checks','router_rows','coordinate_cases']}));print('checks',len(checks),'failures',sum(not x['passed']for x in checks))
