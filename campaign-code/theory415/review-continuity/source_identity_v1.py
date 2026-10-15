"""Explicit source identities. Never infer equality from a matching word alone."""
from pathlib import Path
from hashlib import sha256
import json,gzip
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory415/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):
 if isinstance(p,dict):assert pin(p['path'])=={k:p[k]for k in ('path','bytes','sha256')};p=p['path']
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def resolve(r):
 j=rd(r['manifest'])
 for t in r['json_pointer'].strip('/').split('/'):j=j[int(t)]if isinstance(j,list)else j[t]
 return j
def save(n,j):
 p=O/n;b=(json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
OLD='campaign-code/theory414/review-continuity/source-followups-v1.json';old=rd(OLD);by={r['id']:(i,r)for i,r in enumerate(old['additional_source_followups'])}
aliases={
 '2609.12854':'conductor-extension-2609.12854-version-unresolved',
 '2609.23722v1':'t414-determinant-2609.23722v1',
 '1712.02252v3':'floer-1712.02252v3-intersection-complex',
 'math-9912245v1':'BFmath9912245v1',
 'prym-2609.17703-V4-pullback-kernel':'2609.17703v1-prym-polarization',
 'dlmf-gamma-integral-2026-10-15':'dlmf-gamma-beta-2026-10-15',
 '2609.18351v1':'t415-graph-bidomain-2609.18351v1',
 '2610.05892':13,
 '2610.01829':36,
}
current={}
for tail,key in [('analytic/new-source-followups-v1.json','sources'),('analytic/new-source-followups-v1.json','web_sources'),('integral-history/new-source-followups-v1.json','rows'),('integral-history/additional-source-proposal-v1.json','rows'),('geometry/new-source-followups-v1.json','followups'),('root/marking/new-source-followups-v1.json','additional_source_followups')]:
 for i,r in enumerate(rd(D+tail)[key]):current.setdefault(str(r.get('id',r.get('source_id'))),[]).append((r,ref(D+tail,'/'+key+'/'+str(i))))
def bodypins(x):
 out=[]
 if isinstance(x,dict):
  if {'path','sha256','bytes'}<=x.keys()and('/sources/arxiv/'in x['path']or x['path'].endswith('.pdf')):out.append({k:x[k]for k in ('path','bytes','sha256')})
  if {'source_path','sha256','bytes'}<=x.keys():out.append(dict(path=x['source_path'],bytes=x['bytes'],sha256=x['sha256']))
  for k,v in x.items():
   if k not in ('current_operative_qualification','current_producer_change_reconciliation'):out+=bodypins(v)
 elif isinstance(x,list):
  for v in x:out+=bodypins(v)
 return out
rows=[]
for raw,canonical in aliases.items():
 assert raw in current
 existing=old['source_actions'][canonical]if type(canonical)is int else by.get(canonical,(None,None))[1]
 evidence=[];oldb=[]
 if existing is not None:
  er=ref(OLD,'/source_actions/'+str(canonical))if type(canonical)is int else ref(OLD,'/additional_source_followups/'+str(by[canonical][0]));evidence.append(er);oldb+=bodypins(existing)
  for key in ['complete_current_source_watch_ref','read','full_literal_original_source_record']:
   rr=existing.get(key)
   if isinstance(rr,dict)and'manifest'in rr:evidence.append(rr);oldb+=bodypins(resolve(rr))
  if canonical=='BFmath9912245v1':
   pp='campaign-code/theory403/geometry/sources/pins-v1.json';rr=next(i for i,r in enumerate(rd(pp))if r['id']=='math/9912245v1');evidence.append(ref(pp,'/'+str(rr)));oldb+=bodypins(rd(pp)[rr])
 newb=[]
 for r,rr in current[raw]:newb+=bodypins(r)
 if raw=='prym-2609.17703-V4-pullback-kernel':newb+=bodypins(rd(D+'root/marking/exact-source-reads-v1.json')['reads'][0])
 same={(p['bytes'],p['sha256'])for p in oldb}&{(p['bytes'],p['sha256'])for p in newb}
 if raw in ['2609.12854','2609.23722v1','1712.02252v3','prym-2609.17703-V4-pullback-kernel','2610.05892','2610.01829']:assert same,(raw,oldb,newb)
 if raw=='2609.18351v1':
  other=rd(D+'integral-history/additional-source-proposal-v1.json')['rows'][0];otherpin=other['source_pin'];evidence.append(ref(D+'integral-history/additional-source-proposal-v1.json','/rows/0'))
  assert other['source_id']==raw and other['id']==canonical
  # Both applications pin the same paper through the exact source-window manifest.
  windows=rd(D+'integral-history/exact-source-reads-v1.json')
  windowmatches=[w for w in windows['rows']if w['source_id']==raw]
  assert windowmatches
  assert any(otherpin['sha256']==p['sha256']for w in windowmatches for p in bodypins(w))
  newb+=[otherpin]
 if raw=='math-9912245v1':basis='Same exact arXiv math/9912245v1 identifier: inherited pinned PDF and current pinned TeX are distinct byte encodings. No identical-body-byte claim.'
 elif raw=='dlmf-gamma-integral-2026-10-15':basis='Explicit same DLMF Gamma/incomplete-Gamma reference family: existing8.2.1 and current8.2.E1;5.9.E1 is retained as an application-specific new equation, not a new handbook identity. No invented upstream digest.'
 elif raw=='2609.18351v1':basis='Two current proposals identify one exact pinned graph-bidomain paper; preserve both application rows and choose its explicit proposed backlog identifier.'
 else:basis='Identical exact source-body byte count and SHA256; retain new mechanism, questions, hypotheses and every consumer as an addendum.'
 for p in {p['path']:p for p in oldb+newb}.values():rdpin=pin(p['path']);assert rdpin==p
 rows.append(dict(raw_id=raw,canonical_id=canonical,source_kind='literal'if type(canonical)is int else'supplemental',basis=basis,exact_current_application_refs=[rr for r,rr in current[raw]],inherited_or_current_identity_evidence=evidence,shared_body_digests=[dict(bytes=n,sha256=h)for n,h in sorted(same)],all_application_questions_and_consumers_preserved=True,new_paper_credit=0))
# The literal13 action groups three distinct bodies. Its new separately addressable
# Cartier followup has historical-body provenance, not new-paper discovery credit.
q=rd(D+'analytic/new-source-followups-v1.json')['sources'][2]
assert q['id']=='t415-root-Cech-Cartier-2609.34819'
historical13=resolve(old['source_actions'][13]['complete_current_source_watch_ref'])
assert any(p['sha256']==q['source']['sha256']for p in bodypins(historical13))
save('source-alias-identity-evidence-v1.json',dict(schema='Theory415ExplicitSourceAliasEvidence-v1',automatic_promotions=0,root_adoption_required=True,aliases=aliases,alias_rows=rows,source_identity_rule='Exact registered identity with verified body/version or explicit reference-family equality; keep every raw application. No source is omitted on the basis of substring similarity.',new_separately_addressable_historical_body_followup=dict(id=q['id'],source=q['source'],historical_action13=old['source_actions'][13]['complete_current_source_watch_ref'],reason='Action13 has three distinct source bodies; this new receiver-specific followup identifies the corrected Cartier mechanism separately.',new_followup_identity=1,new_paper_discovery_credit=0),expected_new_followup_ids=['t415-root-Cech-Cartier-2609.34819','t415-graph-bidomain-2609.18351v1','2610.06518','math/0008076v1','Tsimerman-2018-AO-Ag','Moonen-MT-2004','milne-monic-modular-integrality'],new_followup_count_is_not_new_paper_count=True))
print('PASS: nine explicit alias mappings and historical-body Cartier qualification')
