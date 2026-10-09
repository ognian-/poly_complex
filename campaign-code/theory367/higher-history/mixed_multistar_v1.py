"""New mixed-sign/multistar exact modular certificates and hostile cut tests.

LP outputs are proposals only. Full rational period/primitive equations and
actual closed primitive integral cycles decide the global modular claim.
"""
import sys,json,random
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations,product
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT/'campaign-code/theory361/work2-frontier'))
import theory348_integral as N, theory349_integral as P, theory359_work2 as W
import work2_probe as Probe


def enc(c):return [[int(a),str(v)]for a,v in sorted(c.items())if v]
def dec(c):return {int(a):Q(v)for a,v in c}


def certify(base,name):
    raw=Probe.solve(base,name,Q(1));g=dec(raw['g']);c={a:int(v)for a,v in raw['dual_cycle']}
    pair=N.evaluate(base,c);r=N.inf_norm(g);weight=sum(map(abs,c.values()))
    assert not N.boundary(3,c) and abs(pair)/weight==r
    # Deliberately choose a modular scale away from a previously used ray
    #endpoint. This preserves arbitrary mixed signs and all star placements.
    scale=Q(2,5)/abs(pair)
    f={a:v*scale for a,v in base.items()};gg={a:v*scale for a,v in g.items()}
    h=P.arithmetic_dual_contraction(3,N.add((gg,1),(f,-1)))
    assert P.arithmetic_delta(2,h)==N.add((gg,1),(f,-1))
    assert P.periods(gg)==P.periods(f)
    lower=abs(P.centered(N.evaluate(f,c)))/weight
    assert lower==N.inf_norm(gg)
    return dict(name=name,base=enc(base),scale=str(scale),f=enc(f),g=enc(gg),h=enc(h),
                primitive_integral_dual=enc(c),dual_l1=weight,
                unmodded_radius=str(r),global_modular_radius=str(lower),
                all324_native_equations=True,all85_period_equalities=True,
                centered_dual_period=str(P.centered(N.evaluate(f,c))))


def leaves(roots):
    stars=[W.star(v)for v in roots]
    internal=set(a for i,j in combinations(range(len(stars)),2)for a in set(stars[i])&set(stars[j]))
    return stars,[sorted(set(s)-internal)for s in stars]


def signed_cuts(stars):
    out=[]
    for eps in product((-1,0,1),repeat=len(stars)):
        if not any(eps)or next(e for e in eps if e)!=1:continue
        c=N.add(*[(s,e)for s,e in zip(stars,eps)if e]);w=sum(map(abs,c.values()))
        if w:out.append((eps,c,w))
    return out


def main():
    rng=random.Random(367);rows=[];hostiles=[]
    for roots in [[0,1,2],[0,1,3,9],[0,1,2,3,9],[0,4,13,40,80]]:
        stars,L=leaves(roots);cuts=signed_cuts(stars)
        for k in range(8):
            masses=[[Q(rng.randrange(-17,18),19)for a in v]for v in L]
            base=N.add(*[({a:stars[i][a]*t for a,t in zip(v,masses[i])},1)for i,v in enumerate(L)])
            if not base:continue
            row=certify(base,'mixed-'+','.join(map(str,roots))+'-'+str(k))
            row.update(roots=roots,individual_leaf_masses=[[str(t)for t in v]for v in masses])
            cutbound=max(abs(N.evaluate(base,c))/w for eps,c,w in cuts)
            row['all_selected_signed_subset_cuts_bound']=str(cutbound)
            row['all_selected_signed_subset_cuts_sufficient']=cutbound==Q(row['unmodded_radius'])
            if cutbound<Q(row['unmodded_radius']):
                hostiles.append(dict(name=row['name'],roots=roots,signed_cut_bound=str(cutbound),actual=str(row['unmodded_radius']),extra_native_dual=row['primitive_integral_dual']))
            rows.append(row)
            print(row['name'],'unmodded',row['unmodded_radius'],'signedcuts',cutbound,'extra',cutbound<Q(row['unmodded_radius']),flush=True)
    out=dict(schema='Theory367MixedMultistarExactWork2-v1',automatic_promotions=0,
             original_counts=[324,486,85],rows=rows,insufficient_cut_hostiles=hostiles,
             whole_mixed_family_closed=False,
             stronger_lower_bound='all signed combinations of selected star boundary cycles, not only7positive sums',
             actual_original_C4_added=0)
    (OUT/'mixed-multistar-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('new mixed multi-star',len(rows),'exact global certificates; insufficient-cut hostiles',len(hostiles),flush=True)


if __name__=='__main__':main()
