"""Finish exact dense branches after the complete joint star cover.

For every remaining star assignment, enumerate every necessary integral
coordinate-period window and export an exact primitive native LP dual.
"""
import sys,json,math,itertools,time
from pathlib import Path
from fractions import Fraction as Q
from functools import reduce
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(ROOT/'campaign-code/theory361/work2-frontier'))
import theory348_integral as N,theory349_integral as P,work2_probe as Probe
import numpy as np
from scipy.optimize import linprog
def enc(c):return [[int(a),str(v)]for a,v in sorted(c.items())if v]
def main():
    old=json.loads((ROOT/'campaign-code/theory367/higher-history/global84-window-receipt-v1.json').read_text())
    joint=json.loads((OUT/'joint-star-cover-receipt-v1.json').read_text());basis=list(N.top_dual(0).values());rows=[]
    for o,j in zip(old['rows'],joint['rows']):
        f={int(a):Q(b)for a,b in o['base']};r0=Q(o['exact_upper']);variables=j['ambiguous_vertices'];iv={v:k for k,v in enumerate(variables)};periods=[N.evaluate(f,c)for c in Probe.CYCLES]
        coord_bounds=[]
        for p,c in zip(periods[81:],Probe.CYCLES[81:]):
            w=sum(abs(v)for v in c.values());coord_bounds.append((math.ceil(-w*r0-p),math.floor(w*r0-p)))
        certificates={};cases=[];unclosed=[]
        for assignment in j['surviving_assignments']:
            star_values=[Q(ch[1 if v in iv and assignment&(1<<iv[v]) else 0])for v,ch in enumerate(j['strict_star_choices'])]
            star_offsets=[int(a-b)for a,b in zip(star_values,periods[:81])]
            assert sum(star_values)==0
            for coord in itertools.product(*(range(a,b+1)for a,b in coord_bounds)):
                offsets=star_offsets[1:]+list(coord)
                J=N.add(*[(c,v)for c,v in zip(basis,offsets)if v]);shifted=N.add((f,1),(J,1))
                rhs=np.asarray([float(N.evaluate(shifted,c))for c in Probe.CYCLES])
                answer=linprog(np.r_[np.zeros(324),1.],A_ub=Probe.INEQ,b_ub=np.zeros(648),A_eq=Probe.EQ,b_eq=rhs,bounds=[(None,None)]*324+[(0,None)],method='highs')
                if not answer.success:raise ArithmeticError(answer.message)
                y=[Q(float(x)).limit_denominator(10**7)for x in answer.eqlin.marginals]
                cycle=N.add(*[(c,v)for c,v in zip(Probe.CYCLES,y)if v]);den=math.lcm(*(v.denominator for v in cycle.values()));ints={a:int(v*den)for a,v in cycle.items()};d=reduce(math.gcd,[abs(v)for v in ints.values()]);cycle={a:v//d for a,v in ints.items()}
                assert not N.boundary(3,cycle)
                lower=abs(N.evaluate(shifted,cycle))/sum(abs(v)for v in cycle.values())
                key=json.dumps(enc(cycle),separators=(',',':'))
                cid=certificates.setdefault(key,dict(id=len(certificates),cycle=enc(cycle),l1=sum(abs(v)for v in cycle.values())))['id']
                case=dict(star_assignment=assignment,coordinate_offsets=list(coord),dual_id=cid,exact_branch_lower=str(lower),rejects_radius_below_incumbent=lower>=r0)
                cases.append(case)
                if lower<r0:unclosed.append(case)
            print('branch fixture',o['fixture'],'star assignment',assignment,'cases',len(cases),'unclosed',len(unclosed),flush=True)
        row=dict(fixture=o['fixture'],exact_upper=str(r0),coordinate_window=coord_bounds,remaining_star_assignment_count=len(j['surviving_assignments']),complete_remaining_coordinate_cases=len(cases),dual_certificates=list(certificates.values()),cases=cases,unclosed_cases=unclosed,global_optimum_proved=j['global_optimum_proved']or not unclosed,all_duals_actual_closed_native_integral=True)
        rows.append(row)
    result=dict(schema='Theory368Dense84CompleteSurvivorBranchCertificates-v1',automatic_promotions=0,rows=rows,proof='Belowr0 every full84branch has a strict starassignment. Joint covers reject all except listed survivors. Each remaining coordinate offset lies in the exact l1period window; every listed branch dual gives exact lower>=r0 when proved. Existing actual g,h,J upper then gives equality.',all84_not_only_star_constraints=True,broad_global_phase_torus_family_closed=False,numerical_proposal_authority=False)
    (OUT/'survivor-branch-certificates-receipt-v1.json').open('x').write(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
