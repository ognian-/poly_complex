"""Version-only compatibility and actual literal receiver retrieval controls."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,datetime
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified_426 import QualifiedReviewedFrontier as V426
from reviewed_frontier_qualified_427 import QualifiedReviewedFrontier as V427

def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 (D/p).write_text(json.dumps(x,indent=2)+'\n');return pin(str((D/p).relative_to(R)))
config=json.loads((R/'theory426-search-current-v1.json').read_text());adapt=json.loads(json.dumps(config))
for k in ['entrypoint','combined_entrypoint']:
 adapt['reviewed_frontier'][k]=adapt['reviewed_frontier'][k].replace('426','427')
for p in ['apoly/reviewed_frontier_qualified_427.py','apoly/current_atlas_search_qualified_427.py']:
 adapt['reviewed_frontier']['operator_dependencies'].append(pin(p))
put('compatibility-config-v1.json',adapt)
static=[]
for name in ['reviewed_frontier_qualified','current_atlas_search_qualified']:
 old=(R/('apoly/'+name+'_426.py')).read_text();new=(R/('apoly/'+name+'_427.py')).read_text()
 static.append(dict(frontend=name,exact_version_substitution_only=new==old.replace('426','427')))
 assert static[-1]['exact_version_substitution_only']
qs=json.loads((D/'literal-questions-v1.json').read_text())['questions']
a,b=V426(config),V427(adapt);rows=[]
try:
 assert a.info()['records']==b.info()['records']
 for q in qs:
  x=a.query(q['receiver'],3);y=b.query(q['receiver'],3)
  assert x==y
  dest='query426-'+q['id']+'.json';ref=put(dest,x)
  rows.append(dict(question_id=q['id'],receiver=q['receiver'],query=ref,top_ids=[r['id']for r in x['matches']],exact_actual_receiver_hits=sum(r['record'].get('actual_receiver')==q['receiver']for r in x['matches']),eligible_records=x['eligible_records'],new427_action_available_in426=False,version_only_compatibility=True))
finally:a.close();b.close()
# New427 configuration is deliberately local, not a published/default configuration.
result=dict(schema='Theory427FrontendCompatibility-v1',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),configuration=pin('theory426-search-current-v1.json'),local_compatibility_config=pin(str((D/'compatibility-config-v1.json').relative_to(R))),version_only=static,rows=rows,record_count=4031,authority='Written retrieval only; broad token matches do not verify receiver/action compatibility.',historical_source_AGENTS_guard='Preserved; no historical owner policy changed.',actual_published427_configuration_tested=False,automatic_promotions=0)
put('frontend-compatibility-v1.json',result);print(json.dumps(result))
