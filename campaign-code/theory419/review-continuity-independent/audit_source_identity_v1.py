"""Independent source identities, exact retained prefix and attribution audit."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;B=R/'campaign-code/theory419'
def pin(p):
 p=Path(p);p=(p if p.is_absolute() else R/p).resolve();b=p.read_bytes();return {'path':str(p.relative_to(R)) if p.is_relative_to(R) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def load(p):return json.loads((R/p).read_text())
def resolve(r):
 a=pin(r['manifest']['path']);assert all(a[k]==r['manifest'][k] for k in ('bytes','sha256'));x=load(r['manifest']['path'])
 for t in r['json_pointer'].split('/')[1:]:t=t.replace('~1','/').replace('~0','~');x=x[int(t)] if isinstance(x,list) else x[t]
 return x
old=load('campaign-code/theory418/review-continuity/source-followups-v1.json');new=load('campaign-code/theory419/review-continuity/source-followups-prepared-v1.json');identity=load('campaign-code/theory419/review-continuity/source-identity-applications-v1.json')
assert old['source_actions']==new['source_actions'] and len(old['source_actions'])==46
assert new['additional_source_followups'][:len(old['additional_source_followups'])]==old['additional_source_followups']
oldids={r['id'] for r in old['additional_source_followups']};ids=[r['id'] for r in new['additional_source_followups']];assert len(ids)==len(set(ids))==127 and len(oldids)==121
newids=set(ids)-oldids;assert newids==set(identity['new_ids'])==set(new['new_sources_appended']) and len(newids)==6
aliases=identity['aliases'];assert aliases['2609.17703v1']=='2609.17703v1-prym-polarization';assert aliases['math/0105031v2']=='kedlaya-2001-monsky-washnitzer';assert aliases['2609.33491v1']=='fonollosa-2609.33491-Kummer-valuation-marking'
assert all(v in oldids or v in newids or isinstance(v,int) for v in aliases.values())
for r in identity['exact_identity_addenda']:
 if r['inherited_record'] is not None:assert resolve(r['inherited_record'])['id']==r['canonical']
 for q in r['exact_current_application_refs']:resolve(q)
bodychecks=[]
for r in identity['rows']:
 resolve(r['primary_application']);p=r['exact_source_body']
 if not p:continue
 a=pin(p['path']);assert a['bytes']==p['bytes'];digest=p.get('sha256',p.get('canonical_body_sha256'));assert digest==a['sha256'],p['path'];bodychecks.append(a)
 assert r['source_reading_or_registration_credit']==0
schreieder=[r for r in load('campaign-code/theory419/root/new-source-followups-v1.json')['rows'] if r['source_id']=='schreieder-thesis-equivariant-blowup'][0]
assert schreieder['source_implementation_credit']==0
out=dict(schema='Theory419IndependentSourceIdentityAudit-v1',status='PASS-ADVISORY',automatic_promotions=0,old_source_identities=167,current_source_identities=173,unchanged_literal_actions=46,unchanged_supplemental_prefix=121,new_supplemental_ids=sorted(newids),body_pins_checked=len(bodychecks),identity_aliases_preserve_body_and_application_provenance=True,source17703_reused=True,kedlaya_reused=True,fonollosa_reused=True,source19560_reused='2609.19560v1' in oldids,schreieder_execution_credit=0,new_body_discovery_credit=0,scope='Active source-followup identity registration and exact historical prefix preservation; not new corpus appearance, proof promotion, or effort credit. Final source-consumer union is checked after assembly.',evidence=[pin('campaign-code/theory419/review-continuity/'+p) for p in ['source-identity-applications-v1.json','source-followups-prepared-v1.json']]+[pin('campaign-code/theory419/root/new-source-followups-v1.json')])
assert not (D/'source-identity-audit-v1.json').exists();(D/'source-identity-audit-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
