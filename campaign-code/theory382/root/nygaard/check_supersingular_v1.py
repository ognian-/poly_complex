"""Construct exact new receiver controls, including nontrivial coefficient twists."""
from pathlib import Path
from hashlib import sha256
import copy
import json
import subprocess
import sys
import supersingular_nygaard_v1 as n

D=Path(__file__).resolve().parent
R=D.parents[3]

def pin(p):
    b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())

def save(name,x):
    p=D/name
    assert not p.exists(),name
    p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
    return p

def inp(r=1,s=1,b=None):
    return dict(schema=n.INPUT,curve=n.CURVE,coefficient_model="Z3-descended-marking",
                cut=r,iteration=s,basis=b or n.I)

def main():
    rows=[]
    bases=[n.I,[[1,1],[0,1]],[[1,0],[1,1]],[[0,1],[1,0]],[[2,1],[1,1]],[[1,-2],[0,1]]]
    for r in range(1,9):
        for s in range(1,13):
            for b in bases:
                o=n.solve(inp(r,s,b))
                rows.append(dict(r=r,s=s,basis=b,exponents=o['cohomology']['degree1_3adic_exponents'],
                                 length=o['cohomology']['length'],homotopy=o['scalar_nullhomotopy']['homotopy']))
    examples={'positive':inp(),'changed':inp(2,3,[[1,1],[0,1]]),'even':inp(1,4,[[0,1],[1,0]])}
    for name,x in examples.items():
        ip=save(name+'-input-v1.json',x)
        proc=subprocess.run([sys.executable,str(D/'supersingular_nygaard_v1.py'),'--input',str(ip)],capture_output=True,text=True)
        assert proc.returncode==0,proc.stderr
        save(name+'-output-v1.json',json.loads(proc.stdout))
    bad={}
    for name,key,val in [('Boolean','cut',True),('iteration','iteration',13),('curve','curve','ordinary-E'),
                         ('semilinear','coefficient_model','arbitrary-Frobenius'),('nonunimodular','basis',[[3,0],[0,1]]),
                         ('schema','schema','other')]:
        x=inp();x[key]=val;bad[name]=x
    hostile=[]
    for name,x in bad.items():
        ip=save('hostile-'+name+'-input-v1.json',x)
        proc=subprocess.run([sys.executable,str(D/'supersingular_nygaard_v1.py'),'--input',str(ip)],capture_output=True,text=True)
        out=json.loads(proc.stdout)
        assert proc.returncode==2 and out['status']=='guard-rejected'
        save('hostile-'+name+'-output-v1.json',out)
        hostile.append(name)
    # Unramified quadratic coefficients Z/3^a[i], sigma(i)=-i. This checks
    # the raw semilinear operators independently of the scalar-only port.
    semilinear=[]
    for a in [1,2,3]:
        mod=3**a
        def sigma(x): return (x[0]%mod,-x[1]%mod)
        def add(x,y): return ((x[0]+y[0])%mod,(x[1]+y[1])%mod)
        def scalar(c,x): return (c*x[0]%mod,c*x[1]%mod)
        def op(m,x,twist):
            z=[sigma(v) if twist else v for v in x]
            return [add(scalar(m[i][0],z[0]),scalar(m[i][1],z[1])) for i in range(2)]
        count=0
        for x0 in [(1,1),(2,0),(0,1),(4,5)]:
            for x1 in [(0,1),(2,2),(1,0)]:
                x=[x0,x1]
                assert op(n.F0,op(n.scale(-1,n.F0),x,True),True)==[scalar(3,z) for z in x]
                assert op(n.scale(-1,n.F0),op(n.F0,x,True),True)==[scalar(3,z) for z in x]
                # Omitting the coefficient twist changes this actual vector.
                if x==[(1,1),(0,1)]: assert op(n.F0,x,True)!=op(n.F0,x,False)
                count+=1
        semilinear.append(dict(coefficient_modulus=mod,vectors=count,FV_equals_VF_equals_3=True,untwisted_hostile_detected=True))
    receipt=dict(schema='Theory382SupersingularFiniteChecks-v1',status='PASS',
        exact_marked_cases=len(rows),rows=rows,public_direct_examples=list(examples),hostile_cases=hostile,
        semilinear_coefficient_controls=semilinear,independent_mathematical_families=1,
        arithmetic_does_not_prove_geometric_imports=True,automatic_promotions=0,
        implementation=pin(D/'supersingular_nygaard_v1.py'))
    save('finite-checks-v1.json',receipt)
    # New genuine geometric receiver of the inherited common-flag service.
    for name in ['positive','changed']:
        o=n.solve(examples[name]);h=o['scalar_nullhomotopy'];f=o['F'];flags=h['full_rank_lattice_flags'];b=o['cone_differential']
        data=dict(schema='RetainedLatticeFlagHomotopyInput-v1',prime=3,retained_exponent=1,
            source_dimensions=[2,2],target_dimensions=[2,2],source_differentials=[b],target_differentials=[b],
            map=[n.scale(h['scalar'],n.I),n.scale(h['scalar'],n.I)],
            lower_homotopy=[[[v%3 for v in row] for row in h['homotopy']]],
            source_flags=[[stage,stage] for stage in flags],target_flags=[[stage,stage] for stage in flags],
            source_operator=[f,f],target_operator=[f,f])
        save('geometric-flags-'+name+'-input-v1.json',data)
    print(json.dumps(dict(status='PASS',marked_cases=len(rows),semilinear_vectors=36,hostiles=len(hostile))))

if __name__=='__main__':main()
