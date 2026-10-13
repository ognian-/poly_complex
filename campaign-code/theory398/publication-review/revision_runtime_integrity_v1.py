from pathlib import Path
import json,hashlib,subprocess
root=Path(__file__).resolve().parents[3];own=Path(__file__).resolve().parent

def read(p):return json.loads((root/p).read_text())
def pin(p):
 b=(root/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
a=read('campaign-code/theory398/root/selected-records-input-v1.json');b=read('campaign-code/theory398/root/selected-records-input-v2.json');ad=read('campaign-code/theory398/root/receiver-precision-adjudication-v1.json');changes={r['ordinal']:r for r in ad['changes']}
assert len(changes)==23
for x,y in zip(a['records'],b['records']):
 assert x['ordinal']==y['ordinal'] and x['id']==y['id']
 allowed={'current_guard_adjudication','evidence'}
 if x['ordinal'] in changes:
  allowed.add('actual_receiver');d=changes[x['ordinal']];assert x['actual_receiver']==d['previous']and y['actual_receiver']==d['current']
 if x['ordinal']==4:
  allowed.add('statement');assert y['statement']==x['statement'].replace('ontoZ5','onto Z/5Z')
 assert all(x.get(k)==y.get(k)for k in x.keys()|y.keys()if k not in allowed)
 prior=[r for r in x['evidence']if 'root/mathematical-adjudication-'not in r['path']]
 current=[r for r in y['evidence']if 'root/mathematical-adjudication-'not in r['path']and 'root/receiver-precision-adjudication-'not in r['path']]
 assert prior==current
r=read('campaign-code/theory398/review-runtime/review-v1.json');ip=read(r['input_pins']['path']);assert all(z['path']not in ['search-current.json','search-manual.md']for z in ip['pins'])
for ref in ip['pins']:
 assert pin(ref['path'])==ref
old=read('atlas-deltas/theory397/checked-source-services-v1.json');new=read(r['proposed_service_registry']['path']);assert new['services'][:198]==old['services'] and len(new['services'])==200
assert {z['id']for z in new['services'][198:]}=={'t398-integral-linking-cycle','t398-five-scale-thorin-certificate'}
for z in new['services'][198:]:
 assert z['native_source_port']is False and z['automatic_promotions']==0
paths=set(subprocess.check_output(['git','diff','--no-renames','--name-only','-z','0f3e1daa15214499ab035429fdff42a5cb833adc'],cwd=root).decode().split('\0'))
paths.update(subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=root).decode().split('\0'));paths.discard('')
existing=[(p,(root/p).stat().st_size)for p in paths if(root/p).is_file()];assert all(size<100_000_000 for p,size in existing)
result=dict(schema='Theory398IndependentReceiverRevisionAndRuntimePins-v1',status='PASS',automatic_promotions=0,root_selected=pin('campaign-code/theory398/root/selected-records-input-v2.json'),receiver_precision=pin('campaign-code/theory398/root/receiver-precision-adjudication-v1.json'),exact_receiver_changes=23,finite_group_notation_correction='Record4 Z5 to finite Z/5Z',all_primary_evidence_and_unaffected_fields_preserved=True,runtime_review=pin('campaign-code/theory398/review-runtime/review-v1.json'),runtime_input_pin_count=len(ip['pins']),mutable_live_alias_pins=0,inherited_services_preserved=198,new_guarded_candidate_services=2,artifact_count_at_observation=len(existing),largest_observed_artifacts=sorted(existing,key=lambda r:r[1],reverse=True)[:5],all_individual_artifacts_under_decimal100MB=True,qualification='Size inventory is a current observation; final closure must inspect then-current outputs. No runtime claim or service admission performed by this engineering review.')
(own/'revision-runtime-integrity-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
