"""Literal genus-three correspondence and original octic marking: finite adapter.

Geometric localization/adjunction and relative continuation are separate written
proofs. This checker does not infer arbitrary periods or ambient integrality.
"""
from sage.all import CyclotomicField,PolynomialRing,QQ,ZZ,matrix,vector
from pathlib import Path
import argparse,json,sys
K=CyclotomicField(8); z=K.gen(); i=z*z; om=z+z**3
F=PolynomialRing(K,'v').fraction_field(); v=F.gen()
RECEIVER='Theory418-central-graph-through-Theory293-literal-CI-marking'
SCHEMA='Theory437CurveCorrespondenceMarkingRequest-v1'

def need(x,msg):
    if not x:raise ValueError(msg)
def finite_checks():
    # Literal CI horizontal equation after the two quadratics on y=y'=1.
    RX=PolynomialRing(K,'X').fraction_field(); X=RX.gen()
    U=(1+i*X)/(X+i)
    need(U+1/U==4/(X+1/X),'wrong horizontal curve component')
    need(U-1/U==2*i*(X-1/X)/(X+1/X),'wrong oriented W component')
    need(-2*X*U*(X+i)+(U+i)*(X*X+1)==0,'CI quartic identity')
    # This dense graph has order four, not an involution.
    tv=om/v; scale=2*i/v**4
    need(scale**2*(v**8-4)==tv**8-4,'curve preservation')
    need(F(scale(v=tv))*scale==-1,'tau square on W')
    need(om/tv==v,'tau square on v')
    # Differentials beta0=v²dv/W, beta1=dv/W, derived without norm fitting.
    b0=tv**2*tv.derivative()/scale
    b1=tv.derivative()/scale/v**2
    need(b0==-i*om and b1==i*om/2,'literal differential pullback')
    T=matrix(K,[[0,b1],[b0,0]])
    need(T*T==-matrix.identity(K,2),'order4 differential matrix')
    # rho_q:z→zeta*z and rho_x:x→zeta*x act on actual quotient coordinates.
    rq=matrix.diagonal(K,[-i,i]);rx=matrix.diagonal(K,[z,z**3])
    need((i*v)**2*(i*v).derivative()==-i*v**2,'rho_q differential')
    need(-(v/z)**2/z==z*v**2 and -1/z==z**3,'rho_x differential')
    return T,rq,rx

def calculate(request):
    need(type(request) is dict,'object request required')
    need(set(request)=={'schema','receiver','m','n','c_sheet','marking_branch'},'exact request fields required')
    need(request['schema']==SCHEMA and request['receiver']==RECEIVER,'wrong schema or literal receiver')
    need(request['marking_branch']=='a_squared=omega;zeta8=exp(pi*i/4)','missing actual marking branch')
    m,n,j=request['m'],request['n'],request['c_sheet']
    need(all(type(x) is int for x in (m,n,j)),'integer fields, not booleans')
    need(abs(m)<=16 and abs(n)<=16 and 0<=j<4,'bounded supplied central parameters')
    need(m*m+2*n*n>0,'zero endomorphism is not a finite graph map')
    T,rq,rx=finite_checks();c=(1+i)*i**j
    plus=vector(K,[1,-c]);row=vector(K,[1,-1/c])
    # k_* on the invariant line is twice projection; anti-invariant line vanishes.
    kappas=[row*M*T*plus for M in [matrix.identity(K,2),rq,rx,rq*rx]]
    lam=m+n*om;conj=K.hom([z**7]);N=ZZ(lam*conj(lam))
    traces=[QQ(conj(lam)*k+lam*conj(k)) for k in kappas]
    degrees=[ZZ(2+2*N-t) for t in traces]
    need(all(x>=0 for x in degrees),'negative actual difference-map degree')
    pairings=[-64*t for t in traces]
    coordinates=[p/32 for p in pairings]
    square=32*sum(q*q for q in coordinates)
    need(square==2048*N,'independent cylinder/projector norm mismatch')
    rho=matrix(QQ,[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
    rotated=list(rho*vector(QQ,coordinates))
    target=None
    if m==-2 and n==1:
        a,b,cc,d=coordinates
        need(cc==a+b and d==-a+b,'original moving branch V1 mismatch')
        target=dict(V1_coordinates=[str(a),str(b)],basis_determinant=str(a*a+b*b),
                    sheet_zero_exact_recipes=dict(v1='-(Z+rho_q^*Z)/16',v2='(Z-rho_q^*Z)/16') if j==0 else None,
                    relative_scope='Only original m=-2,n=1 and retained actual isogeny component; all four c sheets are recorded separately')
    return dict(schema='Theory437CurveCorrespondenceMarkingOutput-v1',status='PASS',accepted=True,
                receiver=RECEIVER,parameters=request,coefficient_field='Q(zeta8), a²=omega',
                quotient_degree=8,elliptic_quotient_degree=2,c_sheet_value=str(c),
                actual_tau=dict(v='omega/v',W='2*i*W/v^4',order=4),
                contraction_multipliers=list(map(str,kappas)),CM_traces=list(map(str,traces)),
                curve_difference_map_degrees=list(map(str,degrees)),
                pairings_with_original_A_B_C_D=list(map(str,pairings)),
                coordinates_in_original_A_B_C_D=list(map(str,coordinates)),
                rho_q_coordinates=list(map(str,rotated)),projected_square=str(square),
                moving_target=target,geometric_hypotheses_proved_by_finite_service=False,
                ambient_integral_saturation=False,automatic_promotions=0,native_source_ports=0)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);args=parser.parse_args()
    try:out=calculate(json.loads(Path(args.input).read_text()));code=0
    except (ValueError,TypeError,KeyError) as e:
        out=dict(schema='Theory437CurveCorrespondenceMarkingOutput-v1',status='REJECT',accepted=False,error=str(e),automatic_promotions=0);code=2
    print(json.dumps(out,indent=2));return code
if __name__=='__main__':sys.exit(main())
