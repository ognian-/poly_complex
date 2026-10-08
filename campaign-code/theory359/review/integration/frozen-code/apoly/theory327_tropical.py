"""Exact native endpoint synthesis and marked theta-isogeny client.

No floating offsets, implicit algebraic lifting, or automatic promotion.
The exhaustive compiler theorem and analytic theta estimates are written
arguments; this module executes finite rational certificates only.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from theory326_tropical import MomentModule, wedge, rank, qa, qadd, qmul, qneg, qinv

def point(h,m,entries):
    return tuple(Q(entries.get((i,j),0)) for i in range(h) for j in range(m))

def matrix_rank(x,h,m):
    return rank([x[i*m:(i+1)*m] for i in range(h)])

def direction(x,h,m):
    """Return x=s tensor u only when x has exact rational tensor rank one."""
    rows=[x[i*m:(i+1)*m] for i in range(h)]
    if matrix_rank(x,h,m)!=1:return None
    row=next(r for r in rows if any(r)); j=next(j for j,c in enumerate(row) if c)
    u=tuple(c/row[j] for c in row); s=tuple(r[j] for r in rows)
    assert tuple(s[i]*u[j] for i in range(h) for j in range(m))==x
    return s,u

def sparse_add(a,b,c=Q(1)):
    out=dict(a)
    for k,v in b.items():
        out[k]=out.get(k,Q(0))+c*v
        if not out[k]:del out[k]
    return out

def solve_columns(cols,rhs):
    """Sparse exact Gaussian elimination; returned vector is checked afresh."""
    basis={}
    for n,col in enumerate(cols):
        v=dict(col); w={n:Q(1)}
        while v:
            k=min(v)
            if k not in basis:
                c=v[k];basis[k]=({i:a/c for i,a in v.items()},{i:a/c for i,a in w.items()});break
            b,z=basis[k]; c=v[k];v=sparse_add(v,b,-c);w=sparse_add(w,z,-c)
    v=dict(rhs);answer={}
    while v:
        k=min(v)
        if k not in basis:return None
        b,z=basis[k]; c=v[k];v=sparse_add(v,b,-c);answer=sparse_add(answer,z,c)
    actual={}
    for n,c in answer.items():actual=sparse_add(actual,cols[n],c)
    assert actual==rhs
    return answer

def synthesize(chain,h,m,p,vertices=None):
    M=MomentModule(m,p,h)
    moments=M.moments([({(i,j):x[i*m+j] for i in range(h) for j in range(m) if x[i*m+j]},
                        {((),b):c for b,c in beta.items()}) for x,beta in chain])
    if moments:return {'status':'moment-obstructed','moments':moments,'native_filling':False}
    if vertices is None:
        axes=[sorted({x[k] for x,_ in chain}) for k in range(h*m)]
        if __import__('math').prod(map(len,axes))>128:raise ValueError('explicit finite vertex cap128')
        vertices=sorted(set(product(*axes)))
    else:vertices=sorted(set(vertices))
    if any(x not in vertices for x,_ in chain):raise ValueError('endpoint not in candidate pool')
    rhs={}
    for x,beta in chain:rhs=sparse_add(rhs,{(x,b):c for b,c in beta.items()})
    columns=[];segments=[]
    for a,b in combinations(vertices,2):
        x=tuple(y-z for y,z in zip(b,a));d=direction(x,h,m)
        if d is None:continue
        s,u=d
        for eta in combinations(range(m),p-1):
            beta={}
            for j,c in enumerate(u):
                sign,ij=wedge((j,),eta)
                if c*sign:beta[ij]=c*sign
            if not beta:continue
            col={(b,k):c for k,c in beta.items()}
            col=sparse_add(col,{(a,k):c for k,c in beta.items()},-1)
            columns.append(col);segments.append((a,b,s,u,beta))
    answer=solve_columns(columns,rhs)
    if answer is None:return {'status':'bounded-pool-miss','native_filling':False,
      'candidate_vertices':len(vertices),'candidate_columns':len(columns),'universal_nonfillability':False}
    certificate=[]
    for n,c in answer.items():
        a,b,s,u,beta=segments[n]
        coefficient={k:c*v for k,v in beta.items()}
        assert direction(tuple(y-z for y,z in zip(b,a)),h,m)
        assert not M.moments([({(i,j):a[i*m+j] for i in range(h) for j in range(m) if a[i*m+j]},
                              {((),k):-v for k,v in coefficient.items()}),
                             ({(i,j):b[i*m+j] for i in range(h) for j in range(m) if b[i*m+j]},
                              {((),k):v for k,v in coefficient.items()})])
        certificate.append({'start':[str(v) for v in a],'end':[str(v) for v in b],
          'offset_length':[str(v) for v in s],'rational_direction':[str(v) for v in u],
          'coefficient':[{'wedge':list(k),'value':str(v)} for k,v in sorted(coefficient.items())]})
    return {'status':'native-certificate','native_filling':True,'boundary_checked':True,
      'candidate_vertices':len(vertices),'candidate_columns':len(columns),'segments':certificate,
      'complete_moments_zero':True,'coefficient':'Q','offset_basis':['1','sqrt(2)','sqrt(3)'][:h]}

def filling_pilot():
    h,m,p=3,4,2;zero=point(h,m,{})
    x=point(h,m,{(0,0):1,(1,1):1});y=point(h,m,{(2,2):1,(0,3):Q(1,2)})
    first=synthesize([(x,{(0,1):Q(1)}),(zero,{(0,1):Q(-1)})],h,m,p)
    combined=synthesize([(x,{(0,1):Q(1)}),(y,{(2,3):Q(1)}),
                         (zero,{(0,1):Q(-1),(2,3):Q(-1)})],h,m,p)
    assert matrix_rank(x,h,m)==2 and len(first['segments'])==2
    assert combined['native_filling']
    # Completeness says enlarge the pool, not that this endpoints-only pool suffices.
    miss=synthesize([(x,{(0,1):Q(1)}),(zero,{(0,1):Q(-1)})],h,m,p,[zero,x])
    assert miss['status']=='bounded-pool-miss'
    z=point(h,m,{(0,0):1});w=point(h,m,{(1,1):1});zw=tuple(a+b for a,b in zip(z,w))
    hostile=synthesize([(zw,{(2,3):Q(1)}),(z,{(2,3):Q(-1)}),
                        (w,{(2,3):Q(-1)}),(zero,{(2,3):Q(1)})],h,m,p)
    assert hostile['moments']=={((0,1),(0,1,2,3)):Q(1)}
    return {'first':first,'combined':combined,'endpoint_tensor_rank':2,'minimal_first_segments':2,
      'endpoint_only_pool':miss,'higher_moment_hostile':{'zeroth':0,'first':0,'second':1},
      'module_grades':[6,12,3],'enumerative_termination':'proved for exact finite Q-offset input; no efficiency claim'}

def qscale(x,c):return qmul(x,qa(c))
def matmul(A,B):
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))),Q(0)) for j in range(len(B[0]))] for i in range(len(A))]
def qmatvec(A,x):
    return [qadd(qscale(x[0],A[i][0]),qscale(x[1],A[i][1])) for i in range(2)]
def qserialize(A):return [[[str(c) for c in x] for x in row] for row in A]

def isogeny_pilot():
    M=[[1,2],[2,1]];Adj=[[1,-2],[-2,1]];Inv=[[Q(v,-3) for v in row] for row in Adj]
    Pi=[[qa(2),qa(0,1)],[qa(0,1),qa(2)]];B=[qa(0,-1),qa(0,-1)]
    S=matmul(M,M); marked=matmul(Adj,Adj)
    assert S==[[5,4],[4,5]] and marked==[[5,-4],[-4,5]]
    A=[qmatvec(Inv,[qscale(Pi[0][0],j),qscale(Pi[1][0],j)]) for j in range(3)]
    Bs=[[qadd(A[j][i],qmatvec(Inv,B)[i]) for i in range(2)] for j in range(3)]
    original=[([-1,-1],qa(0,1),[0,0]),([1,0],qa(2,-1),[1,0]),([0,1],qa(2,-1),[0,1])]
    edges=[];flux=[[qa(0) for _ in range(2)] for _ in range(2)]
    for j in range(3):
        for u,l,k in original:
            jp=(j+sum(k))%3
            residual=[j+k[0]-jp,k[1]]
            ww=[sum(Inv[i][r]*residual[r] for r in range(2)) for i in range(2)]
            assert all(w.denominator==1 for w in ww)
            v=[-sum(Adj[i][r]*u[r] for r in range(2)) for i in range(2)]
            assert gcd(abs(v[0]),abs(v[1]))==1
            ll=qscale(l,Q(1,3));dis=[qscale(ll,c) for c in v]
            target=[qadd(Bs[jp][i],qadd(qscale(Pi[i][0],ww[0]),qscale(Pi[i][1],ww[1]))) for i in range(2)]
            assert dis==[qadd(target[i],qneg(A[j][i])) for i in range(2)]
            for i in range(2):
                for r in range(2):flux[i][r]=qadd(flux[i][r],qscale(dis[i],v[r]))
            edges.append({'from':'A'+str(j),'to':'B'+str(jp),'primitive_tangent':v,
              'length':[str(c) for c in ll],'endpoint_period':[int(w) for w in ww]})
    for j in range(3):
        assert [sum(e['primitive_tangent'][i] for e in edges if e['from']=='A'+str(j)) for i in range(2)]==[0,0]
        assert [sum(e['primitive_tangent'][i] for e in edges if e['to']=='B'+str(j)) for i in range(2)]==[0,0]
    inversePi=[[qa(1),qa(0,Q(-1,2))],[qa(0,Q(-1,2)),qa(1)]]
    actual=[[qa(0) for _ in range(2)] for _ in range(2)]
    for i in range(2):
        for j in range(2):
            for k in range(2):actual[i][j]=qadd(actual[i][j],qmul(inversePi[i][k],flux[k][j]))
    assert actual==[[qa(x) for x in row] for row in marked]
    # Exact Newton polygon counts, independently of analytic convergence.
    triangle=[(0,0),(1,2),(2,1)]
    interior=[(x,y) for x in range(3) for y in range(3)
      if all((triangle[(i+1)%3][0]-triangle[i][0])*(y-triangle[i][1])-
             (triangle[(i+1)%3][1]-triangle[i][1])*(x-triangle[i][0])<0 for i in range(3))]
    assert interior==[(1,1)]
    S=[[int(v) for v in row] for row in S];marked=[[int(v) for v in row] for row in marked]
    return {'period_matrix':[['2','sqrt(2)'],['sqrt(2)','2']], 'isogeny_matrix':M,
      'complex_cover_degree':9,'tropical_cover_degree':3,'Chern_matrix':S,'marked_cycle':marked,
      'full_marked_check':True,'vertices':6,'edges':edges,'graph_betti1':4,
      'Newton_triangle':triangle,'Newton_interior_points':interior,'vertex_genera':[1]*6,
      'arithmetic_genus':10,'genus_fold_residual':6,
      'algebraic_divisor':'theta(i*s*Pi, M*z); actual divisor on each projective complex fiber',
      'analytic_ray_not_algebraic_Puiseux_model':True,'universal_Hodge':False}

def receive_packet(p):
    if not isinstance(p,dict) or set(p)!={'mode'} or type(p['mode']) is not str:raise ValueError('strict literal mode only')
    modes={'segment-synthesis':filling_pilot,'theta-isogeny':isogeny_pilot}
    if p['mode'] not in modes:raise ValueError('unknown native tropical mode')
    return {'status':'constructed-analysis','automatic_promotions':0,**modes[p['mode']]()}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory327-tropical-evidence.json',json_data({m:receive_packet({'mode':m}) for m in ['segment-synthesis','theta-isogeny']}))
