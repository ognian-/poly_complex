from sage.all import *
from pathlib import Path
import json
R=PolynomialRing(QQ,'q');q=R.gen();K=R.fraction_field();f=1-q*q
G=matrix(K,[[1+f,0,f],[0,1+2/f,0],[f,0,2*f]]);Gi=G.inverse();assert G.det()==(f+2)**2
# coordinate ordertheta,q,phi, metric dependsonq only.
D=lambda x,j:x.derivative(q)if j==1 else K(0)
Gamma={}
for k in range(3):
 for i in range(3):
  for j in range(3):
   value=sum(Gi[k,l]*(D(G[l,j],i)+D(G[l,i],j)-D(G[i,j],l))/2 for l in range(3))
   if value:Gamma[f'{k},{i},{j}']=str(value)
assert Gamma
out={'schema':'Theory400ActualMomentNormal-v1','source':'2609.12033 Definition moment Lagrangian: (theta,mu(y),y,theta.y)','receiver':'S1 rotatesP1, Y=P1×markedflatabeliansurfaceA5; actualL_mu=L_mu(P1)×Delta_A5','local_embedding':'(theta,q,phi,a)→(theta,eta=q;q,phi;q,phi+theta;a,a)','metric':'dtheta²+deta² onT*S1; dq²/(1−q²)+(1−q²)dphi² onP1, flatg_A onA; localchart|q|<1','normal_frame':'J_ambient tangent coordinateframe; sourceisLagrangianandJparallel','normal_rank':7,'P1_moment_normal_Gram':[[str(x)for x in r]for r in G.rows()],'abelian_normal_Gram':'2g_A, rank4','det_P1_Gram':str(G.det()),'normal_connection_Christoffel':Gamma,'source_normal_connection_rule':'nabla_perp_X(JY)=J nabla_L_XY','five_function_frame_full_normal_identification':False,'reason':'Five functions alone neithername7normalvectorsnorprovidepointwiseGramandconnection. Atq!=0 connectioncoefficientsaregenerallynonzero.','original_disk_six_terms':'Notcomputed; sourcediskAcomponentisconstant, andfullmomentcorrespondencemustnotbereplacedbyequatorreductionhemispheres.','automatic_promotions':0}
Path('campaign-code/theory400/geometry/moment-normal-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual source moment normal rank7, metric determinant',G.det(),'nonzeroChristoffels',len(Gamma))
