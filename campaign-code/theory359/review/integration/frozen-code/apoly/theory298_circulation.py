"""Addressed overlapping triangle fillers and matrix-valued Schur response."""
import sympy as s
from theory297_rdic import serialize

EDGES=[(0,1),(0,2),(1,2),(1,3),(2,3)]
FACES=[(0,1,2),(1,2,3)]

def boundaries():
    d1=s.zeros(4,5);d2=s.zeros(5,2)
    for j,(a,b) in enumerate(EDGES):d1[a,j]=-1;d1[b,j]=1
    for j,(a,b,c) in enumerate(FACES):
        for e,v in [((a,b),1),((a,c),-1),((b,c),1)]:d2[EDGES.index(e),j]=v
    assert d1*d2==s.zeros(4,2)
    return d1,d2

def packet(w1=2,w2=3):
    w1,w2=map(s.Rational,(w1,w2))
    if min(w1,w2)<=0:raise ValueError('positive face weights required')
    d1,d2=boundaries();L=d1.T*d1+d2*s.diag(w1,w2)*d2.T
    hidden=[1,2];kept=[0,3,4];z=s.Symbol('z')
    A=L.extract(hidden,hidden);B=L.extract(hidden,kept)
    C=L.extract(kept,hidden);D=L.extract(kept,kept)
    response=z*s.eye(3)-D-C*(z*s.eye(2)-A).inv()*B
    response=response.applyfunc(s.factor)
    char=s.factor((z*s.eye(5)-L).det());pole=s.factor((z*s.eye(2)-A).det())
    assert s.factor(pole*response.det()-char)==0
    order=hidden+kept;M=(z*s.eye(5)-L).extract(order,order)
    S=M[1:,1:]-M[1:,:1]*M[:1,1:]/M[0,0]
    staged=S[1:,1:]-S[1:,:1]*S[:1,1:]/S[0,0]
    assert (staged-response).applyfunc(s.factor)==s.zeros(3)
    expected=(z-2)*(z-4)**2*(z*z-3*(w1+w2)*z+8*w1*w2)
    assert s.expand(char-expected)==0
    assert s.gcd(s.Poly(pole,z),s.Poly(char,z)).degree()==0 or (w1,w2)!=(2,3)
    return {'edge_order':EDGES,'face_order':FACES,'d1':d1,'d2':d2,'weights':[w1,w2],
      'L':L,'face_gram':d2.T*d2,'characteristic_polynomial':str(char),
      'hidden_edges':hidden,'retained_edges':kept,'hidden_block':A,
      'response':response,'response_pole_polynomial':str(pole),
      'sequential_equals_joint':True,'determinant':L.det(),
      'chain_betti':[1,0,0],'native_directed_history_inferred_from_spectrum':False}

def evidence():
    a,b=packet(2,3),packet(3,2)
    assert a['characteristic_polynomial']==b['characteristic_polynomial']
    assert a['response']!=b['response']
    d1,d2=boundaries();one=d1.T*d1+2*d2[:,:1]*d2[:,:1].T
    z=s.Symbol('z');assert s.factor((z*s.eye(5)-one).det())==z*(z-6)*(z-4)**2*(z-2)
    outer=d2[:,0]-d2[:,1]
    assert outer[2]==0 and d1*outer==s.zeros(4,1)
    return {'schema':'Theory298OverlapResponse-v1','primary':a,'swapped_filler_weights':b,
      'isospectral_but_addressed_response_differs':True,'outer_pasted_boundary':outer,
      'single_filler':{'L':one,'betti':[1,1,0],'positive_determinant':192},
      'full_determinant':1536,'relative_positive_determinant_ratio':8,
      'group_or_tube_binding':False,'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory298-circulation.json',json_data(serialize(evidence())))
