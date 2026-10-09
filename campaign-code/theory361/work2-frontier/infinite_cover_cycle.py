"""Explicit disjoint-cycle producer for the actual infinite graph cover."""
from pathlib import Path
from collections import defaultdict
import json
from heisenberg_probe import E,X,Y,Z,mul,inv
OUT=Path(__file__).resolve().parent
def main():
    # [x,[x,y]]: exactF2 word, not a commutatorchain assumednonzero.
    relator=[1,1,2,-1,-2,-1,2,1,-2,-1]
    vertex=E;chain=defaultdict(int);walk=[vertex]
    for a in relator:
        edge=X if abs(a)==1 else Y
        if a>0:key=(vertex,a);vertex=mul(vertex,edge);chain[key]+=1
        else:vertex=mul(vertex,inv(edge));key=(vertex,-a);chain[key]-=1
        walk.append(vertex)
    chain={k:v for k,v in chain.items() if v}
    if vertex!=E or not chain:raise ArithmeticError('actual nonzero centralrelator graphcycle')
    boundary=defaultdict(int)
    for (g,a),v in chain.items():boundary[g]-=v;boundary[mul(g,X if a==1 else Y)]+=v
    if any(boundary.values()):raise ArithmeticError('literal Cayleygraphcycleboundary')
    height=[g[2] for g,a in chain];step=max(height)-min(height)+1
    translated=[]
    for i in range(5):
        z=(0,0,i*step);support={(mul(z,g),a) for g,a in chain};translated.append(support)
    for i in range(5):
        for j in range(i):
            if translated[i]&translated[j]:raise ArithmeticError('disjointnativecover cycles')
    r=dict(schema='Theory361InfiniteHeisenbergCoverCycle-v1',automatic_promotions=0,source='two-generatorrose subcomparison of actualWork2 regularcover after retainedtreecollapse',relator_word=relator,walk=[list(g) for g in walk],cycle=[dict(vertex=list(g),generator=a,coefficient=v) for (g,a),v in chain.items()],cycle_l1=sum(abs(v) for v in chain.values()),central_translation_step=step,disjoint_five_support_check=True,all_degree_independence_proof='leftz^(i*step) shifts everyc coordinate byistep; allsupports disjoint for everyintegeri; eachnonzero graphcycle has no2boundaries and suppliesindependentH1class',kernel_rank='countably infinite',explicit_full_Schreier_basis_supplied=False)
    (OUT/'infinite-heisenberg-cover-cycle.json').write_text(json.dumps(r,indent=2)+'\n');print('infinitecover explicitcycle l1',r['cycle_l1'],'heightstep',step)
if __name__=='__main__':main()
