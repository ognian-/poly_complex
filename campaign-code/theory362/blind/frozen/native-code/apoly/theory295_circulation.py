"""Lossless finite rational split-chain envelope with integral lattice data."""
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form
from theory294_circulation import polygon

def rational_matrix(m):
    m=s.ImmutableMatrix(m)
    if m.atoms(s.Float) or any(x.is_Rational is not True for x in m):raise ValueError('exact rational entries')
    return m

def envelope(differentials,metrics,splittings,visible,native_histories):
    G=list(map(rational_matrix,metrics));S=list(map(rational_matrix,splittings))
    D=list(map(rational_matrix,differentials))
    if not(len(G)==len(S)==len(visible)==len(D)+1):raise ValueError('graded shape')
    for g,c,n in zip(G,S,visible):
        if g.rows!=g.cols or g!=g.T or g.is_positive_definite is not True:raise ValueError('positive metric')
        if c.shape!=g.shape or c.det()==0:raise ValueError('invertible split basis')
        if type(n)is not int or not 0<=n<=g.rows:raise ValueError('visible rank')
    for k,d in enumerate(D):
        if d.shape!=(G[k].rows,G[k+1].rows):raise ValueError('boundary shape')
        if any(x.q!=1 for x in d):raise ValueError('integral native basis required')
        if k and D[k-1]*d!=s.zeros(G[k-1].rows,G[k+1].rows):raise ValueError('boundary squared')
    return {'D':[S[k].inv()*d*S[k+1] for k,d in enumerate(D)],
      'G':[c.T*g*c for c,g in zip(S,G)],'lattice':[c.inv() for c in S],
      'visible':visible,'native_histories':native_histories,
      'scope':'finite exact split chain; histories supplied, not certified by matrices',
      'automatic_promotions':0}

def reconstruct(packet):
    S=[a.inv() for a in packet['lattice']]
    return ([S[k]*d*S[k+1].inv() for k,d in enumerate(packet['D'])],
      [a.inv().T*g*a.inv() for a,g in zip(S,packet['G'])])

def integral_fill(d,b):
    d,b=rational_matrix(d),rational_matrix(b)
    if any(x.q!=1 for x in list(d)+list(b)) or b.cols!=1 or b.rows!=d.rows:raise ValueError('integral boundary')
    return hermite_normal_form(d)==hermite_normal_form(d.row_join(b))

def schur(L,k):
    L=rational_matrix(L)
    if L!=L.T or not 0<k<L.rows:raise ValueError('selfadjoint nontrivial split')
    z=s.Symbol('z');A=L[:k,:k];B=L[k:,:k];C=L[k:,k:]
    kernel=A-z*s.eye(k)-B.T*(C-z*s.eye(C.rows)).inv()*B
    return {'visible_resolvent':kernel.inv().applyfunc(s.factor),
      'hidden_characteristic':s.factor((C-z*s.eye(C.rows)).det()),
      'full_characteristic':s.factor((L-z*s.eye(L.rows)).det()),
      'Schur_determinant':s.factor(kernel.det()),'z':z}

def audit():
    packets=[]
    for m in (1,2):
        p=polygon(4,'native',m,m*m)
        S1=s.Matrix([[1,0,1,0],[1,0,-1,0],[0,1,0,1],[0,1,0,-1]])
        E=envelope([p['d1'],p['d2']],[s.eye(4),s.eye(4),s.Matrix([[m*m]])],
             [s.eye(4),S1,s.eye(1)],[4,2,0],{'attaching_degree':m,'authority':'native supplied CW cell'})
        D,G=reconstruct(E)
        assert D==[p['d1'],p['d2']]
        assert G==[s.eye(4),s.eye(4),s.Matrix([[m*m]])]
        assert integral_fill(p['d2'],p['boundary'])==(m==1)
        packets.append({'m':m,'L1':str(p['L1']),'integral_fill':m==1,
          'lattice':[[str(x) for x in a] for a in E['lattice']]})
    assert packets[0]['L1']==packets[1]['L1']
    a=schur(s.Matrix([[2,1,0],[1,2,0],[0,0,5]]),1)
    b=schur(s.Matrix([[2,1,0],[1,2,0],[0,0,7]]),1)
    assert a['visible_resolvent']==b['visible_resolvent']
    assert a['full_characteristic']!=b['full_characteristic']
    assert s.factor(a['hidden_characteristic']*a['Schur_determinant']-a['full_characteristic'])==0
    return {'schema':'Theory295SplitChainEnvelope-v1','polygon_receipts':packets,
      'identical_visible_memory_distinct_hidden_spectra':[5,7],
      'integral_boundary_membership_exact':True,
      'native_history_recoverable_only_if_retained':True,
      'all_finite_ranks_authority':'invertible rational basis change proof',
      'universal_native_pasting':False,'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory295-circulation.json',json_data(audit()))
