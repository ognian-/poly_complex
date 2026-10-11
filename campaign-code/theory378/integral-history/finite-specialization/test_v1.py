#!/usr/bin/env python3
"""Public CLI tests: changed valid matrices, independent Smith check, hostile guards."""
import copy, hashlib, itertools, json, math, pathlib, subprocess, sys
HERE=pathlib.Path(__file__).resolve().parent

def mono(coef,*powers): return [{'coefficient':coef,'powers':list(powers)}]
def example(p=3,s=2,coupled=True):
    z=[]; q=lambda a,c=1:mono(c,*([a]*s))
    return {'schema':'FiniteHorizontalSpecializationInput-v1','prime':p,'variables':s,
            'matrix':[[q(2),q(1,p) if coupled else z,z],
                      [z,q(3),q(1,p*p) if coupled else z],
                      [z,z,q(4)]]}
def run(name,data,accept=True):
    path=HERE/(name+'.json'); path.write_text(json.dumps(data,indent=2)+'\n')
    cmd=[sys.executable,str(HERE/'checker_v1.py'),str(path)]
    p=subprocess.run(cmd,text=True,capture_output=True,check=False)
    output=json.loads(p.stdout)
    assert (p.returncode==0)==accept,(name,p.returncode,p.stdout,p.stderr)
    assert output['status']==('accepted' if accept else 'rejected')
    (HERE/(name+'-receipt.json')).write_text(json.dumps(output,indent=2)+'\n')
    return output,{'name':name,'invocation':[str(x) for x in cmd], 'exit_code':p.returncode,'status':output['status']}

def main():
    tests=[]
    a,r=run('coupled-p3-s2',example());tests.append(r)
    b,r=run('diagonal-p3-s2',example(coupled=False));tests.append(r)
    c,r=run('coupled-p5-s3',example(5,3));tests.append(r)
    assert a['branch_smith_valuations']==[[1,1,7]]*2
    assert a['specialized_smith_valuations']==[3,4,11]
    assert b['branch_smith_valuations']==[[2,3,4]]*2
    assert b['specialized_smith_valuations']==[4,6,8]
    assert c['specialized_smith_valuations']==[4,5,18]
    # Independent integer minor-gcd reconstruction, no polynomial engine reuse.
    def intdet(m):
        if len(m)==1: return m[0][0]
        return sum((-1)**j*m[0][j]*intdet([r[:j]+r[j+1:] for r in m[1:]]) for j in range(len(m)))
    for out in (a,b,c):
        cumulative=[]; m=out['specialized_matrix']; n=len(m)
        for k in range(1,n+1):
            g=0
            for rows in itertools.combinations(range(n),k):
                for cols in itertools.combinations(range(n),k):
                    g=math.gcd(g,intdet([[m[i][j] for j in cols] for i in rows]))
            v=0
            while g%out['prime']==0: g//=out['prime'];v+=1
            cumulative.append(v)
        vals=[cumulative[0]]+[y-x for x,y in zip(cumulative,cumulative[1:])]
        assert vals==out['specialized_smith_valuations']
    for name,data in [('hostile-p-factor',{'schema':'FiniteHorizontalSpecializationInput-v1','prime':3,'variables':1,'matrix':[[mono(3,1)]]}),
                      ('hostile-zero-specialization',{'schema':'FiniteHorizontalSpecializationInput-v1','prime':3,'variables':1,'matrix':[[mono(1,1)+mono(-3,0)]]}),
                      ('hostile-composite-prime',example(9,2)),
                      ('hostile-boolean-coefficient',{'schema':'FiniteHorizontalSpecializationInput-v1','prime':3,'variables':1,'matrix':[[mono(True,1)]]})]:
        _,r=run(name,data,False);tests.append(r)
    result={'schema':'Theory378FiniteSpecializationTests-v1','status':'pass','tests':tests,
            'changed_valid_inputs':3,'hostile_inputs':4,'independent_check':'Independent recursive integer determinants and gcd of every minor on all three specialized matrices',
            'extension_comparison':{'same_branch_length_each':9,'same_vertical_total':18,'diagonal':[4,6,8],'coupled':[3,4,11]},
            'automatic_promotions':0}
    (HERE/'tests-receipt-v1.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
