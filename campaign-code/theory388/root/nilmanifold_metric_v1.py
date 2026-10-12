"""Actual Heisenberg deck metric and source-qualified algebraic curvature."""
from pathlib import Path
from hashlib import sha256
import json,sys,argparse,signal
from sage.all import QQ,PolynomialRing,matrix,vector
R=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'campaign-code/theory387/root'))
from metric_profile_service_v1 import rational,need,no_duplicates

def enc(M):return [[str(x)for x in row]for row in M.rows()]

def curvature(r,eps=(1,1,1)):
    c=[[[QQ(0)for k in range(3)]for j in range(3)]for i in range(3)]
    c[0][2][1]=r;c[2][0][1]=-r
    gamma=[matrix(QQ,3,3,lambda k,j: QQ(eps[k])/2*(eps[k]*c[i][j][k]-eps[i]*c[j][k][i]+eps[j]*c[k][i][j]))for i in range(3)]
    RR=[[gamma[i]*gamma[j]-gamma[j]*gamma[i]-sum((c[i][j][k]*gamma[k]for k in range(3)),matrix(QQ,3))for j in range(3)]for i in range(3)]
    Ric=matrix(QQ,3,3,lambda j,k:sum(RR[i][j][i,k]for i in range(3)))
    op=matrix.diagonal(QQ,eps)*Ric
    # Source40042 uses L=-nabla and Rx(y)=Ly(x), trivial isotropy here.
    L=[-g for g in gamma];Rx=[matrix(QQ,3,3,lambda k,j:L[j][k,i])for i in range(3)]
    nomizu=[]
    for i in range(3):
        Lxx=L[i].column(i)
        Rl=sum((Lxx[k]*Rx[k]for k in range(3)),matrix(QQ,3))
        nomizu.append((-Rx[i]*Rx[i]+Rl).trace())
    assert nomizu==Ric.diagonal()
    return dict(structure_constants=[[[str(x)for x in row]for row in block]for block in c],
        levi_civita=[enc(g)for g in gamma],ricci_tensor=enc(Ric),ricci_operator=enc(op),
        scalar_curvature=str(op.trace()),nomizu_quadratic_on_basis=list(map(str,nomizu)),
        signature=list(eps),curvature_convention='R(i,j)=[nabla_i,nabla_j]-nabla_[i,j]; Ric(j,k)=tr(i->R(i,j)k).')

def model(payload):
    need(type(payload)is dict and set(payload)=={'schema','central_scale'},'exact HeisenbergMetricInput-v1 fields')
    need(payload['schema']=='HeisenbergMetricInput-v1','HeisenbergMetricInput-v1 required')
    r=rational(payload['central_scale']);need(QQ(1)/16<=r<=16,'central scale 1/16..16')
    P=PolynomialRing(QQ,names=('t','u','v','a','b','c','aa','bb','cc'))
    t,u,v,a,b,c,aa,bb,cc=P.gens()
    def metric(s):return matrix(P,[[1,0,0],[0,r*r,-r*r*s],[0,-r*r*s,1+r*r*s*s]])
    g=metric(t);J=matrix(P,[[1,0,0],[0,1,a],[0,0,1]])
    assert J.transpose()*metric(t+a)*J==g and g.det()==r*r
    inv=g.inverse();assert inv==matrix(P,[[1,0,0],[0,t*t+1/(r*r),t],[0,t,1]])
    assert J*inv*J.transpose()==metric(t+a).inverse()
    # Actual group law (a,b,c)*(aa,bb,cc)=(a+aa,b+bb,c+cc+a*bb).
    # D_(a,b,c)(t,u,v)=(t+a,u+a*v+c,v+b).
    composition=vector(P,[t+aa+a,u+aa*v+cc+a*(v+bb)+c,v+bb+b])
    expected=vector(P,[t+a+aa,u+(a+aa)*v+c+cc+a*bb,v+b+bb])
    assert composition==expected
    M=matrix(QQ,[[1,1],[0,1]]);Gt=matrix(P,[[r*r,-r*r*t],[-r*r*t,1+r*r*t*t]])
    assert M.transpose()*Gt.subs({t:t+1})*M==Gt
    result=curvature(r)
    assert matrix(QQ,result['ricci_operator'])==matrix.diagonal(QQ,[-r*r/2,r*r/2,-r*r/2])
    soliton=matrix.diagonal(QQ,[r*r,2*r*r,r*r])
    assert matrix(QQ,result['ricci_operator'])==-3*r*r/2*matrix.identity(QQ,3)+soliton
    assert soliton[1,1]==soliton[0,0]+soliton[2,2]
    # In the fixed integral coframe, A=B=q and C=r^2/q.
    # q^3=1+3r^2*s, so qdot=r^2/q^2. Verify actual Ricci-flow ODE.
    Qring=PolynomialRing(QQ,'q').fraction_field();q=Qring.gen()
    A=q;C=r*r/q;qdot=r*r/q**2
    assert qdot==C/A and -r*r/q**2*qdot==-C*C/(A*A)
    result.update(schema='HeisenbergMetricResult-v1',status='checked',central_scale=str(r),
        metric=enc(g),inverse_metric=enc(inv),metric_determinant=str(r*r),
        deck_action=['t+a','u+a*v+c','v+b'],group_law=['a+aa','b+bb','c+cc+a*bb'],
        marked_generators=dict(A=[1,0,0],B=[0,1,0],C=[0,0,1]),commutator='[A,B]=C',
        laplace_operator='d_tt + (t^2+'+str(1/(r*r))+')d_uu + 2*t*d_uv + d_vv',
        first_order_drift=[0,0,0],volume_density=str(r),fundamental_domain_volume=str(r),
        normalized_quotient_volume='dt du dv on [0,1)^3 with integral Heisenberg face identifications',
        pointwise_positive_by_square='dt^2 + r^2(du-t dv)^2 + dv^2',
        metric_descends=True,operator_covariance=True,fixed_positive_H1_metric=False,
        original_work2_map_supplied=False,original_generator_intertwiner=False,
        algebraic_soliton_constant=str(-3*r*r/2),soliton_derivation=enc(soliton),
        fixed_lattice_ricci_flow=dict(time_domain='s>=0',q='(1+3*('+str(r*r)+')*s)^(1/3)',
            horizontal_coefficients='q',central_coefficient=str(r*r)+'/q',
            ode='A_dot=C/A, C_dot=-C^2/A^2',ode_exactly_verified=True,
            volume_ratio='q^(1/2)',compact_self_similarity_claimed=False),
        dilation_correspondence=dict(map='(a,b,c)->(n*a,n*b,n^2*c)',integer_n_at_least=2,
            subgroup_index='n^4',examples=[[2,16],[3,81]],lattice_automorphism=False),
        source_convention='Source40042 L=-nabla; its Einstein conclusion is not transferred. Source17183 has timelike center; its Ricci operator is a separate signature control.',
        authority='Exact rational/polynomial matrix checks on this declared metric and marked deck action; written compact quotient proof and root admission remain separate.',
        native_composable=False,automatic_promotions=0)
    return result

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);args=parser.parse_args()
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('30second bound')));signal.alarm(30)
    try:
        b=Path(args.input).read_bytes();need(len(b)<=4096,'4KB input bound')
        p=json.loads(b,object_pairs_hook=no_duplicates,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
        out=model(p);out['input_sha256']=sha256(b).hexdigest();print(json.dumps(out,sort_keys=True))
    except (ValueError,TypeError,KeyError,OSError,TimeoutError,ZeroDivisionError)as e:
        print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));raise SystemExit(2)

if __name__=='__main__':main()
