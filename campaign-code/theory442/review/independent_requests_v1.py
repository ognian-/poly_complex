"""Reviewer-authored changed-input and hostile checks; no author modules imported.

Run with standard Python, passing the relocated parent containing k3 and octic.
The input algebra is constructed here, not copied from supplied request fixtures.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm
import argparse, copy, hashlib, json, os, subprocess, sys

ap=argparse.ArgumentParser()
ap.add_argument('--packages',required=True)
ap.add_argument('--output',required=True)
ap.add_argument('--k3-root')
args=ap.parse_args()
base=Path(args.packages).resolve();out=Path(args.output).resolve()
out.mkdir(parents=True,exist_ok=True)
records=[]

def run(kind,name,req,expected_code):
    package=(Path(args.k3_root) if kind=='k3' and args.k3_root else base)/kind
    program='prior_art_check_v1.py' if kind=='k3' else 'period_integrality_v1.py'
    raw=req if isinstance(req,str) else json.dumps(req,indent=2)+'\n'
    path=out/(kind+'-'+name+'.request.json');path.write_text(raw)
    env=dict(os.environ);env.pop('PYTHONPATH',None);env['PYTHONNOUSERSITE']='1'
    cmd=[sys.executable,'-I',str(package/program),'--input',str(path)]
    result=subprocess.run(cmd,cwd=package,env=env,text=True,capture_output=True,timeout=30)
    (out/(kind+'-'+name+'.stdout.json')).write_text(result.stdout)
    (out/(kind+'-'+name+'.stderr.txt')).write_text(result.stderr)
    assert result.returncode==expected_code,(name,result.returncode,result.stderr)
    receipt=json.loads(result.stdout)
    assert receipt['automatic_promotions']==0
    records.append(dict(name=kind+'-'+name,command=cmd,cwd=str(package),exit_code=result.returncode,
                        input_sha256=hashlib.sha256(raw.encode()).hexdigest(),
                        output_sha256=hashlib.sha256(result.stdout.encode()).hexdigest(),status=receipt['status']))
    return receipt

kbase={'schema':'Theory442K3PriorArtRequest-v1','sources':{'HM':'0804.4875v2#Example5.3','CQ':'math/0203165v1#Eq12'},
       'cq_branch':'rho=-D/(2H)'}
for j,(av,sv,vv) in enumerate([('-7/3','19/5','-11/7'),('1/3','5/2','4/3'),('-5/4','-8/3','-2'),('13/8','17','9/5')]):
    a,S,V=map(Q,(av,sv,vv));D=a*a-1;b=S-12;c=2*S-16+8/D
    d1=-4*b**3-27*c*c;d2=-4*V**3-108
    coeff=[729*c*c-d1*d2/4,162*b*V*c,9*b*b*V*V,-54*c,-6*b*V,Q(0),Q(1)]
    req=dict(kbase,a=av,S=sv,V=vv,b=str(b),marks={'P':['0',str(4/D)],'Q_minus':['0','1']},sextic_coefficients=list(map(str,coeff)))
    receipt=run('k3','changed-'+str(j),req,0)
    assert receipt['status']=='accepted'
    assert Q(receipt['cardona_quer']['j_actual'])==-27*D*(9*a*a-1)**3/(a*a)
    assert list(map(Q,receipt['hoshi_miyake']['coefficients_ascending']))==coeff
    if j==0:kvalid=req

for name,mutate,guard in [
    ('opposite-valid-torsion-mark',lambda r:r['marks']['P'].__setitem__(1,str(-Q(r['marks']['P'][1]))),'wrong-mark'),
    ('wrong-resolvent-linear-coefficient',lambda r:r['sextic_coefficients'].__setitem__(1,str(Q(r['sextic_coefficients'][1])+1)),'wrong-sextic-coefficient'),
    ('other-CQ-branch',lambda r:r.__setitem__('cq_branch','rho=D/(2H)'),'wrong-branch'),
    ('missing-a',lambda r:r.pop('a'),'missing-field'),
    ('singular-minus-one',lambda r:r.__setitem__('a','-1'),'singular-parameter'),
    ('boolean-S',lambda r:r.__setitem__('S',True),'nonexact-rational'),
    ('unknown-new-claim',lambda r:r.__setitem__('certify_novelty',True),'unknown-field')]:
    req=copy.deepcopy(kvalid);mutate(req);receipt=run('k3',name,req,2);assert receipt['guard']==guard
raw=json.dumps(kvalid).replace('"a": "-7/3"','"a": '+('9'*4500))
run('k3','oversized-json-integer',raw,2)

obase={'schema':'Theory442OcticPeriodIntegralityInput-v1',
       'receiver':'signed-Fermat-octic-fourfold:rank37-hyperplane-plus-residual',
       'orientation':'source-standard-Omega;zeta8=exp(2pi*i/8);c=zeta8*positive-fourth-root2',
       'projective_complement':'degree-one-plane:x2=x0,x5=x3,x4=zeta16*x1'}
orbit=json.loads((base/'octic/supplement/orbit-lattice-output-v1.json').read_text())['Aoki']
for name,h,a in [
    ('signed-integral','-7',[Q((-1)**i*(i%5)) for i in range(36)]),
    ('mixed-denominators','5/7',[Q((i%7)-3,[2,3,5,11][i%4]) for i in range(36)]),
    ('pure-projective-fraction','2/3',[Q(0)]*36),
    ('residual-third','0',[Q(1,3)]+[Q(0)]*35),
    ('zero','0',[Q(0)]*36)]:
    req=dict(obase,hyperplane_coefficient=h,residual_basis_coefficients=list(map(str,a)))
    receipt=run('octic',name,req,0);N=lcm(*(q.denominator for q in [Q(h)]+a))
    assert receipt['least_positive_integral_multiplier']==N and receipt['integral']==(N==1)
    recipe=receipt['multiple_cycle_recipe'];terms=recipe['actual_residual_translates']
    reconstructed=[Q(0)]*36;total=Q(0)
    for term in terms:
        c=Q(term['coefficient']);assert c.denominator==1;total+=c
        index=orbit['phases'].index(term['phase'])
        for j,q in enumerate(orbit['orbit_in_integral_basis'][index]):reconstructed[j]+=c*Q(q)
    assert reconstructed==[N*q for q in a]
    assert Q(recipe['hyperplane_square_coefficient'])+2*total==N*Q(h)
    if name=='pure-projective-fraction':
        assert receipt['all_affine_periods_integral'] and receipt['separating_integral_cycle']['cycle_type']=='degree-one-plane'
    if name=='residual-third':assert receipt['separating_integral_cycle']['cycle_type']=='integral-Pham-translate'
    if name=='signed-integral':ovalid=req
for name,mutate in [
    ('opposite-orientation',lambda r:r.__setitem__('orientation','source-standard-Omega;opposite-orientation')),
    ('omit-projective-complement',lambda r:r.pop('projective_complement')),
    ('wrong-degree-eight-complement',lambda r:r.__setitem__('projective_complement','hyperplane-square:degree-eight')),
    ('other-receiver',lambda r:r.__setitem__('receiver','all-plus-Fermat-sextic')),
    ('false-integrality-claim',lambda r:r.__setitem__('integral',True)),
    ('float-coefficient',lambda r:r['residual_basis_coefficients'].__setitem__(12,0.5)),
    ('noncanonical-coefficient',lambda r:r['residual_basis_coefficients'].__setitem__(12,'2/4')),
    ('oversized-coefficient',lambda r:r['residual_basis_coefficients'].__setitem__(12,'9'*129))]:
    req=copy.deepcopy(ovalid);mutate(req);receipt=run('octic',name,req,2);assert receipt['status']=='guard-rejected'
(out/'summary.json').write_text(json.dumps({'schema':'Theory442IndependentRequests-v1','status':'PASS','automatic_promotions':0,'tests':records},indent=2)+'\n')
print(json.dumps({'status':'PASS','tests':len(records),'output':str(out)}))
