"""Prospective changed-input full-period probe; exact outcomes only are evidence."""
from pathlib import Path
from fractions import Fraction as Q
from functools import reduce
from math import gcd,lcm
import json
import numpy as np
from scipy.optimize import linprog
import theory348_integral as n
import theory349_integral as p
import theory359_work2 as w
import theory360_group_higher as prior

OUT=Path(__file__).resolve().parent
B0,B1,L,R=prior.stars()
CYCLES=[w.star(v) for v in range(81)]+[n.coordinate_inclusion(3,{axes:1}) for axes in n.AXIS_SETS[3]]
MAT=np.array([[c.get(a,0) for a in range(324)] for c in CYCLES],dtype=float)
EQ=np.column_stack((MAT,np.zeros(85)))
INEQ=np.vstack((np.column_stack((np.eye(324),-np.ones(324))),np.column_stack((-np.eye(324),-np.ones(324)))))

def enc(x):return [[int(a),str(v)] for a,v in sorted(x.items()) if v]
def solve(base,name,scale=Q(1,10)):
    rhs=np.array([float(n.evaluate(base,c)) for c in CYCLES])
    ans=linprog(np.r_[np.zeros(324),1.],A_ub=INEQ,b_ub=np.zeros(648),A_eq=EQ,b_eq=rhs,bounds=[(None,None)]*324+[(0,None)],method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    g={a:Q(float(v)).limit_denominator(10**6) for a,v in enumerate(ans.x[:324]) if abs(v)>1e-9}
    if p.periods(g)!=p.periods(base):raise ArithmeticError('rational full85 reconstruction failed')
    multipliers=[Q(float(v)).limit_denominator(10**6) for v in ans.eqlin.marginals]
    c=n.add(*[(cycle,y) for cycle,y in zip(CYCLES,multipliers) if y])
    den=reduce(lcm,[v.denominator for v in c.values()],1)
    ints={a:int(v*den) for a,v in c.items()}
    div=reduce(gcd,[abs(v) for v in ints.values()])
    c={a:v//div for a,v in ints.items()}
    f={a:v*scale for a,v in base.items()};g={a:v*scale for a,v in g.items()}
    if n.boundary(3,c):raise ArithmeticError('dual is not an actual closed integral cycle')
    phase=n.evaluate(f,c);weight=sum(abs(v) for v in c.values());lower=abs(p.centered(phase))/weight
    radius=n.inf_norm(g)
    globally_attained=radius==lower
    row=dict(name=name,base=enc(base),scale=str(scale),g=enc(g),full85periods_exact=True,dual_cycle=enc(c),dual_l1=weight,input_dual_period=str(phase),centered_dual_period=str(p.centered(phase)),modular_lower=str(lower),exact_upper=str(radius),global_modular_optimum_proved=globally_attained,numerical_proposal_objective=float(ans.fun),automatic_promotions=0)
    if globally_attained:
        residual=n.add((g,1),(f,-1))
        h=p.arithmetic_dual_contraction(3,residual)
        if p.arithmetic_delta(2,h)!=residual:raise ArithmeticError('full324/486 primitive reconstruction')
        row.update(f=enc(f),h=enc(h),all324literal_equations=True,primitive_dimension=486)
    return row

def main():
    cases=[]
    for value in [Q(1,4),Q(1,2),Q(3,4),Q(5,4),Q(-1),Q(-1,2),Q(-2)]:
        base=n.add(({a:B0[a]*Q(1,7) for a in L},1),({a:B1[a]*value/Q(7) for a in R},1))
        row=solve(base,'uniform-unbalanced-right-'+str(value));cases.append(row)
        print(row['name'],row['exact_upper'],row['modular_lower'],row['dual_l1'],row['global_modular_optimum_proved'],flush=True)
    (OUT/'changed-uniform-probes.json').write_text(json.dumps(cases,indent=2)+'\n')
    pairs=[]
    for i in L:
        for j in R:
            row=solve({i:B0[i],j:-B1[j]},'mixed-pair-'+str(i)+'-'+str(j),Q(1))
            # Integer unit phase is deliberately not a globalmodular claim.
            row['global_modular_optimum_proved']=False
            row['scope']='exact unmodded full85 uppercertificate; scaled cone needs independent modular dual'
            h=p.arithmetic_dual_contraction(3,n.add((dict((a,Q(v)) for a,v in row['g']),1),({i:B0[i],j:-B1[j]},-1)))
            if p.arithmetic_delta(2,h)!=n.add((dict((a,Q(v)) for a,v in row['g']),1),({i:B0[i],j:-B1[j]},-1)):raise ArithmeticError('mixedpair exactprimitive')
            row['h']=enc(h);pairs.append(row)
    (OUT/'mixed-pair-certificates.json').write_text(json.dumps(pairs,indent=2)+'\n')
    print('mixed49 norms',sorted(set(row['exact_upper'] for row in pairs)),flush=True)

if __name__=='__main__':main()
