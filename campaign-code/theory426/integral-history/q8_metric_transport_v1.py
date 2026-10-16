"""Source complementary-section transitions on the actual rank-eight Q8 lattice."""
from sage.all import *
from pathlib import Path
import json,sys,os,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R)
def pin(p):
 b=Path(p).read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
p=json.load(open('campaign-code/theory424/integral-history/q8-integral-projection-v1.json'));cp=json.load(open('campaign-code/theory424/integral-history/q8-complementary-source-v1.json'));P=matrix(ZZ,p['projection_numerator']);T=matrix(ZZ,p['unimodular_split_basis'])[:,4:];E0=matrix(ZZ,cp['changed_retained_splitting'][0]['inclusion']);Delta=matrix(ZZ,cp['changed_retained_splitting'][1]['inclusion'])-E0
assert matrix(ZZ,cp['changed_retained_splitting'][2]['inclusion'])==E0+2*Delta
old=json.load(open('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'));rho=[matrix(ZZ,matrix(ZZ,v).inverse().T)for v in old['right_representation'].values()];assert P*Delta==0
K=Delta*P;assert K*K==0 and all(S*K==K*S for S in rho)
def data(c):
 E=E0+c*Delta;W=E.augment(T);Wi=W.inverse();G=Wi.T*Wi;H=sum((S.T*G*S for S in rho),zero_matrix(ZZ,8));assert W.det()==-1 and H.is_positive_definite();return E,W,H
def cm(vs,H):
 n=len(vs)-1;C=matrix(ZZ,n+2,n+2,lambda i,j:0 if i==j else 1 if i==0 or j==0 else (vs[i-1]-vs[j-1])*H*(vs[i-1]-vs[j-1]));edges=matrix(ZZ,[v-vs[0]for v in vs[1:]]);gram=edges*H*edges.T;assert C.det()==(-1)**(n+1)*2**n*gram.det();return C,gram

def execute(req):
 if type(req)is not dict or set(req)!={'schema','receiver','metric','from_choice','to_choice','vertices'} or req['schema']!='Theory426Q8MetricTransportRequest-v1' or req['receiver']!='original-rank8-Q8-associated-lattice-torus' or req['metric']!='retained-Q8-average':raise ValueError('exact receiver metric and schema')
 c,d=req['from_choice'],req['to_choice'];vs=req['vertices']
 if any(type(x)is not int or abs(x)>8 for x in [c,d]):raise ValueError('bounded retained integer choices')
 if type(vs)is not list or not 2<=len(vs)<=9 or any(type(v)is not list or len(v)!=8 or any(type(x)is not int or abs(x)>100 for x in v)for v in vs):raise ValueError('bounded marked integral simplex')
 vs=list(map(lambda v:vector(ZZ,v),vs));Ec,Wc,Hc=data(c);Ed,Wd,Hd=data(d);S=1+(d-c)*K;assert S*Ec==Ed and S*T==T and P*S==P and S.det()==1 and S.T*Hd*S==Hc and all(S*A==A*S for A in rho)
 ww=[S*v for v in vs];C,G=cm(vs,Hc);C1,G1=cm(ww,Hd);assert C==C1 and G==G1
 if G.det()==0:raise ValueError('degenerate simplex')
 return dict(status='PASS',transition=[list(map(int,r))for r in S],transported_vertices=[list(map(int,v))for v in ww],Cayley_Menger_determinant=str(C.det()),Gram_determinant=str(G.det()),Jacobian_determinant=1,metric_covariance=True,integral_cup_transport='Exterior powers of the same unimodular integral torus group isomorphism',automatic_promotions=0)
if len(sys.argv)==2:
 try:
  b=Path(sys.argv[1]).read_bytes()
  if len(b)>12000:raise ValueError('12000 byte cap')
  def pairs(xs):
   out={}
   for k,v in xs:
    if k in out:raise ValueError('duplicate key')
    out[k]=v
   return out
  req=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(req)
 except (ValueError,KeyError,TypeError,OSError) as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(out));raise SystemExit
rows=[]
for c,d in [(0,1),(1,2),(-2,3),(4,-1)]:
 for n in [2,4,8]:
  b=vector(ZZ,[2,-1,3,0,1,0,-2,4]);vs=[b]+[b+(j+1)*identity_matrix(ZZ,8).row(j)for j in range(n)];req=dict(schema='Theory426Q8MetricTransportRequest-v1',receiver='original-rank8-Q8-associated-lattice-torus',metric='retained-Q8-average',from_choice=c,to_choice=d,vertices=[list(map(int,v))for v in vs]);o=execute(req);rows.append(dict(from_choice=c,to_choice=d,dimension=n,Gram_determinant=o['Gram_determinant'],Cayley_Menger_determinant=o['Cayley_Menger_determinant']))
for a,b,c in [(-2,1,4),(0,3,-1)]:assert (1+(c-b)*K)*(1+(b-a)*K)==1+(c-a)*K
S=1+K;assert S.T*S!=1
out=dict(schema='Theory426Q8MetricChoiceCovariance-v1',status='PASS',receiver='Associated lattice tori of the original integral Q8 module; no original arithmetic4-cell identification',all_integer_choice_proof='E_c=E0+cDelta, PDelta=0, K=DeltaP with K²=0. S_cd=I+(d-c)K is integral det1, fixes complement and quotient, commutes with all eight actual actions, and satisfies the groupoid composition law. W_d=S_cd W_c implies S_cd^t H_d S_cd=H_c also after Q8 averaging.',changed_simplex_checks=rows,Euclidean_metric_hostile='S^t S differs from I despite Jacobian1; keeping the original Euclidean metric does not preserve these distances.',remaining='Actual original arithmetic4-cell/cellular diagonal, Work2 metric and C49/deRham comparison maps. These adapted metrics are retained choices.',automatic_promotions=0)
(D/'q8-metric-transport-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'simplex cases')
