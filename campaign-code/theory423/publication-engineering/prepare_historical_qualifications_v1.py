"""Propose append-only current receiver projections along exact selected ancestry."""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import json,copy,argparse
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;D='campaign-code/theory423/'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
@lru_cache(None)
def read(p):return json.loads((R/p).read_bytes())
@lru_cache(None)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def resolve(ref):
 assert pin(ref['manifest']['path'])==ref['manifest'];j=read(ref['manifest']['path'])
 for k in ref['json_pointer'].strip('/').split('/'):j=j[int(k)]if isinstance(j,list)else j[k]
 return j
def uniq(xs):
 result=[]
 for x in xs:
  if x not in result:result.append(x)
 return result
ap=argparse.ArgumentParser();ap.add_argument('--selected',default=D+'root/selected-records-input-v1.json');ap.add_argument('--revision',type=int,default=1);ap.add_argument('--precedence',default=D+'root/current-producer-precedence-v1.json');ap.add_argument('--qualifications',default=D+'root/receiver-qualifications-v1.json');a=ap.parse_args()
selected=read(a.selected);assert selected['root_adjudicated']is True and selected['automatic_promotions']==0
capture=read(read(D+'root/publication-support-v1.json')['capture']['path']); search=read(capture['current_search']['path']); priorref=search['reviewed_frontier']['current_receiver_qualifications']; assert pin(priorref['path'])==priorref; priorpath=priorref['path']; prior=read(priorpath);byid={r['record_id']:r for r in prior['qualifications']};ancestry={};routes={}
precedencepath=a.precedence; precedence=read(precedencepath); assert precedence['root_adjudicated'] is True and precedence['selected_records']==pin(a.selected)
for i,row in enumerate(selected['records']):
 assert row['root_adjudicated']is True and row['automatic_promotions']==0
 currentref=dict(manifest=pin(a.selected),json_pointer='/records/'+str(i),full_record_preserved=True)
 ref=currentref;seen=set();chain=[]
 while ref is not None:
  key=(ref['manifest']['sha256'],ref['json_pointer'])
  if key in seen:raise ValueError('Cyclic retained selected ancestry')
  seen.add(key);record=resolve(ref)
  if type(record)is not dict or 'id'not in record:break
  chain.append(ref);rid=record['id']
  if rid in ancestry:assert ancestry[rid]['id']==row['id'],'Ambiguous successor ancestry'
  ancestry[rid]=row;routes[rid]=copy.deepcopy(chain)
  ref=record.get('current_receiver_ref')
qualifications=[];mapped=[]
for rid,previous in byid.items():
 if rid not in ancestry:continue
 row=ancestry[rid];chain=routes[rid];currentref=chain[0]
 item=copy.deepcopy(previous);item['previous_qualification']=previous;item['previous_qualification_sha256']=sha256(canonical(previous)).hexdigest()
 item['qualification_revision_reason']=(previous.get('qualification_revision_reason','')+' ').lstrip()+'Exact root-admitted Theory423 successor supplies current scoped operands and residuals; immutable historical text, full prior qualification and every earlier guard/evidence prefix remain.'
 item['qualification_precedence']=(previous.get('qualification_precedence','')+' ').lstrip()+'The appended Theory423 statement and exact current receiver projection govern current residuals. Earlier missing-operand clauses are historical where the current admitted selected record explicitly supplies them; all broader original obligations remain.'
 item['current_statement']=previous['current_statement']+' Current Theory423 successor qualification: '+row['statement']
 item['current_guards']=previous['current_guards']+uniq([g for g in row['guards'] if g not in previous['current_guards']])+['Theory423 exact selected successor guards and current residuals govern this projection; no original compound parent, integral marking, period comparison or native realization is closed by propagation.']
 item['evidence']=previous['evidence']+uniq([pin(a.selected),pin(D+'root/mathematical-adjudication-v1.md'),pin(precedencepath),pin(a.qualifications)])
 item['current_receiver_projection']=dict(selected_record=currentref,record_id=row['id'],ancestor_chain=chain,automatic_promotions=0,root_admission_required=True)
 for field,source in [('current_actual_receiver','actual_receiver'),('current_remaining_operand','remaining_operand'),('current_next_exact_test','next_exact_test')]:item[field]=row[source]
 qualifications.append(item);mapped.append(rid)
# Current423 records also receive exact scoped metadata so the same projection
# applies uniformly when the current written library becomes historical.
for i,row in enumerate(selected['records']):
 ref=dict(manifest=pin(a.selected),json_pointer='/records/'+str(i),full_record_preserved=True)
 qualifications.append(dict(record_id=row['id'],historical_record_manifest=pin(a.selected),historical_record_sha256=sha256(canonical(row)).hexdigest(),current_actual_receiver=row['actual_receiver'],current_statement=row['statement'],current_remaining_operand=row['remaining_operand'],current_next_exact_test=row['next_exact_test'],current_guards=row['guards'],evidence=row['evidence'],exact_selected_record=ref,native_execution=False,root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',automatic_promotions=0,authority_boundary='Exact current root-admitted scoped mathematics; no native port or whole-parent closure.'))
proposal=dict(schema='Theory423HistoricalQualificationAdmissionProposal-v1',root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,current_selection=pin(a.selected),current_producer_precedence=pin(precedencepath),previous_qualifications=pin(priorpath),inherited_qualification_prefix_preserved_by_helper=True,qualifications=qualifications,mapped_prior_record_ids=mapped,untouched_prior_record_ids=sorted(set(byid)-set(mapped)),scope='Current metadata projection only along exact retained selected ancestry, plus89 exactcurrent records. Root must review and adopt; original manifestations and earlier qualification snapshots remain unchanged.',explicit_projection_validator_required=True)
p=E/f'historical-qualification-admission-proposal-v{a.revision}.json';raw=(json.dumps(proposal,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert len(raw)<100000000 and(not p.exists()or p.read_bytes()==raw);p.write_bytes(raw)
print(json.dumps(dict(proposal=pin(str(p.relative_to(R))),cumulative_updates=len(mapped),current_records=len(selected['records']),untouched_older=len(byid)-len(mapped)),indent=2))
