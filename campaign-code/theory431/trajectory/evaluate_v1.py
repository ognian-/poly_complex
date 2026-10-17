from pathlib import Path
import json,subprocess,copy,hashlib,concurrent.futures,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];Q=D/'requests';Q.mkdir(exist_ok=True)
base=dict(schema='Theory431DGRPipelineInput-v1',receiver='actual-DGR-genus4-curve-four-retained-fibers',profile='oneone',map_pair=[0,1],sixth_root_branch='principal-algebraic',checker_budget=2)
cases=[('positive',base,'PASS')]
for name,changes,expected in [('changed-exceptional',dict(profile='exceptional'),'PASS'),('changed-pair',dict(profile='twofive',map_pair=[2,3]),'PASS'),('partial-budget',dict(checker_budget=1),'REFINE'),('partial-branch',dict(sixth_root_branch='unretained'),'REFINE'),('whole-lineage-CM15',dict(receiver='original-CM15-tensor'),'REFUSED'),('bool-budget',dict(checker_budget=True),'REFUSED'),('original-mark',dict(original_marking=True),'REFUSED'),('duplicate-map',dict(map_pair=[1,1]),'REFUSED'),('unseen-fiber',dict(profile='generic'),'REFUSED'),('bad-schema',dict(schema='Theory430PlanePipelineInput-v1'),'REFUSED')]:
 z=copy.deepcopy(base);z.update(changes);cases.append((name,z,expected))
old=ROOT/'campaign-code/theory430/trajectory/requests/positive.json';cases.append(('temporal430-plane',json.loads(old.read_text()),'REFUSED'))
def run(item):
 name,z,want=item;p=Q/(name+'.json');p.write_text(json.dumps(z,indent=2)+'\n');start=time.monotonic()
 r=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str((D/'dgr_pipeline_v1.py').relative_to(ROOT)),str(p.relative_to(ROOT))],cwd=ROOT,capture_output=True,text=True,timeout=150)
 assert r.returncode==0,(name,r.stderr);out=json.loads(r.stdout);assert out['status']==want,(name,out)
 if want=='PASS':assert out['checker_calls']==2 and out['original_marking_supplied']==False
 if want=='REFINE':assert out['checker_calls']==1 and out['partial_construction']['status']=='PASS'
 op=D/(name+'-output-v1.json');op.write_text(r.stdout)
 return dict(name=name,status=want,seconds=time.monotonic()-start,request=str(p.relative_to(ROOT)),output=str(op.relative_to(ROOT)),checker_calls=out.get('checker_calls',0))
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(run,cases))
out=dict(schema='Theory431TrajectoryEvaluation-v1',status='PASS',rows=rows,positive=3,useful_partial=2,hostile=7,
 equal_checker_budget={'symbolic_direct_sequence':2,'typed_pipeline':2,'same_actual_exact_children':True,'learned_gain_claimed':False},
 holdouts={'temporal':'Frozen actual430 plane request refused by changed DGR receiver.','whole_lineage':'CM15 receiver refused; no positive whole-lineage generalization claim.'},
 family_count=1,effective_independent_training_samples=0,training=False,reinforcement_learning_readiness=False,
 leakage_audit='All profile and map variants are one mathematical family; no train/test split or confidence score is presented as mathematical evidence.',
 reopening='An explicitly reviewed actual new curve/map receiver, retained branch and deterministic checker can extend the bounded four-profile route.',automatic_promotions=0,native_composable=False)
(D/'evaluation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows))
