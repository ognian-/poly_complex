"""Fresh exact tensor reconstruction of the changed all-positive signed-power input.

Bounded check only: grid3, dimensions0..3, all16 sign characters, m,n1..3.
No Source, atlas mutation, native executor, Smith calculation, or prior replay.
"""
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from itertools import product,combinations
import json
import runpy
import time

OWN=Path(__file__).resolve().parent
C=runpy.run_path(str(OWN/'current-watch-draft-common-v2.py'))
require=C['require']
vertices=list(product(range(3),repeat=4))
cells=[[(v,a) for a in combinations(range(4),d) for v in vertices] for d in range(4)]
characters=list(product((-1,1),repeat=4))

def clean(v):
    return {k:c for k,c in v.items() if c}

@lru_cache(None)
def one_dim(chi,m,v,edge):
    #Reconstruct each literal circle map by walking its oriented unit edges.
    #Both vertices and edges keep the actual deck crossings.
    ans=defaultdict(int)
    if edge:
        for coordinate in range(m*v,m*v+m):
            sheet,position=divmod(coordinate,3)
            ans[position]+=chi**sheet
    else:
        sheet,position=divmod(m*v,3)
        ans[position]+=chi**sheet
    return tuple(sorted(clean(ans).items()))

@lru_cache(None)
def power(chi,m,cell):
    v,a=cell
    axes=[one_dim(chi[i],m,v[i],i in a) for i in range(4)]
    out=defaultdict(int)
    for terms in product(*axes):
        target=tuple(term[0] for term in terms)
        coefficient=1
        for term in terms:coefficient*=term[1]
        out[(target,a)]+=coefficient
    return tuple(sorted(clean(out).items()))

@lru_cache(None)
def boundary(chi,cell):
    v,a=cell
    out=defaultdict(int)
    for number,i in enumerate(a):
        face=a[:number]+a[number+1:]
        endpoint=list(v);endpoint[i]=(v[i]+1)%3
        endpoint_coefficient=chi[i] if v[i]==2 else 1
        sign=(-1)**number
        out[(tuple(endpoint),face)]+=sign*endpoint_coefficient
        out[(v,face)]-=sign
    return tuple(sorted(clean(out).items()))

def apply(vector,operator):
    out=defaultdict(int)
    for cell,coefficient in vector:
        for target,multiplier in operator(cell):out[target]+=coefficient*multiplier
    return clean(out)

def character_power(chi,m):return tuple(x**m for x in chi)

started=time.perf_counter();chain=composition=0
per_character=[]
for chi in characters:
    char_chain=char_composition=0
    for m in range(1,4):
        source=character_power(chi,m)
        for d in range(1,4):
            for cell in cells[d]:
                left=apply(power(chi,m,cell),lambda c:boundary(chi,c))
                right=apply(boundary(source,cell),lambda c:power(chi,m,c))
                require(left==right,'Changed-power chain equation failed')
                chain+=1;char_chain+=1
        for cell in cells[0]:
            require(dict(power(chi,1,cell))=={cell:1},'F1 vertex identity failed')
        for n in range(1,4):
            for d in range(4):
                for cell in cells[d]:
                    composed=apply(power(character_power(chi,m),n,cell),lambda c:power(chi,m,c))
                    require(composed==dict(power(chi,m*n,cell)),'Changed-power typed strict composition failed')
                    composition+=1;char_composition+=1
    per_character.append(dict(character=list(chi),chain_equations=char_chain,composition_equations=char_composition))
#Two genuinely hostile coefficient failures, with explicit nonzero defects.
chi=(-1,1,1,1);cell=((2,0,0,0),(0,))
correct=apply(power(chi,2,cell),lambda c:boundary(chi,c))
wrong=apply(boundary(chi,cell),lambda c:power(chi,2,c))
defect=clean({key:correct.get(key,0)-wrong.get(key,0) for key in set(correct)|set(wrong)})
require(defect=={((0,0,0,0),()):2},'Expected unchanged-character hostile did not fire')
#Inactive deck coefficient is already essential on degree-zero cells and is
#retained on positive-dimensional cells whose signed axis is inactive.
v=(2,0,0,0)
require(dict(power(chi,2,(v,())))=={((1,0,0,0),()):-1},'Inactive vertex deck carry lost')
require(all(c==-1 for _,c in power(chi,2,(v,(1,)))),'Inactive-axis carry lost on transverse edge')
#For m3, every basis column in each active-axis block is a sign times one
#nonzero column. Distinct active-axis blocks have disjoint supports.
for chi in characters:
    for d in range(4):
        for axes in combinations(range(4),d):
            reference=dict(power(chi,3,((0,0,0,0),axes)))
            require(reference,'m3 reference unexpectedly zero')
            for v in vertices:
                sign=1
                for i in range(4):sign*=chi[i]**v[i]
                require(dict(power(chi,3,(v,axes)))=={k:sign*c for k,c in reference.items()},'m3 cellular rank-collapse pattern failed')
report=dict(schema='Theory368FreshSignedPowerReviewFiniteCheck-v1',status='PASS',automatic_promotions=0,
    root_proof=C['pin'](OWN/'root-signed-power-all-positive-proof-v1.md'),prospective_goal=C['pin'](OWN/'root-supplement-expected-goals-v1.json'),
    reconstruction='Tensor product of literal one-dimensional vertex and oriented edge walks; source characters chi^m and target characters chi; independent active-axis boundary.',
    grid=3,ambient_axes=4,dimension_bound=3,cell_counts=list(map(len,cells)),total_cells=sum(map(len,cells)),
    target_characters=len(characters),powers=[1,2,3],composition_m_n=[1,2,3],direct_composition_products=[1,2,3,4,6,9],
    actual_chain_equations=chain,actual_composition_equations=composition,per_character=per_character,
    wrong_same_character_even_power_defect=dict(source_cell=repr(cell),target_vertex=[0,0,0,0],coefficient=2),
    inactive_axis_vertex_coefficient=-1,inactive_axis_transverse_edge_coefficients=[-1,-1],
    m3_cellular_ranks_over_Q=[1,4,6,4],m3_rank_claim_scope='Cellular matrices only; not induced homology ranks or a Smith normal form.',
    cochain_scope='Transpose reverses the proved chain arrows; sign characters are self-dual. No internal unital DGCA on a nontrivial character summand.',
    elapsed_seconds=time.perf_counter()-started,bounded_checks_are_not_all_positive_execution=True,
    Source_imports=0,Source_calls=0,native_checker_calls=0,native_constructor_calls=0,global_or_atlas_writes=0,
    code=C['pin'](__file__))
p=C['write']('current-watch-draft-signed-power-finite-check-v1.json',report)
print(dict(status='PASS',receipt=p,chain_equations=chain,composition_equations=composition,elapsed_seconds=report['elapsed_seconds']),flush=True)
