"""Post-freeze finite corpus witnesses; not an infinity-category proof or search tuning."""
from itertools import product
from theory257_adjudication import ROOT,file_sha,install,json_data

def closure(n,arrows):
    r=[[i==j for j in range(n)] for i in range(n)]
    for i,j in arrows:r[i][j]=True
    for k in range(n):
        for i in range(n):
            for j in range(n):r[i][j]=r[i][j] or (r[i][k] and r[k][j])
    return r

def cut(order,A,B):
    n=len(order)
    assert set(A).isdisjoint(B) and set(A)|set(B)==set(range(n))
    ideal=all(not order[b][a] for a in A for b in B)
    minima={a:[b for b in B if order[a][b] and not any(c!=b and order[a][c] and order[c][b] for c in B)] for a in A}
    separation=all(not any(order[m][b] and order[k][b] for b in B)
      and not any(order[b][m] and order[b][k] for b in B)
      for a in A for m in minima[a] for k in minima[a] if m!=k)
    compatibility=all(any(order[m][mp] for mp in minima[ap])
      for a in A for ap in A if order[a][ap] for m in minima[a])
    if not(ideal and separation and compatibility):return {'admissible':False,'guards':[ideal,separation,compatibility],'minima':minima}
    negative=[[order[i][j] if (i in A)==(j in A) else
      (any(order[i][m] for m in minima[j]) if i in B and j in A else False)
      for j in range(n)] for i in range(n)]
    assert all(not(negative[i][j] and negative[j][k]) or negative[i][k] for i,j,k in product(range(n),repeat=3))
    recovered={a:[b for b in B if negative[b][a] and not any(c!=b and negative[c][a] and order[b][c] for c in B)] for a in A}
    assert recovered==minima
    original=[[order[i][j] if (i in A)==(j in A) else
      (any(order[m][j] for m in recovered[i]) if i in A and j in B else False)
      for j in range(n)] for i in range(n)]
    assert original==order
    bijections={f'{a}->{ap}':[[m,next(mp for mp in minima[ap] if order[m][mp])] for m in minima[a]]
      for a in A for ap in A if order[a][ap]}
    return {'admissible':True,'guards':[True]*3,'minima':minima,'negative_order':negative,
      'reconstructed_order':original,'compatible_bijections':bijections}

def build():
    arrows=[(0,1),(2,3),(4,5),(0,2),(0,4),(1,3),(1,5)]
    good=cut(closure(6,arrows),[0,1],[2,3,4,5]);assert good['admissible']
    separation=cut(closure(7,arrows+[(3,6),(5,6)]),[0,1],[2,3,4,5,6]);assert not separation['guards'][1]
    compatibility=cut(closure(5,[(0,1),(3,4),(0,2),(0,3),(1,4)]),[0,1],[2,3,4]);assert compatibility['guards']==[True,True,False]
    counts=[]
    for size in range(5):
        # u:{a}->{b,c}, u(a)=b; a square to id_S is determined by f1.
        pairs=[(f0,f1) for f0 in product(range(size),repeat=1) for f1 in product(range(size),repeat=2) if f0[0]==f1[0]]
        assert len(pairs)==size**2
        counts.append({'target_cardinality':size,'arrow_morphisms':len(pairs),'Hom_from_X1':size**2,'Hom_from_X0':size})
    paths=['../poly-assist/sources/arxiv/2609.10110v1/source/teorema_principale_e_conseguenze.tex',
      '../poly-assist/sources/arxiv/2609.10110v1/source/Raccolta_teoremi_UDE.tex',
      '../poly-assist/sources/arxiv/2608.06551v1/source/On_Cofiltered_Limits_of_Infinity-Categories_and_Adjunctions.tex']
    install('adjudication/theory259/corpus-pilots-v1.json',json_data({
      'schema':'Theory259CorpusFinitePilots-v1','sources':{p:file_sha(ROOT/p) for p in paths},
      'code_sha256':file_sha(ROOT/'apoly/theory259_corpus_pilot.py'),
      'admissible_cut':good,'separation_hostile':separation,'compatibility_hostile':compatibility,
      'arrow_reflector_Hom_counts':counts,'automatic_promotions':0,
      'source_scoped_only':['universal derived equivalence','infinity-categorical oplax reflector'],
      'benchmark_gates_discharged':[],'search_implementation_modified':False}))
    print('three cut cases and five arrow Hom comparisons passed')

if __name__=='__main__':build()
