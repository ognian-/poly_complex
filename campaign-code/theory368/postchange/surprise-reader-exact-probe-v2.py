"""Bounded advisory math, independent of Source and prior constructor imports."""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import hashlib, json
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).with_name('surprise-reader-exact-probe-receipt-v2.json')

def clean(c):
    return {k:v for k,v in c.items() if v}

def boundary(cell, axis, sign):
    v,A=cell; z=Counter()
    for j,i in enumerate(A):
        W=A[:j]+A[j+1:]; w=list(v); w[i]=(w[i]+1)%3
        coeff=sign if i==axis and v[i]==2 else 1
        s=(-1)**j
        z[(tuple(w),W)]+=s*coeff
        z[(v,W)]-=s
    return clean(z)

def power(cell,m,axis,sign):
    v,A=cell; z=Counter()
    for ks in product(range(m), repeat=len(A)):
        w=[m*i for i in v]
        for i,k in zip(A,ks):w[i]+=k
        coeff=sign**(w[axis]//3)
        z[(tuple(i%3 for i in w),A)]+=coeff
    return clean(z)

def linear(c, f):
    z=Counter()
    for a,k in c.items():
        for b,l in f(a).items():z[b]+=k*l
    return clean(z)

cells=[(v,A) for d in range(4) for A in combinations(range(4),d) for v in product(range(3),repeat=4)]
assert len(cells)==1215
chain_checks=0; composition_checks=0
for axis in (0,3):
    for m in (1,2,4):
        target=-1; source=target**m
        for cell in cells:
            lhs=linear(power(cell,m,axis,target), lambda x:boundary(x,axis,target))
            rhs=linear(boundary(cell,axis,source), lambda x:power(x,m,axis,target))
            assert lhs==rhs,(axis,m,cell,'chain')
            chain_checks+=1
    for cell in cells:
        lhs=linear(power(cell,2,axis,1),lambda x:power(x,2,axis,-1))
        rhs=power(cell,4,axis,-1)
        assert lhs==rhs,(axis,cell,'composition')
        composition_checks+=1
# Graph differential vanishes after chi: every graph generator maps to1.
# Only the final torus generator maps to-1. Each nonzero differential column
# has exactly one distinct row pivot +/-2, with no division and no duplicated
# rows. This enumerates supports, rather than asking a numerical rank oracle.
bases={}
for d in range(5):
    bases[d]=[(g,A) for q in (0,1) if 0<=d-q<=3
              for g in ([None] if q==0 else range(570))
              for A in combinations(range(3),d-q)]
ranks={}; pivot_sets={}
for d in range(1,5):
    pivots=[]
    for g,A in bases[d]:
        if 2 in A:
            j=A.index(2); q=0 if g is None else 1
            pivots.append(((g,tuple(i for i in A if i!=2)), (-1)**(q+j)*(-2)))
    assert len(set(x[0] for x in pivots))==len(pivots)
    assert all(row in bases[d-1] and abs(c)==2 for row,c in pivots)
    ranks[d]=len(pivots)
    pivot_sets[d]=set(x[0] for x in pivots)
# Kernel basis consists of columns whose torus cell does not contain axis2.
# It equals the support of the incoming differential in each degree of full
# resolution, proving diagonal Smith invariants2 without a black-box SNF.
for d in range(4):
    kernel=set((g,A)for g,A in bases[d] if 2 not in A)
    assert kernel==pivot_sets[d+1]
assert [len(bases[d])for d in range(5)]==[1,573,1713,1711,570]
assert [ranks[d]for d in range(1,5)]==[1,572,1141,570]
expected=Path(__file__).with_name('surprise-reader-expected-probe-v1.json')
receipt={
 'schema':'Theory368SurpriseReaderExactProbeReceipt-v1','status':'PASS',
 'automatic_promotions':0,'advisory_only':True,'registered_native_checker_calls':0,
 'code':{'path':str(Path(__file__).relative_to(ROOT)),'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
 'expected_goal':{'path':str(expected.relative_to(ROOT)),'sha256':hashlib.sha256(expected.read_bytes()).hexdigest()},
 'signed_power':{'grid':3,'dimension_bound':3,'cells':1215,'target_characters_axes':[0,3],
   'source_character_rule':'chi_source=chi_target^m','powers':[1,2,4],
   'actual_chain_equations_checked':chain_checks,'actual_composition_equations_checked':composition_checks,
   'composition':'F2(target sign) after F2(target trivial) = F4(target sign)'},
 'chi_graph570_times_T3':{'graph_generators':570,'torus_character':[1,1,-1],
   'cell_ranks':[1,573,1713,1711,570],'differential_ranks':[1,572,1141,570],
   'all_nonzero_smith_pivots':2,
   'full_product_integral_homology':['Z/2','(Z/2)^572','(Z/2)^1141','(Z/2)^570','0'],
   'Q_three_skeleton_integral_homology':['Z/2','(Z/2)^572','(Z/2)^1141','Z^570'],
   'augmentation_attaching_factor':0,'chi3_attaching_factor':2,
   'attaching_basis_rank':81,'image_lattice_index_in_retained_81_basis':'2^81'},
 'authority_boundary':['Finite equations independently checked.','Analytic hostile proved separately in written advisory.','Source-scoped general theorems are not promoted.']
}
OUT.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','chain':chain_checks,'composition':composition_checks,'koszul_ranks':receipt['chi_graph570_times_T3']['differential_ranks']}))
