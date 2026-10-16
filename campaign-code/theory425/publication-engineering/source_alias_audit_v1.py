"""Candidate identity audit by exact source-body hashes, never automatic admission."""
from common_v1 import *

def pins(node):
 if type(node)is dict:
  if {'path','bytes','sha256'}<=set(node):yield {k:node[k]for k in ('path','bytes','sha256')}
  for v in node.values():yield from pins(v)
 elif type(node)is list:
  for v in node:yield from pins(v)
s=Store();oldref=pin('campaign-code/theory424/review-continuity/source-followups-v2.json');old=s.checked(oldref);rows=[]
identity=[]
for i,r in enumerate(old['source_actions']):identity.append(('literal',r['source_action_ordinal'],r))
for r in old['additional_source_followups']:identity.append(('supplemental',r['id'],r))
for i,q in enumerate(s.read(D+'analytic/new-source-followups-v1.json')['rows']):
 body=q['source_body'];matches=[]
 for kind,sid,r in identity:
  hits=[p for p in pins(r)if p['sha256']==body['sha256']and p['bytes']==body['bytes']]
  if hits:matches.append(dict(source_kind=kind,source_id=sid,matching_body_pins=hits))
 arxiv=re.findall(r'\d{4}\.\d{4,5}',body['path'])
 idmatches=[dict(source_kind=kind,source_id=sid)for kind,sid,r in identity if any(v in str(sid)for v in arxiv)]
 rows.append(dict(mechanism_label=q['source_id'],current_body=body,exact_body_identity_matches=matches,arxiv_identity_candidates=idmatches,current_application=ref(D+'analytic/new-source-followups-v1.json','/rows/'+str(i)),automatic_identity_admission=False))
out=dict(schema='Theory425SourceIdentityAudit-v1',inherited_sources=oldref,rows=rows,root_adjudicated=False,automatic_promotions=0,requirement='Root supplies canonical alias choices; reading/multiple mechanism labels do not create independent paper-to-execution credit.')
print(json.dumps(write_owned(OWN+'source-identity-audit-v1.json',out),indent=2));s.finish()
