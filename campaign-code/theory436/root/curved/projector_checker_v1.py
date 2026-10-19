"""Exact character/cup check on the actual central elliptic-graph receiver.
Run with the repository Sage launcher. No analytic/marking proof is inferred.
"""
from sage.all import *
from pathlib import Path
from itertools import product
import argparse,json,hashlib
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
SCHEMA='Theory436CentralOcticProjectorRequest-v1'
RECEIVER='Theory418-central-graph-minus-cones-on-signed-Fermat-octic'

def need(v,msg):
    if not v: raise ValueError(msg)

def check(req):
    need(type(req) is dict and set(req)=={'schema','receiver','m','n','left_phase','include_volume_character'},'strict request keys')
    need(req['schema']==SCHEMA and req['receiver']==RECEIVER,'wrong receiver/schema')
    for k in ('m','n','left_phase'):need(type(req[k]) is int,'integer field required: '+k)
    m,n,j=(req[k] for k in ('m','n','left_phase'))
    need(abs(m)<=16 and abs(n)<=16 and m*m+2*n*n>0,'nonzero bounded CM endomorphism required')
    need(0<=j<8 and req['include_volume_character'] is True,'phase or residue-character guard')
    K=CyclotomicField(8);zeta=K.gen();sqrt2=zeta-zeta**3;omega=zeta+zeta**3
    lam=K(m)+n*omega;barlam=K(m)-n*omega;N=m*m+2*n*n
    assert lam*barlam==N and sqrt2**2==2
    chars=[(1,1,6),(3,3,2),(7,7,2),(5,5,6)]
    O=matrix(K,4,4)
    O[0,2]=O[1,3]=1;O[2,0]=O[3,1]=-1
    vp=vector(K,[2*sqrt2,-2*sqrt2*zeta,0,0]);vm=vector(K,[0,0,2*sqrt2,-2*sqrt2/zeta])
    assert vp*O*vm==16
    pairs=list(product(range(4),repeat=2))
    G=matrix(K,16,16,lambda a,b:-O[pairs[a][0],pairs[b][0]]*O[pairs[a][1],pairs[b][1]])
    gamma=vector(K,[barlam*vp[a]*vm[b]-lam*vm[a]*vp[b] for a,b in pairs])
    phase=diagonal_matrix(K,[zeta**(j*chars[a][2]) for a,b in pairs]);gamma=phase*gamma
    group=[v for v in product(range(8),repeat=4) if (2*(v[2]+v[3])-v[0]-v[1])%8==0]
    assert len(group)==512
    alphas=[chars[a]+chars[b] for a,b in pairs]
    weights=[]
    for alpha in alphas:
        av=sum(zeta**(alpha[3]*B+alpha[4]*D+alpha[2]*Q+alpha[5]*H) for B,D,Q,H in group)/512
        weights.append((1-zeta**(2*alpha[2]))/2*av)
    E=diagonal_matrix(K,weights)
    assert E*E==E and E.transpose()*G==G*E
    # Analytic graph class is H11; finite diagonal symmetry selects four of its eight terms.
    projected=E*gamma
    square=gamma*G*gamma;psq=projected*G*projected
    assert square==-512*N and psq==-256*N
    selected=[list(alphas[k]) for k,a in enumerate(projected) if a]
    expected={(1,1,6,5,5,6),(3,3,2,7,7,2),(7,7,2,3,3,2),(5,5,6,1,1,6)}
    assert set(map(tuple,selected))==expected
    rq=diagonal_matrix(K,[zeta**a[2] for a in alphas]);other=rq*projected
    assert rq*rq*projected==-projected and projected*G*other==0 and other*G*other==psq
    return {'schema':'Theory436CentralOcticProjectorReceipt-v1','status':'PASS','accepted':True,'input':req,'CM_degree':N,
      'curve_map_degrees':[16,16],'group_order':512,'source_mixed_square':int(square),'projected_source_square':int(psq),
      'cylinder_multiplier':-8,'Xi_square':int(-8*square),'eXi_square':int(-8*psq),
      'projected_support':selected,'nonzero_terms_before':sum(bool(a)for a in gamma),'nonzero_terms_after':sum(bool(a)for a in projected),
      'rho_q_squared_on_selected':'-identity','Gram_eXi_rho_q_eXi':[[int(-8*psq),0],[0,int(-8*psq)]],
      'actual_moving_k1_branch':m==-2 and n==1 and j==0,
      'authority':'Exact finite projector and cup arithmetic using written geometric normalization; no Betti/residue column calibration',
      'original24_exact_coefficients':False,'native_composable':False,'automatic_promotions':0}

def differential_certificate():
    R=PolynomialRing(QQ,names=('x','z','c'));x,z,c=R.gens();K=R.fraction_field()
    X=2*x**2*(2*x**4+c**2)/z**4
    Y=4*x*(z**4+c*x*x)*(2*x**4+c**2)/z**6
    dx=X.derivative(x)+X.derivative(z)*x**7/z**7
    residual=(dx/Y-(1/z**2-c*x*x/z**6)).numerator()
    I=R.ideal(z**8-x**8-1,c**4+4)
    assert residual.reduce(I.groebner_basis())==0
    wrong=(dx/Y-(1/z**2+c*x*x/z**6)).numerator()
    assert wrong.reduce(I.groebner_basis())!=0
    T=PolynomialRing(QQ,names=('s','t','x0','x1','x2','x3','x4','x5'));s,t,*v=T.gens()
    x0,x1,x2,x3,x4,x5=v
    fs=x0**8+x1**8-x2**8+s*x0**4*x1**4
    ft=x3**8+x4**8-x5**8+t*x3**4*x4**4
    assert T.ideal(x1,x0-x2,fs+ft)==T.ideal(x1,x0-x2,ft)
    assert T.ideal(x4,x3-x5,fs+ft)==T.ideal(x4,x3-x5,fs)
    return {'actual_cones_are_linear_sections_in_Chow':True,'literal_differential_pullback':'dX/Y = dx/z^2 - c*x^2*dx/z^6','central_equations':['z^8=x^8+1','c^4=-4'],
      'zero_remainder':True,'wrong_sign_rejected':True}

def main():
    p=argparse.ArgumentParser();p.add_argument('--input');p.add_argument('--output');p.add_argument('--self-check',action='store_true');args=p.parse_args()
    if args.self_check:
        base={'schema':SCHEMA,'receiver':RECEIVER,'m':-2,'n':1,'left_phase':0,'include_volume_character':True}
        samples=[base,dict(base,m=-1,n=1),dict(base,m=1,n=0),dict(base,left_phase=3)]
        rows=[check(r) for r in samples]
        hostiles=[dict(base,m=True),dict(base,m=0,n=0),dict(base,include_volume_character=False),dict(base,promote=True),dict(base,left_phase=8)]
        rejections=[]
        for r in hostiles:
            try:check(r)
            except ValueError as e:rejections.append(str(e))
            else:raise AssertionError('hostile accepted')
        out={'status':'PASS','differential':differential_certificate(),'valid':rows,'hostile_rejections':rejections,'automatic_promotions':0}
    else:
        need(args.input is not None,'input required')
        def strict(pairs):
            out={}
            for k,v in pairs:
                need(k not in out,'duplicate key');out[k]=v
            return out
        out=check(json.loads(Path(args.input).read_text(),object_pairs_hook=strict))
    raw=json.dumps(out,indent=2)+'\n'
    if args.output:
        with open(args.output,'x') as f:f.write(raw)
    else:print(raw,end='')
if __name__=='__main__':
    try:main()
    except (ValueError,TypeError,KeyError,json.JSONDecodeError) as e:
        print(json.dumps({'schema':'Theory436CentralOcticProjectorReceipt-v1','status':'REJECT','accepted':False,'reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
