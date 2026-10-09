"""Execute the actual global84 integer-period window on new dense phases.

The MILP proposes an offset branch. Exact rational reconstruction and a
primitive integral centered dual certify global optimality when available.
Otherwise the exact upper witness and bounded search gap remain distinct.
"""
import sys,json,random,math
from pathlib import Path
from fractions import Fraction as Q
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT/'campaign-code/theory361/work2-frontier'))
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
import theory348_integral as N,theory349_integral as P,work2_probe as Probe


def enc(c):return [[int(a),str(v)]for a,v in sorted(c.items())if v]
def dec(c):return {int(a):Q(v)for a,v in c}


def main():
    rng=random.Random(36784);rows=[];basis=N.top_dual(0);keys=list(basis)
    cycles=Probe.CYCLES[1:81]+Probe.CYCLES[81:]
    A=Probe.MAT[1:,:];U=P.UPPER
    # g324, norm1, integer offset84; use every actual period coordinate.
    eq=np.column_stack((A,np.zeros(84),-np.eye(84)))
    box=np.column_stack((Probe.INEQ,np.zeros((648,84))))
    for fixture in range(3):
        values=[Q(rng.randrange(-9,10),19)for key in keys]
        base=N.add(*[(v,t)for v,t in zip(basis.values(),values)])
        periods=[N.evaluate(base,c)for c in cycles]
        offset_low=[math.ceil(-sum(map(abs,c.values()))*U-p)for c,p in zip(cycles,periods)]
        offset_high=[math.floor(sum(map(abs,c.values()))*U-p)for c,p in zip(cycles,periods)]
        lower=np.r_[-float(U)*np.ones(324),0,offset_low]
        upper=np.r_[float(U)*np.ones(324),float(U),offset_high]
        ans=milp(np.r_[np.zeros(324),1,np.zeros(84)],integrality=np.r_[np.zeros(325),np.ones(84)],
                 bounds=Bounds(lower,upper),constraints=[LinearConstraint(eq,np.array(periods,float),np.array(periods,float)),
                                                       LinearConstraint(box,-np.inf,0)],
                 options={'time_limit':20,'mip_rel_gap':0})
        row=dict(fixture=fixture,base=enc(base),period_coordinates=[str(v)for v in values],
                 all84_visible=True,exact_window_bounds=list(zip(offset_low,offset_high)),
                 search_status=int(ans.status),search_message=ans.message,
                 numerical_MILP_is_not_mathematical_authority=True,
                 exhaustive_global_window_executed=False)
        if ans.x is not None:
            offsets=[int(round(v))for v in ans.x[325:]]
            J=N.add(*[(v,k)for v,k in zip(basis.values(),offsets)if k])
            shifted=N.add((base,1),(J,1))
            exact=Probe.solve(shifted,'global84-shift-'+str(fixture),Q(1))
            g=dec(exact['g']);dual={a:int(v)for a,v in exact['dual_cycle']}
            h=P.arithmetic_dual_contraction(3,N.add((g,1),(base,-1),(J,-1)))
            assert g==N.add((base,1),(P.arithmetic_delta(2,h),1),(J,1))
            assert all((P.periods(g)[k]-v).denominator==1 for k,v in P.periods(base).items())
            global_lower=abs(P.centered(N.evaluate(base,dual)))/sum(map(abs,dual.values()))
            radius=N.inf_norm(g)
            row.update(offsets=offsets,nonzero_offsets=sum(k!=0 for k in offsets),g=enc(g),h=enc(h),J=enc(J),
                       exact_upper=str(radius),actual_closed_primitive_dual=enc(dual),centered_global_lower=str(global_lower),
                       global_optimum_proved=radius==global_lower,
                       exact_gap=str(radius-global_lower),all324_equations=True,all85_modular_periods=True,
                       solver_reported_gap=float(getattr(ans,'mip_gap',float('nan'))))
            print('full84 fixture',fixture,'new offset count',row['nonzero_offsets'],'exact upper',radius,'exact lower',global_lower,'globalproved',radius==global_lower,flush=True)
        else:
            row['global_optimum_proved']=False
            row['residual']='No offset incumbent within frozen20second MILP proposal budget; previous finite exact window theorem remains unexecuted globally.'
            print('full84 fixture',fixture,'bounded proposal stopped',ans.message,flush=True)
        rows.append(row)
    out=dict(schema='Theory367ExecutedGlobal84OffsetWindow-v1',automatic_promotions=0,
             universal_upper=str(U),rows=rows,proposal_seconds_per_fixture=20,
             full_global_phase_torus_closed=False,
             reopening='Exact branch-and-bound certificates or a new arithmetic zonotope/network mechanism; extend proposal budget only when it can reduce actual unresolved global gap.')
    (OUT/'global84-window-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
