from common_v1 import *
import sys,subprocess,json
sys.path.insert(0,str(D));from statement_proposal_v1 import propose,QualifiedReviewedFrontier
q=read(str((D/'questions-frozen-v1.json').relative_to(R)))['questions'];baseline=read(str((D/'retrieval-comparison-v1.json').relative_to(R)));checks=[]
for case in [q[1],q[4]]:
 cmd=['/usr/bin/python3',str(D/'statement_proposal_v1.py'),case['question'],'--limit','2'];r=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=120);assert r.returncode==0,(r.stdout,r.stderr);out=json.loads(r.stdout);expected=next(x for x in baseline['results']if x['question_id']==case['id'])['comparison']['statement-symbolic']['top2_ids'];assert [m['id']for m in out['matches']]==expected;assert out['automatic_promotions']==0 and out['native_execution']is False and all(m['record']['guards']for m in out['matches']);checks.append(dict(case=case['id'],command=cmd,status='PASS',output=zipped('helper-'+case['id']+'-output-v1.json.gz',out)))
owner=QualifiedReviewedFrontier(read(str((D/'search-current-frozen-v1.json').relative_to(R))))
for name,args in [('empty',('',2)),('limit-bool',('Gamma',True)),('limit17',('Gamma',17))]:
 try:propose(owner,*args);raise AssertionError('accepted '+name)
 except ValueError as e:checks.append(dict(case=name,status='PASS',reason=str(e)))
# Returned records are detached and cannot mutate the owner or its mathematical guards.
out=propose(owner,q[1]['question'],1);rid=out['matches'][0]['id'];original=out['matches'][0]['record']['guards'][:];out['matches'][0]['record']['guards'].clear();again=propose(owner,q[1]['question'],1);assert again['matches'][0]['record']['guards']==original
checks.append(dict(case='detached-return-guard-mutation',status='PASS'));owner.close()
freeze('helper-public-tests-v1.json',dict(schema='Theory393StatementHelperPublicTests-v1',status='PASS',implementation=pin(D/'statement_proposal_v1.py'),checks=checks,automatic_promotions=0))
print('PASS',len(checks))
