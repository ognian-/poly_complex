"""Root-adopt narrower source roles without changing mathematical claims."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory388/';B=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def put(p,x):
 b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
prior=B+'selected-records-input-v1.json';s=read(prior)
path=D+'review-publication/source-association-classifications-v1.json';c=read(path)
assert c['input']==pin(prior)
for row in c['rows']:
 r=s['records'][row['record_index']];assert r['id']==row['record_id']
 a=r['source_action_results'][row['association_index']]
 assert sha256(canonical(a)).hexdigest()==row['original_association_sha256']
 cls=row['classification'];context=cls=='campaign-context-only'
 a.update(source_association_class=cls,source_context_only=context,
          receiver_local_source_mechanism_execution=cls=='receiver-local-mechanism-execution',
          independently_derived_adjacent=cls=='independently-derived-adjacent-mathematics',
          source_classification_reason=row['reason'],
          source_classification_review=dict(manifest=pin(path),json_pointer='/rows/'+str(c['rows'].index(row))),
          root_source_classification_admitted=True,root_adjudicated=True,automatic_promotions=0,
          counts_as_new_independent_experiment=False,literal_source_action_closed=False)
 a['status']=cls+'-with-original-guards'
 if context and 'actual_changed_application'in a:
  a['related_reviewed_investigation']=a.pop('actual_changed_application')
  a['receiver_local_application']='No map from this separately reviewed campaign investigation to the present record is supplied.'
 a['source_paper_role']='Only the classified role is admitted. Source proximity, an adjacent computation and an unmet antecedent never establish a receiver map.'
 r['evidence']=list({v['path']:v for v in r['evidence']+[pin(path)]}.values())
assert len(c['rows'])==sum(len(r['source_action_results']) for r in s['records'])==116
s.update(previous_selection=pin(prior),source_classification_review=pin(path),source_roles_narrowed_without_mathematical_statement_change=True)
selected=put(B+'selected-records-input-v2.json',s)
out=copy.deepcopy(c);out.update(root_adjudicated=True,adjudicated_by='root',classification_is_advisory=False,
 root_decision='Accept the explicit116 classifications after reading the record-local reasons;37 context links provide no receiver-local map and18 adjacent results carry independent derivation authority. No new paper implementation or mathematical experiment is inferred from this metadata.',
 selected=selected,independent_advisory=pin(path))
put(B+'source-association-classification-v1.json',out)
print(json.dumps(dict(status='SOURCE-ROLES-ROOT-ADOPTED',**c['counts'])))
