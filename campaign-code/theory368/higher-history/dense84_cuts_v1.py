"""New exact modular cycle cuts and incumbent-tight integer windows.

Numerics propose; every exported lower/upper equation is checked over Q.
No global optimality claim follows from the MILP status.
"""
import sys,json,math,random
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
from functools import reduce
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT/'campaign-code/theory361/work2-frontier'))
import theory348_integral as N,theory349_integral as P,work2_probe as Probe
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
def dec(x):return {int(a):Q(v) for a,v in x}
def enc(x):return [[int(a),str(v)]for a,v in sorted(x.items())if v]
def primitive(c):
    d=reduce(gcd,[abs(int(v))for v in c.values()],0)
    return {a:int(v)//d for a,v in c.items()} if d else {}
def main():
    old=json.loads((ROOT/'campaign-code/theory367/higher-history/global84-window-receipt-v1.json').read_text())
    cycles=Probe.CYCLES[1:];A=Probe.MAT[1:];basis=list(N.top_dual(0).values());rows=[]
    rng=random.Random(36884)
    cuts=[dict(c)for c in Probe.CYCLES]
    # Bounded changed certificate family: native sums, never abstract vectors.
    for _ in range(14000):
        ix=rng.sample(range(85),rng.randrange(2,6))
        c=N.add(*[(Probe.CYCLES[j],rng.choice([-2,-1,1,2]))for j in ix])
        c=primitive(c)
        if c:cuts.append(c)
    for item in old['rows']:
        f=dec(item['base']);priorg=dec(item['g']);h=dec(item['h']);J=dec(item['J']);r0=Q(item['exact_upper'])
        assert priorg==N.add((f,1),(P.arithmetic_delta(2,h),1),(J,1))
        assert N.inf_norm(priorg)==r0
        periods=[N.evaluate(f,c)for c in cycles]
        bounds=[(math.ceil(-sum(abs(v)for v in c.values())*r0-p),math.floor(sum(abs(v)for v in c.values())*r0-p))for c,p in zip(cycles,periods)]
        best=(Q(0),{})
        for c in cuts:
            value=abs(P.centered(N.evaluate(f,c)))/sum(abs(v)for v in c.values())
            if value>best[0]:best=(value,c)
        assert not N.boundary(3,best[1])
        eq=np.column_stack((A,np.zeros(84),-np.eye(84)))
        box=np.column_stack((Probe.INEQ,np.zeros((648,84))))
        low=np.r_[-float(r0)*np.ones(324),0,[x[0]for x in bounds]]
        high=np.r_[float(r0)*np.ones(324),float(r0),[x[1]for x in bounds]]
        ans=milp(np.r_[np.zeros(324),1,np.zeros(84)],integrality=np.r_[np.zeros(325),np.ones(84)],bounds=Bounds(low,high),constraints=[LinearConstraint(eq,np.asarray(periods,float),np.asarray(periods,float)),LinearConstraint(box,-np.inf,0)],options={'time_limit':25,'mip_rel_gap':0})
        row=dict(fixture=item['fixture'],input=enc(f),necessary_prior_upper=str(r0),exact_lower=str(best[0]),dual=enc(best[1]),closed_integral_dual=True,incumbent_tight_full84_window=bounds,window_sizes=[b-a+1 for a,b in bounds],proposal_status=int(ans.status),proposal_message=ans.message,global_optimum_proved=False,numerical_status_not_authority=True)
        if ans.x is not None:
            offsets=[int(round(x))for x in ans.x[325:]]
            JJ=N.add(*[(c,v)for c,v in zip(basis,offsets)if v])
            branch=Probe.solve(N.add((f,1),(JJ,1)),'368-dense-'+str(item['fixture']),Q(1))
            g=dec(branch['g']);hh=P.arithmetic_dual_contraction(3,N.add((g,1),(f,-1),(JJ,-1)))
            assert g==N.add((f,1),(P.arithmetic_delta(2,hh),1),(JJ,1))
            assert all((v-P.periods(f)[k]).denominator==1 for k,v in P.periods(g).items())
            radius=N.inf_norm(g)
            row.update(exact_upper=str(radius),g=enc(g),h=enc(hh),J=enc(JJ),all324_equations=True,all85_modular_periods=True,exact_gap=str(radius-best[0]),offsets=offsets,global_optimum_proved=radius==best[0])
        else:row.update(exact_upper=str(r0),exact_gap=str(r0-best[0]),retained_prior_witness=True)
        print('dense',item['fixture'],'lower',row['exact_lower'],'upper',row['exact_upper'],'gap',row['exact_gap'],'windowbits',sum(math.log2(x)for x in row['window_sizes']),flush=True)
        rows.append(row)
    result=dict(schema='Theory368Dense84ExactCutsAndTightWindows-v1',automatic_promotions=0,rows=rows,bounded_cut_family_size=len(cuts),full_original_receiver='324 three-cells/486 two-cochains/85 entered periods, rank84',window_theorem='Any improvement g with norm<=r0 obeys ceil(-||c_j||1*r0-p_j)<=n_j<=floor(||c_j||1*r0-p_j) for every84independent integral cycle. No better branch is excluded.',lower_theorem='For every closed integral native c and every g=f+delta h+J with integral J, ||g||infinity >= dist(<f,c>,Z)/||c||1.',broad_radius_parent_closed=False,reopening='Exact branch-and-bound infeasibility certificates or stronger jointly modular cut covers; all84 incumbent-tight windows retained.')
    (OUT/'dense84-cuts-receipt-v1.json').open('x').write(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
