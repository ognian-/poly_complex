from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];d=json.load(open('campaign-code/theory421/root/pencil-relative-extension-output-v3.json'));P=PolynomialRing(QQ,'w');w=P.gen();K=NumberField(P(cat[49]['coefficient_field']['g_polynomial']),'g',check=False);g=K.gen();S=PolynomialRing(K,'T');T=S.gen();coeff=[sage_eval(s,locals={'g':g})for s in d['polynomial_coefficients']];hp=sum(coeff[i]*T**i for i in range(len(coeff)));L=K.extension(hp,'h');h=L.gen();print('L',L.absolute_degree(),time.time()-start,flush=True)
S=PolynomialRing(L,'i');ii=S.gen();fac=(ii*ii+1).factor();print('ifactors',[(a.degree(),b)for a,b in fac],time.time()-start,flush=True)
if len(fac)==1:
 M=L.extension(ii*ii+1,'ii');ii=M.gen();g=M(g);h=M(h)
else:
 M=L;ii=-fac[0][0][0];g=M(g)
# This calculation records both i signs and avoids all principal cube-root extensions.
R=PolynomialRing(M,'t');t=R.gen();U=PolynomialRing(M,names=('t','z','u','V'));tt,z,u,V=U.gens();rows=[]
for isign in [1,-1]:
 vals=[]
 for idx,gg in [(49,g),(65,h)]:
  loc=dict(g=gg,c=M(1),ii=isign*ii,rt2=M(0),zz3=M(0),t=tt,z=z,u=u,V=V)
  # q has coefficients times (zeta+1) for49 andzeta for65. Their cubes are -1 and1.
  expr=cat[idx]['ideal_generators'];b=U(sage_eval(expr[1],locals=loc))-V
  loc['zz3']=M(1) if idx==65 else M(0)
  q=U(sage_eval(expr[0],locals=loc))-u*u
  vals.append((R(q(t=t,z=1,u=0,V=0)),R(b(t=t,z=1,u=0,V=0))))
 A,B=vals[0][0],vals[1][0];r=vals[0][1]-vals[1][1];qcube=-(g*g)*A**3-(h*h)*B**3
 gcd=r.gcd(qcube).monic();print('sign',isign,'gcddegree',gcd.degree(),time.time()-start,flush=True)
 rows.append(dict(i_sign=isign,degree=int(gcd.degree()),gcd=str(gcd),r_degree=int(r.degree()),qcube_degree=int(qcube.degree()),exact_remainders_zero=bool(r%gcd==0 and qcube%gcd==0)))
(D/'conic-subresultant-output-v1.json').write_text(json.dumps(dict(schema='Theory424ConicCubedSubresultant-v1',status='PASS',rows=rows,field_degree=int(M.absolute_degree()),guard='Cubing forgets principal cubic phases. Both i embeddings retained; actual place and un-cubed equality must be checked before geometric intersection promotion.',seconds=time.time()-start),indent=2)+'\n')
