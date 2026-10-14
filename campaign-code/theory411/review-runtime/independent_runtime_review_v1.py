"""Fresh bounded reviewer executions; never mutates producers or publication state."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import ast, copy, gzip, json, subprocess, sys, time

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
RAW = ROOT / 'campaign-code/theory411/runtime'
def read(p):
    p = Path(p); p = p if p.is_absolute() else ROOT / p
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix == '.gz' else p.read_bytes())
def pin(p):
    p = Path(p); p = p if p.is_absolute() else ROOT / p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=sha256(b).hexdigest())
def dump(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(x, indent=2, sort_keys=True) + '\n')
def need(ok, msg):
    if not ok: raise AssertionError(msg)
def invoke(label, service, request, expected, wrapper=None):
    cmd = ([str(ROOT/'campaign-code/theory361/run-python.sh'), '-B'] if service['environment']=='sage' else [sys.executable, '-B']) + [wrapper or service['implementation']['path'], '--input', str(request.relative_to(ROOT))]
    t=time.monotonic(); r=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=service['timeout_seconds']); duration=time.monotonic()-t
    out=json.loads(r.stdout); need(r.returncode==expected,(label,r.returncode,out));need(type(out.get('automatic_promotions')) is int and out['automatic_promotions']==0,label+' promotion')
    if expected==2:need(out.get('status')=='GUARD_REJECTED',label+' strict rejection')
    else:need(out.get('schema')==service['output_schema'],label+' schema');need(out.get('native_composable') is False,label+' native')
    files={}
    for key,data in [('stdout',r.stdout),('stderr',r.stderr)]:
        p=D/'execution-output'/(label+'-'+key+'.gz');p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(gzip.compress(data,mtime=0));files[key]=pin(p)
    receipts.append(dict(label=label,family=service['family'],command=cmd,input=pin(request),expected_exit_code=expected,exit_code=r.returncode,status=out.get('status'),passed=True,elapsed_seconds=duration,**files))
    print(label,r.returncode,out.get('status'),flush=True)
    return out

if __name__=='__main__':
    receipts=[]; contracts=read(RAW/'candidate-service-contract-proposals-v1.json');services=contracts['services']
    inputpins={r['path']:r for s in services for r in [s['implementation'],*s['dependencies']]}
    for r in inputpins.values():need(pin(r['path'])==r,'initial dependency changed '+r['path'])
    semantic=[]
    for s in services:
        family=s['family']
        for kind in ['positive','changed','hostile']:
            out=invoke(family+'-'+kind,s,ROOT/s[kind]['path'],2 if kind=='hostile' else 0)
            if kind!='hostile':
                if family=='partition':
                    z=out['recorder'];need(sum(z['all_seven_rule_counts'])==z['local_steps'],'partition count');need(z['original_steps']==z['instruction_history_length'],'partition history');need(all(x>0 for x in z['all_seven_rule_counts']),'seven rules');need(z['complete_state_inverse_checked_every_transition'] is True,'inverse');need(z['host_mutations_during_recorder']==0,'host mutation')
                if family=='principal':
                    data=read('campaign-code/theory411/root/marking/norm-principal-data-v1.json');exps=[0]*len(data['function_divisors'])
                    for factor in out['function']['factors']:exps[factor['index']]=factor['exponent']
                    actual=[sum(exps[i]*data['function_divisors'][i][j]for i in range(len(exps)))for j in range(24)]
                    need(actual==read(ROOT/s[kind]['path'])['divisor_coefficients'],'factor divisor');need(sum(e*w for e,w in zip(exps,data['homogeneous_weights']))==0,'factor weight')
        # Fresh duplicate-key syntax, not an imported hostile fixture.
        z=read(ROOT/s['positive']['path']); raw=json.dumps(z); p=D/'requests'/(family+'-fresh-duplicate.json');p.parent.mkdir(parents=True,exist_ok=True);p.write_text('{"schema":"'+s['input_schema']+'",'+raw[1:])
        invoke(family+'-fresh-duplicate',s,p,2)
        # Alter a claimed transitive dependency digest in an owned manifest. No producer mutation.
        m=read(ROOT/s['dependency_manifest']['path']); selected=m['dependencies'][-1];old=copy.deepcopy(selected); selected['sha256']='0'*64
        mp=D/'guards'/(family+'-transitive-manifest.json');dump(mp,m);wp=D/'guards'/(family+'-transitive-guard.py');wp.write_text("import sys\nsys.path.insert(0,'campaign-code/theory411/runtime')\nfrom strict_adapter_v1 import main\nraise SystemExit(main("+repr(str(mp.relative_to(ROOT)))+","+repr(pin(mp)['sha256'])+"))\n")
        o=invoke(family+'-transitive-digest',s,ROOT/s['positive']['path'],2,str(wp.relative_to(ROOT)));need(o['reason']=='changed dependency '+old['path'],'transitive digest boundary')
        semantic.append(dict(family=family,transitive_control_original=old,control_manifest=pin(mp),control_wrapper=pin(wp),kind='changed claimed digest, not a live mutation history'))
    byfamily={s['family']:s for s in services}
    # Fresh cup unit/scalar/differential identities on an actual retained pair.
    z=read(ROOT/byfamily['cup']['positive']['path']);z.update(operation='cup',coefficient_lattice='transported-Z');z['left']={'degree':0,'pair':{'coarse':['2']*81,'detail':['0']*81}};z['right']={'degree':0,'pair':{'coarse':['3']*81,'detail':['0']*81}}
    p=D/'requests/cup-fresh-constant.json';dump(p,z);o=invoke('cup-fresh-constant',byfamily['cup'],p,0);need(o['degree']==0 and set(o['pair']['coarse'])=={'6'} and set(o['pair']['detail'])=={'0'},'cup 2*3')
    z.update(operation='differential',right=None);p=D/'requests/cup-fresh-constant-differential.json';dump(p,z);o=invoke('cup-fresh-constant-differential',byfamily['cup'],p,0);need(o['degree']==1 and all(Fraction(v)==0 for a in o['pair'].values() for v in a),'d constant')
    # Fresh signed relation and nonrelation explicitly distinguish mathematics from parsing.
    data=read('campaign-code/theory411/root/marking/norm-principal-data-v1.json');z=read(ROOT/byfamily['principal']['positive']['path']);z['divisor_coefficients']=[7*a-3*b for a,b in zip(data['relation_basis'][0],data['relation_basis'][8])]
    p=D/'requests/principal-fresh-signed.json';dump(p,z);o=invoke('principal-fresh-signed',byfamily['principal'],p,0);need(o['relation'] is True,'fresh relation');exps=[0]*len(data['function_divisors'])
    for f in o['function']['factors']:exps[f['index']]=f['exponent']
    need([sum(exps[i]*data['function_divisors'][i][j]for i in range(len(exps)))for j in range(24)]==z['divisor_coefficients'],'fresh divisor reconstruction')
    z['divisor_coefficients']=[1]+[0]*23;p=D/'requests/principal-fresh-nonrelation.json';dump(p,z);o=invoke('principal-fresh-nonrelation',byfamily['principal'],p,0);need(o['status']=='CHECKED-NONRELATION' and o['relation'] is False and o['function'] is None,'nonrelation semantics')
    z=read(ROOT/byfamily['normalizer']['positive']['path']);z.update(u='8',a='5/2',absolute_error='1/100000');p=D/'requests/normalizer-fresh-shape.json';dump(p,z);o=invoke('normalizer-fresh-shape',byfamily['normalizer'],p,0);need(o['request']==z and o['abscissa']=='-1/8' and int(o['cutoff'])<=4096,'normalizer guards')
    # Independent static repository import closure; external interpreter/library binaries remain environment-scoped.
    seen=set();todo=['theory345_overlap']
    while todo:
        name=todo.pop();p=ROOT/'apoly'/(name+'.py')
        if name in seen or not p.exists():continue
        seen.add(name)
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n,ast.Import):todo.extend(x.name for x in n.names)
            if isinstance(n,ast.ImportFrom) and n.module:todo.append(n.module)
    cup={r['path'] for r in byfamily['cup']['dependencies']};need({'apoly/'+n+'.py' for n in seen}<=cup,'cup import closure not pinned')
    for r in inputpins.values():need(pin(r['path'])==r,'final dependency changed '+r['path'])
    result=dict(schema='Theory411IndependentRuntimeReconstruction-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,public_admission_performed=False,actual_independent_invocations=len(receipts),services=len(services),exact_input_contracts=pin(RAW/'candidate-service-contract-proposals-v1.json'),receipts=receipts,semantic_checks=semantic,cup_static_repository_imports=len(seen),repository_dependency_pins_unchanged=list(inputpins.values()),request_parsed_from_bounded_bytes=True,entrypoint_executed_from_verified_bytes=True,transitive_dependencies_verified_pre_post=True,transitive_dependencies_executed_from_verified_buffers=False,atomic_snapshot_claim=False,ABA_exclusion_claim=False,limits=['Fresh execution reviews detached arithmetic and refusal boundaries; root service admission and postactivation public commands remain separate.','External Python/Sage/library distributions are supplied by the declared environment, not pinned by repository import closure.','Changed-digest controls exercise mismatch rejection, not concurrent mutation resistance.','Input-size/runtime limits and normalizer work refusals constrain the callable service, not the written all-parameter mathematical theorem.'])
    dump(D/'independent-runtime-reconstruction-v1.json',result);print('PASS independent runtime',len(receipts),'invocations',flush=True)
