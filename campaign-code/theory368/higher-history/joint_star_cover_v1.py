"""Exact finite joint native-cut covers below the retained dense incumbents.

All possible strict star-period choices are enumerated; each rejected choice
has an actual closed integral native subset cycle. A survivor is a residual,
not a feasible cochain assertion.
"""
import sys,json,math,itertools
from pathlib import Path
from fractions import Fraction as Q
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as N,theory349_integral as P,theory359_work2 as W
def main():
    stars=[W.star(v)for v in range(81)];adj={v:set()for v in range(81)}
    weights={}
    for a,b in itertools.combinations(range(81),2):
        c=N.add((stars[a],1),(stars[b],1));w=sum(abs(x)for x in c.values())
        if w<16:adj[a].add(b);adj[b].add(a)
    # All connected subsets through size4, including every triangle.
    subsets={(v,)for v in range(81)}
    frontier=set(subsets)
    for size in range(2,5):
        fresh=set()
        for S in frontier:
            for v in set.union(*(adj[x]for x in S))-set(S):fresh.add(tuple(sorted(S+(v,))))
        subsets|=fresh;frontier=fresh
    for S in sorted(subsets):
        c=N.add(*[(stars[v],1)for v in S]);assert not N.boundary(3,c)
        weights[S]=sum(abs(x)for x in c.values())
    rows=[]
    for old in json.loads((ROOT/'campaign-code/theory367/higher-history/global84-window-receipt-v1.json').read_text())['rows']:
        f={int(a):Q(b)for a,b in old['base']};r=Q(old['exact_upper']);p=[N.evaluate(f,c)for c in stars]
        assert sum(p)==0
        choices=[]
        for value in p:
            choices.append([value+k for k in range(math.floor(-8*r-value)-1,math.ceil(8*r-value)+2)if abs(value+k)<8*r])
        assert all(1<=len(c)<=2 for c in choices)
        variables=[v for v,o in enumerate(choices)if len(o)==2];ix={v:i for i,v in enumerate(variables)}
        low=[o[0]for o in choices];need=-sum(low)
        assert need.denominator==1
        # Two permitted residues differ by1. Conservation fixes cardinality.
        need=int(need);clauses={}
        for S,w in weights.items():
            var=[v for v in S if v in ix]
            mask=sum(1<<ix[v]for v in var)
            initial=sum(low[v]for v in S)
            for bits in itertools.product([0,1],repeat=len(var)):
                value=initial+sum(bits)
                if abs(value)>=r*w:
                    pattern=sum(bit<<ix[v]for bit,v in zip(bits,var))
                    clauses.setdefault((mask,pattern),dict(subset=S,l1=w,period=str(value),strict_threshold=str(r*w)))
        ordered=sorted(clauses.items(),key=lambda x:(x[0][0].bit_count(),x[0]))
        rejects={};survivors=[];total=0
        for chosen in itertools.combinations(range(len(variables)),need):
            total+=1;assignment=sum(1<<v for v in chosen)
            for (mask,pattern),witness in ordered:
                if assignment&mask==pattern:
                    rejects[str(assignment)]=dict(mask=mask,pattern=pattern,witness=witness);break
            else:survivors.append(assignment)
        proved=not survivors
        row=dict(fixture=old['fixture'],candidate_radius=str(r),strict_star_choices=[[str(v)for v in o]for o in choices],ambiguous_vertices=variables,conservation_high_choice_count=need,complete_conservation_assignments=total,exact_forbidden_clause_count=len(clauses),rejected_assignments=len(rejects),surviving_assignments=survivors,global_optimum_proved=proved,proof='Every g belowr has strict allowed star periods. Their sum is0, hence one enumerated cardinality assignment. Every rejected assignment violates the l1bound on its exported literal closed native subsetcycle. Complete rejection therefore proves no g belowr.',rejection_cover=rejects,scope='All84 modular corrections satisfy these starconditions; survivors still require remaining coordinate periods/full cochain feasibility.')
        rows.append(row);print('joint',old['fixture'],'variables',len(variables),'assignments',total,'rejected',len(rejects),'survive',len(survivors),'exactoptimum',proved,flush=True)
    result=dict(schema='Theory368Dense84JointNativeCutCover-v1',automatic_promotions=0,connected_subset_size_bound=4,subset_count=len(subsets),rows=rows,complete_strict_star_assignment_enumeration=True,solver_calls=0,numerical_authority=False,broad_arbitrary_radius_family_closed=False)
    (OUT/'joint-star-cover-receipt-v1.json').open('x').write(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
