from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory400';H=D/'root'
def read(p):return json.loads(p.read_bytes())
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
a=H/'selected-records-input-v1.json';q=D/'publication-support-followup/current-field-replacement-proposal-v2.json';audit=D/'publication-support-followup/all-current-fields-audit-v2.json';mp=pin(H/'mathematical-adjudication-v2.md');j=read(a);p=read(q);assert p['selected']==pin(a)
by={r['ordinal']:r for r in j['records']};changes=[]
for row in p['replacements']:
 r=by[row['ordinal']];assert r['id']==row['id'];fields=copy.deepcopy(row['fields'])
 if row['ordinal']in[26,27]:fields['actual_receiver']=fields['actual_receiver'].replace('retains a rank-one boundary-memory defect and both kernel and cokernel.','retains a rank-one boundary-memory defect. Both kernel and cokernel remain obligations of the original comparison.')
 changes.append(dict(id=r['id'],ordinal=r['ordinal'],previous_fields={k:copy.deepcopy(r[k])for k in fields},current_fields=fields,reasons=row['reasons']))
 r.update(fields)
links={14:['t400-original-thorin-quantile'],10:['t400-summable-doob-continuation'],70:['t400-summable-doob-continuation'],40:['t400-original-observer-dag'],44:['t400-original-observer-dag'],15:['t400-puncture-one-motive'],22:['t400-puncture-one-motive'],72:['t400-nested-partition-memory'],75:['t400-nested-partition-memory']}
contracts=read(H/'candidate-service-contracts-v2.json');ids={s['id']for s in contracts['services']};runtime=pin(D/'review-runtime/review-v1.json');assert read(R/runtime['path'])['reviewed_contracts']==pin(H/'candidate-service-contracts-v2.json')
for r in j['records']:
 r['current_guard_adjudication']=mp;r['current_field_qualification']=mp
 r['evidence'] += [mp,pin(audit)]
 r['callable_services']=links.get(r['ordinal'],[])
 assert set(r['callable_services'])<=ids
 r['callable_service_admission']='Root accepts the exact contract/runtime-reviewed subconstruction for separately callable registry admission; publication must verify the linked ID. It does not execute the complete written record or add native composition.'if r['callable_services']else'No new callable assigned to this written record; linked evidence may use separately admitted bounded subconstruction services.'
 if r['callable_services']:r['evidence'] += [pin(H/'candidate-service-contracts-v2.json'),runtime]
j.update(previous_selection=pin(a),root_decisions=mp,current_field_audit=pin(audit),current_field_proposal=pin(q),current_field_changes=changes,exact_callable_contracts=pin(H/'candidate-service-contracts-v2.json'),exact_runtime_review=runtime)
p=H/'selected-records-input-v2.json';assert not p.exists();p.write_text(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n');print(pin(p))
old=H/'conditioned-halo-v1.json';halo=read(old);halo['previous_revision']=pin(old);halo['root_mathematics']=mp
for c in halo['clients']:c['current_results']=pin(p)
out=H/'conditioned-halo-v2.json';assert not out.exists();out.write_text(json.dumps(halo,indent=2,sort_keys=True,ensure_ascii=False)+'\n');print(pin(out))
