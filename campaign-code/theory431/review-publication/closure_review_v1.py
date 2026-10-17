"""Read-only audit of the exact prepared/installed Theory431 closure and successor."""
from pathlib import Path
from hashlib import sha256
import argparse,gzip,json
ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent
pins={};checks=[]
def need(v,m):
 if not v:raise AssertionError(m)
 checks.append(m)
def pin(path):
 p=ROOT/path;b=p.read_bytes();r=dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest());pins[path]=r;return r
def read(path):
 pin(path);b=(ROOT/path).read_bytes();return json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--stage',required=True);ap.add_argument('--installed',action='store_true');ap.add_argument('--version',type=int,required=True);a=ap.parse_args();stage=read(a.stage)
 for r in stage['outputs']:
  need(pin(r['staged']['path'])==r['staged'],'staged digest '+r['destination'])
  b=(ROOT/r['staged']['path']).read_bytes();need(dict(path=r['destination'],bytes=len(b),sha256=sha256(b).hexdigest())==r['expected'],'destination digest '+r['destination'])
  if a.installed:need(pin(r['destination'])==r['expected'],'installed exact '+r['destination'])
 successor=next(r for r in stage['outputs']if r['destination']=='planning/after-theory431/scope-v1.json');s=read(successor['staged']['path'])
 need(s['campaign']=='Theory432'and s['campaign_opened']is False and s['successor_opened']is False,'Theory432 frozen unopened')
 need(s['authorized_campaigns']==[428,429,430,431,432,433]and s['completed_campaigns']==[428,429,430,431]and s['remaining_authorized_campaigns']==[432,433],'six-campaign continuity')
 need(s['goal_complete']is False and s['goal_scope_achieved']is False and s['enclosing_goal_still_active']is True,'enclosing goal remains active')
 need(len(s['carried_commitment_ids'])==63 and s['assignments']==[],'all63 pending parents; no stale owner narrowing')
 counts=s['counts'];need(counts['qualifications']==1027,'1027 current qualifications');need(counts['completed_scoped_questions']==3 and counts['completed_question_consumers']==8,'completed discovery lifecycle retained')
 need(counts['active_pending_questions']==1529 and counts['active_pending_question_consumers']==9328,'all current discovery commitments carried')
 need(s['current_context_projection']['all5353_contexts_preserved']is True and s['current_context_projection']['active5067_completed286']is True,'complete context projection')
 assembly=read('campaign-code/theory431/publication-engineering/assembled-v3/assembly-report.json')
 qpin=assembly['outputs']['complete-discovery-handoff'];q=read(qpin['path']);cm=next(r for r in q['questions']if r['id']=='t430-original-doubled-carrier-CM15-direction');need(cm['tests']==[17,38,60,68,83,88,89]and cm['question_closed']is False,'all original CM15 consumers pending')
 need(s['current_execution_test_portfolio']==assembly['outputs']['successor-test-portfolio'],'successor uses every current test')
 conservation=next(r for r in stage['outputs']if r['destination'].endswith('/continuity-conservation-v1.json'));c=read(conservation['staged']['path'])
 need(c['partial_attempts']==63 and c['change_events']==1 and c['new_whole_binding_closures']==0 and c['inherited_bindings']==2272 and c['inherited_contexts']==5353,'closure exact scoped coverage')
 need(c['closing_events']-c['opening_events']==64,'one change plus63 attempts')
 if a.installed:
  alias=read('discovery-frontier/commitments-current-v1.json');need(alias['manifest']==stage['closing_manifest'],'canonical ledger alias binds reviewed closure')
  need((ROOT/'search-current.json').read_bytes()==(ROOT/'theory431-search-current-v1.json').read_bytes(),'current search config alias')
  need((ROOT/'search-manual.md').read_bytes()==(ROOT/'theory431-search-manual-v1.md').read_bytes(),'current search manual alias')
 out=dict(schema='Theory431IndependentClosureReview-v1',status='PASS',installed=a.installed,stage=pin(a.stage),checks=checks,successor=successor['expected'],counts=counts,inputs=list(pins.values()),automatic_promotions=0,goal_completion_not_claimed=True)
 p=OWN/f'closure-review-v{a.version}.json';p.write_text(json.dumps(out,sort_keys=True,ensure_ascii=False,indent=2)+'\n');print(json.dumps(dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())))
if __name__=='__main__':main()
