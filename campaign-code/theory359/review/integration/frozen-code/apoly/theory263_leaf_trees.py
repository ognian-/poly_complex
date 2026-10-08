"""Leaf-constrained graphic basis polynomial via factorization and independent trees."""
from fractions import Fraction as Q
from itertools import product
from theory258_constructors import require, GuardError

def determinant(a):
    m=[r[:] for r in a];out=Q(1);n=len(m)
    for i in range(n):
        pivot=next((j for j in range(i,n) if m[j][i]),None)
        if pivot is None:return Q(0)
        if pivot!=i:m[i],m[pivot]=m[pivot],m[i];out=-out
        p=m[i][i];out*=p
        for j in range(i+1,n):
            q=m[j][i]/p
            for k in range(i+1,n):m[j][k]-=q*m[i][k]
    return out

def trees(n):
    require(2<=n<=7,'independent enumeration restricted to2..7 vertices')
    for seq in product(range(n),repeat=n-2):
        deg=[1]*n
        for v in seq:deg[v]+=1
        edges=[]
        for v in seq:
            u=next(i for i,d in enumerate(deg) if d==1)
            edges.append(tuple(sorted((u,v))));deg[u]-=1;deg[v]-=1
        u,v=[i for i,d in enumerate(deg) if d==1];edges.append(tuple(sorted((u,v))))
        yield tuple(edges)

def weighted(n,S,weights):
    require(type(n)is int and 2<=n<=64,'bounded symbolic vertex count')
    require(type(S)is list and all(type(v)is int and 0<=v<n for v in S) and len(set(S))==len(S)<n,'proper distinct leaf set')
    require(type(weights)is list and len(weights)==n and all(type(r)is list and len(r)==n for r in weights),'square edge weights')
    require(all(type(x)in(int,str) for r in weights for x in r),'exact rational weights')
    try:w=[[Q(x) for x in row] for row in weights]
    except (ValueError,ZeroDivisionError):raise GuardError('invalid exact weight')
    require(all(w[i][j]==w[j][i] for i in range(n) for j in range(n)),'undirected weights')
    U=[i for i in range(n) if i not in S];k=len(U)
    lap=[[sum(w[u][v] for v in U if v!=u) if u==v else -w[u][v] for v in U] for u in U]
    core=determinant([r[:-1] for r in lap[:-1]])
    attachments=[sum(w[s][u] for u in U) for s in S]
    answer=core
    for a in attachments:answer*=a
    exact=None;count=None
    if n<=7:
        exact=Q(0);count=0
        for edges in trees(n):
            deg=[0]*n
            for a,b in edges:deg[a]+=1;deg[b]+=1
            if any(deg[s]!=1 for s in S):continue
            term=Q(1)
            for a,b in edges:term*=w[a][b]
            exact+=term;count+=1
        require(exact==answer,'independent Prufer/matrix-tree factorization disagreement')
        require(count==k**(n-2),'uniform leaf count')
    return {'vertex_count':n,'leaf_set':S,'core_vertices':U,'core_tree_value':str(core),
      'attachment_sums':[str(x) for x in attachments],'factorized_value':str(answer),
      'independent_enumeration_value':None if exact is None else str(exact),
      'enumerated_basis_count':count,'uniform_basis_count':k**(n-2),
      'matroid_blocks':[{'type':'graphic-complete','vertices':U,'rank':k-1}]+
        [{'type':'rank-one-attachment','leaf':s,'choices':k} for s in S],
      'automatic_promotions':0,'scope':'leaf-constrained tree basis polynomial; not signed Plucker coefficients or arbitrary hypergraph circuits'}

def construct(p):
    require(type(p)is dict and set(p)=={'n','leaves','weights'},'exact leaf-tree input')
    return weighted(p['n'],p['leaves'],p['weights'])

def fixture():
    return {'n':5,'leaves':[0,1],'weights':[[0 if i==j else (i+1)*(j+1) for j in range(5)] for i in range(5)]}

if __name__=='__main__':
    from theory257_adjudication import ROOT,install,json_data,file_sha
    install('theory263-leaf-trees.json',json_data({'schema':'Theory263LeafTrees-v1','example':construct(fixture()),
      'pins':{p:file_sha(ROOT/p) for p in ('apoly/theory263_leaf_trees.py','theory263-leaf-trees.md')},'automatic_promotions':0}))
