"""Coverage/pin validator; --check is read-only and additionally checks the seal."""
from pathlib import Path
import json,gzip,hashlib,argparse
D=Path(__file__).parent

def read(p):return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');arg=ap.parse_args()
 A=read('campaign-code/theory399/root/assignment-integral-history-v1.json');freeze=read(D/'question-freeze-v1.json');assert freeze['tests']==A['tests'];assert freeze['binding_pairs']==A['binding_pairs'];assert freeze['source_action_ordinals']==A['literal_source_action_ordinals']
 T=read(D/'proposed-records-v1.json')['records'];assert len(T)==24;assert {r['ordinal']for r in T}=={r['ordinal']for r in A['tests']}
 for r in T:
  assert r['original_current_test']==next(t for t in A['tests']if t['ordinal']==r['ordinal']);assert not r['original_parent_closed'];assert r['evidence']and r['remaining_operand']and r['next_exact_test'];assert r['automatic_promotions']==0
 C=read(A['inputs']['current_coverage']['path']);B={(r['commitment_id'],r['facet_id']):r for r in C['rows']};rows=read(D/'complete-binding-handoff-v1.json.gz')['rows'];assert len(rows)==750;assert {(r['commitment_id'],r['facet_id'])for r in rows}=={tuple(p)for p in A['binding_pairs']}
 for r in rows:
  old=B[(r['commitment_id'],r['facet_id'])]
  for a,b in [('original_parent_question','original_parent_question'),('original_parent_completion_test','original_parent_completion_test'),('literal_completion_test','original_completion_test'),('original_question','original_question'),('all_context_indices','all_context_indices')]:assert r[a]==old[b],(r['binding_index'],a)
  assert not r['original_parent_closed'];assert not r['original_predicate_satisfied'];assert r['independent_experiment_count']==0
 F=read(D/'facet-producer-guard-passes-v1.json')['profiles'];assert len(F)==259;assert {r['facet_id']for r in F}=={r['facet_id']for r in rows}
 S=read(D/'literal-source-coverage-v1.json')['source_actions'];assert len(S)==22;assert {r['source_action_ordinal']for r in S}==set(A['literal_source_action_ordinals'])
 SRC=read(A['inputs']['literal_and_supplemental_sources']['path']);by={r['source_action_ordinal']:r for r in SRC['source_actions']}
 for r in S:assert r['original_current_source_record']==by[r['source_action_ordinal']];assert not r['literal_source_action_closed']
 SUP=read(D/'supplemental-source-coverage-v1.json')['sources'];assert len(SUP)==3;assert {r['id']for r in SUP}==set(A['supplemental_source_ids'])
 CONS=read(D/'discovery-consumer-results-v1.json')['rows'];want=A['additional_accepted_scope']['mandatory_current_discovery_pairs'];assert len(CONS)==len(want)==141
 for p in want:assert any(all(r[k]==v for k,v in p.items())for r in CONS)
 PAR=read(D/'additional-parent-passes-v1.json')['records'];assert {r['commitment_id']for r in PAR}=={'t356-true-recorder','t356-affine-native-chain','t356-source-affine-preimage','compiler-general-five-fillers','eml-generator-completeness-invariant'};assert all(not r['original_parent_closed']for r in PAR)
 NEW=read(D/'new-discoveries-and-consumers-v1.json')['rows'];assert len(NEW)==14;assert all(r['next_consumers']for r in NEW);assert all(c['original_predicates_retained']and not c['whole_parent_closed']and c['full_original_consumer_record']['ordinal']==c['test_ordinal']for r in NEW for c in r['next_consumers'])
 E=read(D/'effort-accounting-v1.json');assert sum(r['substantive_units']for r in E['rows'])==E['substantive_work_units']==61;assert sum(r['paper_execution_units']for r in E['rows'])==E['paper_to_execution_units']==36;assert E['paper_to_execution_units']/E['substantive_work_units']>=.25
 INV=read(D/'public-checker-invocations-v1.json');assert len(INV['rows'])==2;assert all(r['passed']for r in INV['rows']);assert {r['returncode']for r in INV['rows']}=={0,1}
 # Validate each distinct file digest referenced in any current packet or preserved input.
 pins={};checked=set();errors=[];parsed=0
 def walk(x):
  if isinstance(x,dict):
   if isinstance(x.get('path'),str)and isinstance(x.get('sha256'),str)and len(x['sha256'])==64:
    key=(x['path'],x['sha256']);pins[key]=x
   for v in x.values():walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 for p in D.iterdir():
  if p.name in ['validation-v1.json','manifest-v1.json','seal-v1.json']:continue
  if p.name.endswith(('.json','.json.gz')):walk(read(p));parsed+=1
 for (name,sha),entry in pins.items():
  p=Path(name)
  if not p.exists():errors.append(['missing',name]);continue
  actual=digest(p)
  if actual!=sha:errors.append(['digest',name,sha,actual]);continue
  if 'bytes'in entry and p.stat().st_size!=entry['bytes']:errors.append(['bytes',name])
  checked.add(name)
 if errors:
  print(json.dumps({'pin_errors':errors},indent=2));raise AssertionError('pinned dependency mismatch')
 if (D/'seal-v1.json').exists():
  seal=read(D/'seal-v1.json');assert digest(D/'manifest-v1.json')==seal['manifest']['sha256'];manifest=read(D/'manifest-v1.json')
  for e in manifest['files']:assert digest(e['path'])==e['sha256'],e['path']
 result={'schema':'Theory399IntegralValidation-v1','tests':24,'binding_pairs':750,'unique_facets':259,'literal_sources':22,'supplements':3,'mandatory_discovery_consumers':141,'additional_parents':5,'new_discoveries':14,'new_discovery_consumers':sum(len(r['next_consumers'])for r in NEW),'parsed_json_files':parsed,'distinct_pinned_files':len(checked),'pin_records':len(pins),'protected_units':36,'substantive_units':61,'all_original_predicates_preserved':True,'whole_parent_closures':0,'public_cli_valid_and_hostile':True,'passed':True,'automatic_promotions':0}
 if not arg.check:(D/'validation-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
