from pathlib import Path
import subprocess,json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];rows=[]
flex='campaign-code/theory431/root/dgr_flex_service_v1.py';pipe='campaign-code/theory431/trajectory/dgr_pipeline_v1.py'
def f(profile,pair):return dict(schema='Theory431DGRFlexInput-v1',receiver='actual-DGR-genus4-curve-four-retained-fibers',profile=profile,map_pair=pair)
def p(profile,pair,budget=2,branch='principal-algebraic'):return dict(schema='Theory431DGRPipelineInput-v1',receiver='actual-DGR-genus4-curve-four-retained-fibers',profile=profile,map_pair=pair,sixth_root_branch=branch,checker_budget=budget)
cases=[
 ('flex-new-twofive',flex,f('twofive',[1,3]),'PASS'),
 ('flex-new-exceptional',flex,f('exceptional',[0,3]),'PASS'),
 ('flex-new-zeroone',flex,f('zeroone',[2,3]),'PASS'),
 ('pipeline-new-zeroone',pipe,p('zeroone',[1,3]),'PASS'),
 ('pipeline-branch-partial',pipe,p('twofive',[0,3],branch=None),'REFINE'),
 ('flex-float-hostile',flex,f('oneone',[0,2.0]),'REFUSED'),
 ('flex-object-profile-hostile',flex,f({},[0,1]),'REFUSED'),
 ('pipeline-extra-geometric-mark-hostile',pipe,dict(p('oneone',[0,1]),original_marking=True),'REFUSED'),
 ('pipeline-boolean-budget-hostile',pipe,p('oneone',[0,1],budget=True),'REFUSED')]
for name,script,request,expect in cases:
 inp=D/(name+'-request-v1.json');inp.write_text(json.dumps(request,indent=2)+'\n')
 r=subprocess.run(['bash','campaign-code/theory361/run-python.sh',script,str(inp)],cwd=ROOT,text=True,capture_output=True,timeout=90)
 (D/(name+'-stdout-v1.json')).write_text(r.stdout);(D/(name+'-stderr-v1.txt')).write_text(r.stderr)
 assert r.returncode==0,(name,r.stderr)
 out=json.loads(r.stdout);assert out['status']==expect,(name,out)
 if expect=='PASS':assert out['automatic_promotions']==0 and out['native_composable']==False
 if expect=='REFINE':assert out['partial_construction']['status']=='PASS' and out['checker_calls']==1
 rows.append(dict(name=name,status=out['status'],expected=expect,request=str(inp.relative_to(ROOT)),output=str((D/(name+'-stdout-v1.json')).relative_to(ROOT)),independent_case=True))
 print(name,expect,flush=True)
(D/'public-cases-output-v1.json').write_text(json.dumps(dict(schema='Theory431IndependentRootPublicCases-v1',independent=True,status='PASS',case_count=len(rows),positive=4,partial=1,hostile=4,rows=rows,scope='Bounded actual-child and partial/refusal validation, not full software audit or analytic proof review',automatic_promotions=0),indent=2)+'\n')
