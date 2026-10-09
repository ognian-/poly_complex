"""All84-direction local rays and genuinely unequal three-star probes.

An LP suggests witnesses. Actual integral duals and rational primal/primitive
certificates decide every reported optimum, preserving the modular distinction.
"""
import sys,json,random
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(ROOT/'campaign-code/theory361/work2-frontier'))
import theory348_integral as N,theory349_integral as P,theory359_work2 as W,work2_probe as Probe
STARS=[W.star(i)for i in range(3)];INTERNAL=set(a for i,j in combinations(range(3),2)for a in set(STARS[i])&set(STARS[j]));LEAVES=[sorted(set(x)-INTERNAL)for x in STARS]
SUBSETS=[S for k in range(1,4)for S in combinations(range(3),k)];CUTS=[N.add(*[(STARS[i],1)for i in S])for S in SUBSETS]
def dec(rows):return {int(i):Q(v)for i,v in rows}
def enc(c):return [[int(i),str(v)]for i,v in sorted(c.items())if v]
def exact_ray(base,name):
    raw=Probe.solve(base,name,Q(1));g=dec(raw['g']);dual={a:int(v)for a,v in raw['dual_cycle']};pair=N.evaluate(base,dual);r=N.inf_norm(g);weight=sum(map(abs,dual.values()))
    assert pair and abs(pair)/weight==r
    scale=min(Q(1),Q(1,2*abs(pair)));f={a:v*scale for a,v in base.items()};gs={a:v*scale for a,v in g.items()}
    h=P.arithmetic_dual_contraction(3,N.add((gs,1),(f,-1)))
    assert P.arithmetic_delta(2,h)==N.add((gs,1),(f,-1))
    assert abs(P.centered(N.evaluate(f,dual)))/weight==N.inf_norm(gs)
    # Dense given correction and integral cochain are actual receiver inputs.
    h0={a:Q((a*17+len(name))%37-18,101)for a in range(486)if(a*17+len(name))%37!=18}
    J0={a:(a*11+len(name))%13-6 for a in range(324)if(a*11+len(name))%13!=6}
    ff=N.add((f,1),(P.arithmetic_delta(2,h0),1),(J0,1));hh=N.add((h,1),(h0,-1));JJ={a:-v for a,v in J0.items()}
    assert gs==N.add((ff,1),(P.arithmetic_delta(2,hh),1),(JJ,1))
    assert all((P.periods(gs)[k]-v).denominator==1 for k,v in P.periods(ff).items())
    return dict(name=name,base=enc(base),unmodded_primal=enc(g),integral_dual=enc(dual),dual_l1=weight,unscaled_pairing=str(pair),unmodded_radius=str(r),proved_scale_interval='0<=lambda<='+str(scale),executed_scale=str(scale),f=enc(ff),h0=enc(h0),J0=enc(J0),g=enc(gs),h=enc(hh),J=enc(JJ),all324_equations=True,all85_modular_periods=True,global_modular_optimum_at_executed_scale=str(N.inf_norm(gs)),automatic_promotions=0)
def main():
    rng=random.Random(366);rows=[]
    # Every old independent period coordinate appears, with no star support
    #restriction; these are new dense inputs, not trust replays.
    duals=N.top_dual(0)
    for k in range(8):
        base=N.add(*[(v,Q(rng.randrange(-17,18),19))for v in duals.values()])
        rows.append(exact_ray(base,'dense-all84-'+str(k)));print(rows[-1]['name'],rows[-1]['global_modular_optimum_at_executed_scale'],flush=True)
    unequal=[];fail7=[]
    for k in range(24):
        masses=[[Q(rng.randrange(1,31),1)for a in L]for L in LEAVES]
        total=sum(sum(z)for z in masses);masses=[[v/(2*total)for v in z]for z in masses]
        base=N.add(*[({a:STARS[i][a]*v for a,v in zip(L,masses[i])},1)for i,L in enumerate(LEAVES)])
        row=exact_ray(base,'unequal18-'+str(k));row['individual_masses']=[[str(v)for v in z]for z in masses]
        seven=max(abs(N.evaluate(base,c))/sum(map(abs,c.values()))for c in CUTS);actual=Q(row['unmodded_radius']);row['seven_center_cut_bound']=str(seven);row['seven_cut_sufficient_on_fixture']=seven==actual
        if actual>seven:fail7.append(dict(fixture=k,seven=str(seven),actual=str(actual),dual=row['integral_dual']))
        unequal.append(row);print(row['name'],'seven',seven,'actual',actual,'extra',actual>seven,flush=True)
    # Universal bounded integer period window: no optimizer can need offsets
    #beyond these ranges because the known lift supplies a norm<=55/162.
    U=P.UPPER;bounds=[]
    cycles=[('attachment',v,W.star(v))for v in range(81)]+[('torus',list(I),N.coordinate_inclusion(3,{I:1}))for I in N.AXIS_SETS[3]]
    for kind,address,c in cycles:
        w=sum(map(abs,c.values()));bounds.append(dict(kind=kind,address=address,l1=w,period_absolute_bound=str(w*U)))
    out=dict(schema='Theory366All84Work2RayAndUnequal18-v1',automatic_promotions=0,original_counts=[324,486,85],all84_ray_fixtures=rows,unequal18_fixtures=unequal,seven_cut_hostiles=fail7,universal_ray_statement='Every rational original cochain direction has a rational unmodded minimizer and primitive integral closed dual. For any supplied exact pair(g,c), the modular optimum equals lambda||g||∞ whenever0<=lambda<=1/(2|<f,c>|). This supplies every direction locally; it is not the full global phase-torus optimum.',global84_finite_window=dict(universal_upper=str(U),period_bounds=bounds,integer_offset_rule='ceil(-wU-P_i(f)) <= k_i <= floor(wU-P_i(f)); sum81attachment target periods=0; all4torus periods included',finite_exact_algorithm='Enumerate the bounded integer offsets; solve each rational LP exactly by finite rational vertex enumeration and select its minimum. Recover actual integral-period cochain using primitive84 top_dual and h via the native contraction.',finite_window_exhaustively_executed=False,efficient_global_solver_claimed=False),actual_original_C4_added=0)
    (OUT/'global-work2-rays-unequal18-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('new full84 rays',len(rows),'unequal18',len(unequal),'seven-cut failures',len(fail7),'PASS')
if __name__=='__main__':main()
