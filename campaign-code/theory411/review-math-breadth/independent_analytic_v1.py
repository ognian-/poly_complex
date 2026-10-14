from sage.all import *
from pathlib import Path
from itertools import product,combinations
from math import factorial
import os,json,importlib.util,hashlib
D=Path(__file__).resolve().parent;os.chdir(D.parents[2]);out={'schema':'Theory411BreadthAnalyticChecks-v1','automatic_promotions':0};pins={}
def read(p):
 raw=Path(p).read_bytes();pins[p]=hashlib.sha256(raw).hexdigest();return json.loads(raw)
def done(k,v):
 out[k]=v;(D/'independent-analytic-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(k,'PASS',flush=True)

path='campaign-code/theory411/analytic/selected_normalizer_v1.py';pins[path]=hashlib.sha256(Path(path).read_bytes()).hexdigest()
sp=importlib.util.spec_from_file_location('review_normalizer',path);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
req={'schema':'Theory411SelectedNormalizerRequest-v1','receiver':'original-k1-r2-clock','u':'8','a':'1','absolute_error':'1/10000'}
ans=mod.evaluate(req);direct=1-(-8*mod.psi(mod.C(1))).exp().real()
assert mod.R(ans['value_ball']).overlaps(direct)
bad=dict(req);bad['a']=True
try:mod.evaluate(bad)
except ValueError:pass
else:raise AssertionError('bool accepted')
done('normalizer_changed_a1_control',{'request':req,'contour':ans['value_ball'],'direct':str(direct),'cutoff':ans['cutoff'],'boolean_guard':True,
 'depth':'Changed separately-callable contour request plus independent exact a1 identity. All-real a,u theorem reviewed analytically, not inferred from this instance.'})

K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
h=(Q-((67-r)/150)*identity_matrix(K,2))*vector(K,[1,1])/(r/75)
p=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);p/=sum(p)
sigma=diagonal_matrix(p);Id=identity_matrix(K,81)
L=matrix(QQ,read('campaign-code/theory398/root/marked-flux-metric-v1.json')['boundary_capacitance'])
e=QQ(1)/200;S=(identity_matrix(QQ,81)+e*(identity_matrix(QQ,81)+L)).inverse().change_ring(K)
saved=read('campaign-code/theory411/analytic/state-correction-output-v1.json')['checks'][1]
sig_e=S*sigma*S;delta=QQ(saved['row_norm_upper']);m=QQ(saved['minimum_state_lower']);eta=m/(m+delta)
assert 0<m<=min(AA(v) for v in p)
assert delta>=max(sum(abs(AA(v)) for v in rr) for rr in (sig_e-sigma).rows())
kappa=1-eta*sig_e.trace();tau=(sigma-eta*sig_e)/kappa;assert AA(kappa)>0 and tau.trace()==1
assert eta*sig_e+kappa*tau==sigma
E=matrix(K,81);E[0,42]=1
def phi(X):return eta*S*X*S+(tau*X).trace()*(Id-eta*S*S)
assert phi(Id)==Id
def modular(X):return sigma*X*sigma.inverse()
defect=phi(modular(E))-modular(phi(E));assert defect!=0
assert sig_e+(1-sig_e.trace())*Id/81!=sigma
done('state_correction',{'epsilon':str(e),'state_identity':True,'unital':True,'positive_preparation_by_row_bound':True,
 'modular_defect_exact':True,'tracial_preparation_fails':True,
 'depth':'Independent exact finite-state reconstruction; general normal-extension/form-domain argument separately reviewed.'})

n=read('campaign-code/theory411/analytic/nygaard-product-output-v1.json');count=0
for row in n['checks']:
 q,r=QQ(row['q']),QQ(row['r']);a,b=row['n'],row['m'];i,j=row['i'],row['j'];carry=floor((q+r)/10)
 exponent=max(i-a,0)+max(j-b,0)-max(i+j-a-b-carry,0)
 assert exponent>=0
 coeff=QQ(factorial(a+b+carry))/(factorial(a)*factorial(b))*3**exponent
 assert coeff in ZZ and int(coeff)%3**row['precision']==row['intrinsic_product_coefficient']
 def ph(q,a):
  k=floor(3*q/10);return 3*q-10*k,3*a+k,QQ(factorial(3*a+k))/factorial(a)
 x,an,ac=ph(q,a);y,bn,bc=ph(r,b);carry2=floor((x+y)/10)
 pc=ac*bc*QQ(factorial(an+bn+carry2))/(factorial(an)*factorial(bn))*QQ(3)**(max(i-a,0)+max(j-b,0)-i-j)
 assert pc in ZZ and int(pc)%3**row['precision']==row['divided_Frobenius_product_coefficient'];count+=1
done('nygaard',{'changed_instances':count,'intrinsic_product_and_divided_phi':True,
 'general_integrality_proof':'max(a,0)+max(b,0)>=max(a+b-carry,0) for carry>=0; factorial quotient is integral. Ordinary finite-Witt vanishing uses semiperfect roots; derived torsion remains.'})

z=read('campaign-code/theory411/analytic/npt-population-output-v1.json');R=RealIntervalField(250)
assert R(z['strict_improvement_ball']).lower()>0 and 0 not in R(z['gradient_ball'])
assert QQ(z['chosen_delta']) in [QQ(1)/10000,-QQ(1)/10000]
done('NPT_saved_interval',{'gradient_nonzero':True,'strict_improvement':True,
 'depth':'Formula and scalar-corner positivity/NPT argument reviewed; saved Arb certificate checked, no new spectral reconstruction.'})

z=read('campaign-code/theory411/integral-history/resistance-cayley-v1.json');dist=matrix(QQ,z['squared_Euclidean_resistance_matrix'])
G=matrix(QQ,5,5,lambda i,j:(dist[0,i+1]+dist[0,j+1]-dist[i+1,j+1])/2)
assert all(G[:k,:k].det()>0 for k in range(1,6))
CM=block_matrix([[matrix(QQ,1,1,[0]),matrix(QQ,1,6,[1]*6)],[matrix(QQ,6,1,[1]*6),dist]])
assert CM.det()==32*G.det()==QQ(z['Cayley_Menger_determinant'])
done('resistance_metric',{'six_point_affine_rank':5,'Cayley_Menger_nonzero':True,
 'depth':'Saved exact resistance submatrix independently checked; graph Green-space rank80 proof reviewed.'})

as3=read('campaign-code/theory411/integral-history/as3-deck-probe-v1.json')
T=matrix(GF(3),as3['actual_pullback_matrix']);N=T-1;assert N**3==0 and N**2!=0 and (1+T+T*T)==N*N and (N*N).rank()==1
FF=matrix(QQ,[[0,-3],[1,-3]]);RR=FF+1;count=0
for row in read('campaign-code/theory409/integral-history/as3-gluing-v1.json')['rows']:
 B=identity_matrix(QQ,6);B[:2,:2]=identity_matrix(QQ,2)/3;B[2:4,:2]=matrix(ZZ,row['antiisometry_mod3'])/3
 for sg in [1,-1]:
  U=B.inverse()*block_diagonal_matrix([identity_matrix(QQ,2),RR**sg,RR**sg])*B
  assert U.denominator()==3 and U**3==1 and 1+U+U*U==matrix(QQ,row['q0_pull_model'])*matrix(QQ,row['q0_push_model']);count+=1
done('AS3',{'scalar_candidates_rejected':count,'Hodge_Jordan_length':3,'norm_rank':1,'scope':'Does not reject nonscalar centralizer actions or six underlying lattices.'})

(D/'analytic-input-pins-v1.json').write_text(json.dumps({'files':[{'path':p,'sha256':v} for p,v in pins.items()]},indent=2)+'\n')
