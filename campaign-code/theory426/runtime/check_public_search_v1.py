"""Actual current written and combined routes, with native policy left untouched."""
from pathlib import Path
import json,subprocess,sys,hashlib,concurrent.futures,collections,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;P=D/'public-configuration-v1'
CONFIG='theory426-search-current-v1.json'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cfg=json.loads((R/CONFIG).read_text());manifest=json.loads((R/cfg['reviewed_frontier']['manifest']['path']).read_text());counts=collections.Counter()
for lib in manifest['libraries']:
 for row in json.loads((R/lib['records']['path']).read_text())['records']:counts[row['record_kind']]+=1
assert counts=={'scoped-result':3785,'pending-question':246}
ded=[sys.executable,'-B','apoly/reviewed_frontier_qualified_426.py','--config',CONFIG]
comb=[sys.executable,'-B','apoly/current_atlas_search_qualified_426.py','--config',CONFIG]
cases=[('dedicated-info',ded+['info']),('dedicated-new-query',ded+['query','t426-root-prym-periods','--limit','1']),('combined-info',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_426.py','--config',CONFIG,'info']),('combined-reviewed-query',comb+['query','t405-discussion-geometric-cochain-comparison','--reviewed-only','--limit','1'])]
def call(case):
 name,cmd=case;start=time.monotonic();p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=240);op=P/(name+'.json');ep=P/(name+'.stderr');op.write_text(p.stdout);ep.write_text(p.stderr);assert p.returncode==0,(name,p.stderr)
 v=json.loads(p.stdout);result=v if name.startswith('dedicated')else v['result']['reviewed_frontier']
 if name.endswith('info'):assert result['records']==4031 and result['native_execution']is False
 elif name=='dedicated-new-query':assert result['matches'][0]['id']=='t426-root-prym-periods'
 else:
  row=result['matches'][0]['record'];assert row['actual_receiver']==row['current_receiver_qualification']['current_actual_receiver']and 'Actual C49'in row['actual_receiver']and 'historical_actual_receiver'in row
 assert result['automatic_promotions']==0
 return dict(name=name,command=cmd,status='PASS',returncode=p.returncode,seconds=time.monotonic()-start,stdout=pin(op),stderr=pin(ep))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:checks=list(ex.map(call,cases))
out=dict(schema='Theory426PublicSearchConfigurationChecks-v1',status='PASS',current_configuration=pin(R/CONFIG),record_counts=dict(counts),records=4031,checks=checks,aliases_mutated=False,automatic_promotions=0)
(D/'public-search-configuration-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',calls=len(checks),records=4031)))
