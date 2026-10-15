"""Independent changed-input and hostile review; writes only reviewer artifacts."""
from pathlib import Path
import json,subprocess,hashlib,copy,tempfile,importlib.util,concurrent.futures
from fractions import Fraction as Q
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent;R=ROOT/'campaign-code/theory420/runtime';T=ROOT/'campaign-code/theory420/trajectory'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,x):
 p=D/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return p
rows=[]
def call(family,q,label,expected=True,gamma=False):
 p=write('requests/'+label+'.json',q);script=T/'gamma_handoff_v1.py' if gamma else R/(family.replace('-','_')+'_service_v1.py')
 cmd=['bash','campaign-code/theory361/run-python.sh',str(script)]+([] if gamma else ['--input'])+[str(p)]
 z=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=300);out=json.loads(z.stdout);op=write('responses/'+label+'.json',out)
 passed=(z.returncode==0 and out['status'] in ['PASS','budget-stop-reachable-checkpoint']) if expected else z.returncode==2 and out['status']=='GUARD_REJECTED'
 rows.append(dict(label=label,family=family,expected_success=expected,passed=passed,returncode=z.returncode,input=pin(p),output=pin(op),command=cmd));assert passed,(label,z.stdout,z.stderr)
 assert out['automatic_promotions']==0 and not out.get('native_composable',False)
 return out
def base(f):return json.loads((R/('requests/'+f+'-positive-v1.json')).read_text())
def overlap(a,b):return max(Q(a[0]),Q(b[0]))<=min(Q(a[1]),Q(b[1]))
q=base('conditional-entropy');q['mix']='1/2000000';ent=call('conditional-entropy',q,'entropy-new-mix');bad=copy.deepcopy(q);bad['source_factor']='1';call('conditional-entropy',bad,'entropy-wrong-source-convention',False)
q=base('selected-laplace');q.update(a='3',u='9/4',s_real='2/5',s_imag='2/7');lp=call('selected-laplace',q,'laplace-new-complex');q['s_imag']='-2/7';lm=call('selected-laplace',q,'laplace-new-conjugate');assert overlap(lp['real_interval'],lm['real_interval']) and overlap(lp['imag_interval'],[-Q(lm['imag_interval'][1]),-Q(lm['imag_interval'][0])]);q.update(s_real='0',s_imag='0');l0=call('selected-laplace',q,'laplace-zero');assert Q(l0['real_interval'][0])<=1<=Q(l0['real_interval'][1]);q['s_imag']='2/7';call('selected-laplace',q,'laplace-illegal-boundary',False)
q=base('adaptive-cech-fv');q.update(genus=3,precision=4);a=call('adaptive-cech-fv',q,'cech-new-precision4');q['precision']=6;b=call('adaptive-cech-fv',q,'cech-new-precision6');assert all([[x%81 for x in row] for row in b[k]]==a[k] for k in ['F','V']);q['prime']=5;call('adaptive-cech-fv',q,'cech-changed-coefficient-refused',False)
q=base('fair-recorder');q['bits']=[1,0,0,1,1,0,1,0,0,1];f=call('fair-recorder',q,'recorder-new-bits');targets=[j for k in range(1,5) for j in range(k)];assert [e['target'] for e in f['events']]==targets and [e['source_index'] for e in f['events']]==list(range(10)) and [e['bit'] for e in f['events']]==q['bits']
q['budget']=173;p=call('fair-recorder',q,'recorder-new-pause');assert p['status']=='budget-stop-reachable-checkpoint';q['budget']=1000000;q['checkpoint']=p['checkpoint'];rr=call('fair-recorder',q,'recorder-new-resume');assert rr['checkpoint']==f['checkpoint'] and rr['events']==f['events'];q['checkpoint']['head']=True;call('fair-recorder',q,'recorder-forged-boolean-head',False)
hand=json.loads((T/'requests/fair-shortest-direct-Gamma.json').read_text());g=call('Gamma-handoff',hand,'gamma-valid-independent',gamma=True);assert g['infinite_selection_decision']=='ACCEPT';bad=copy.deepcopy(hand);bad['events'][3]['source_index']=2;call('Gamma-handoff',bad,'gamma-aliased-coordinates',False,True);bad=copy.deepcopy(hand);bad['iid_premise']='generated-by-finite-machine';call('Gamma-handoff',bad,'gamma-iid-authority-refused',False,True)
# Count original recorded invocations, never repeated proof samples.
st=json.loads((R/'service-tests-v1.json').read_text());rs=json.loads((R/'resume-tests-v1.json').read_text());ms=json.loads((R/'mathematical-contract-checks-v1.json').read_text());original=len(st['cases'])+len(rs['cases'])+sum('case' in r for r in ms['rows']);assert original==43
can=json.loads((T/'canonical-trajectories-v1.json').read_text());ev=json.loads((T/'evaluation-v1.json').read_text());eps=[e for r in can['canonical'] for e in r['alternative_trajectories']];assert len(can['canonical'])==5 and len(eps)==10 and sum(e['checker_calls'] for e in eps)==13
assert len({e['family'] for e in eps})==4 and ev['training_effective_sample_size']==0 and len(ev['whole_lineage_holdouts'])==3
for e in eps:
 assert e['checker_calls']<=ev['equal_budget_per_episode']
 if e.get('complete_route'):assert e['recorder_microsteps']<=ev['equal_primitive_budget_vector']['recorder_microsteps'] and e['checkpoint_validation_source_steps']<=ev['equal_primitive_budget_vector']['checkpoint_validation_source_steps']
# Independent cache concurrency and corruption tests in reviewer-owned temporary storage.
spec=importlib.util.spec_from_file_location('independent_bytecache',R/'byte_cache_v1.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
with tempfile.TemporaryDirectory(prefix='t420-independent-byte-cache-') as td:
 raw=b'independent reviewer closure bytes';digest=hashlib.sha256(raw).hexdigest();cache=Path(td)/'cache'
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:res=list(pool.map(lambda _:mod.get(raw,digest,cache),range(8)))
 assert sum(not h for _,h in res)==1 and all(b==raw for b,_ in res)
 target=cache/digest;target.chmod(0o644);target.write_bytes(b'wrong')
 try:mod.get(raw,digest,cache)
 except ValueError:corrupt_rejected=True
 else:raise AssertionError('corrupt cache accepted')
report=dict(schema='Theory420IndependentRuntimeChecks-v1',status='PASS',cases=rows,independent_calls=len(rows),original_invocations=original,original_invocation_components=[len(st['cases']),len(rs['cases']),sum('case' in r for r in ms['rows'])],trajectory=dict(raw_episodes=10,canonical_records=5,operational_families=4,whole_lineages=3,checker_calls=13,training_effective_sample_size=0,equal_checker_and_primitive_budget=True),cache=dict(concurrent_calls=8,atomic_publishers=1,corruption_rejected=corrupt_rejected),automatic_promotions=0)
write('independent-runtime-checks-v1.json',report);print(json.dumps(dict(status='PASS',calls=len(rows),original_invocations=original)))
