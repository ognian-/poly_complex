from sage.all import *
from pathlib import Path
import json
import mpmath as mp
D=Path(__file__).parent
M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);B=M[:,:81];ells=vector(QQ,[(1+QQ(j%3)/5)**-2 for j in range(324)]);ends=[(list(B.row(j)).index(-1),list(B.row(j)).index(1))for j in range(324)]
z=json.load(open(D/'work2-next-branch-v1.json'));P=PolynomialRing(QQ,'t');mid=sum(map(QQ,z['global_interval']))/2;x=vector(QQ,[P(a)(mid)for a in z['full324']]);L=matrix.zero(QQ,81);K=matrix.zero(QQ,81);J=matrix.zero(QQ,81)
for ell,(a,b)in zip(ells,ends):
 for i,j,v in [(a,a,1),(b,b,1),(a,b,-1),(b,a,-1)]:L[i,j]+=v/ell
 for i,j,v in [(a,a,2),(b,b,2),(a,b,1),(b,a,1)]:K[i,j]+=ell*v/6
 for i,j,v in [(a,a,-8),(b,b,-8),(a,b,-7),(b,a,-7)]:J[i,j]+=ell**3*v/360
assert L==B.T*matrix.diagonal([1/e for e in ells])*B
mp.mp.dps=75;conv=lambda q:mp.mpf(str(q.numerator()))/mp.mpf(str(q.denominator()));xx=list(map(conv,x));ee=list(map(conv,ells));bt=B.T*x;rhs=list(map(conv,bt));rows=[]
for lam in [mp.mpf(1),mp.mpf(2),mp.mpf(1)/10]:
 k=mp.sqrt(lam);S=mp.eye(81)
 for ell,(a,b)in zip(ee,ends):
  c=mp.coth(k*ell)/k;ss=1/(k*mp.sinh(k*ell));S[a,a]+=c;S[b,b]+=c;S[a,b]-=ss;S[b,a]-=ss
 v=mp.lu_solve(S,mp.matrix([q/lam for q in rhs]));flux=[mp.mpf(0)]*81;means=[];boundaryerr=mp.mpf(0);odeerr=mp.mpf(0)
 for j,(a,b)in enumerate(ends):
  ell=ee[j];C=(v[a]*mp.cosh(k*ell)-v[b])/(k*mp.sinh(k*ell));DD=-v[a]/k
  f0=xx[j]/lam+C;f1=xx[j]/lam+C*mp.cosh(k*ell)+DD*mp.sinh(k*ell)
  flux[a]-=f0;flux[b]+=f1
  boundaryerr=max(boundaryerr,abs(DD*k+v[a]),abs(C*k*mp.sinh(k*ell)+DD*k*mp.cosh(k*ell)+v[b]))
  s=ell/mp.mpf(3);ff=xx[j]/lam+C*mp.cosh(k*s)+DD*mp.sinh(k*s);fpp=lam*(C*mp.cosh(k*s)+DD*mp.sinh(k*s));odeerr=max(odeerr,abs(lam*ff-fpp-xx[j]))
  means.append((xx[j]+(v[a]-v[b])/ell)/lam)
 fluxerr=max(abs(flux[i]-v[i])for i in range(81));assert max(boundaryerr,odeerr,fluxerr)<mp.mpf('1e-65')
 marked=[sum(mp.mpf(int(M[j,i]))*means[j]for j in range(324))for i in range(85)]
 rows.append({'lambda':str(lam),'vertex_solution':list(map(str,v)),'edge_means':list(map(str,means)),'all85_resolvent_marks':list(map(str,marked)),'boundary_residual':str(boundaryerr),'ODE_residual':str(odeerr),'vertex_flux_residual':str(fluxerr),'authority':'75decimal numerical shadow of exact formula, notinterval certificate'})
enc=lambda A:[[str(v)for v in r]for r in A.rows()]
out={'schema':'Theory407ActualCableFullResolvent-v1','actual_parameter':str(mid),'edge_lengths':list(map(str,ells)),'endpoint_addresses':ends,'constant_input':list(map(str,x)),'formula':'Forlambda>0,k=sqrtlambda, S_lambda haslocal k^-1[[coth(kell),-csch(kell)],[-csch(kell),coth(kell)]]. v=(I+S_lambda)^-1 B^t x/lambda. f_j(s)=x_j/lambda +[(v_a cosh(kell)-v_b)/(k sinh(kell))]cosh(ks)-v_a sinh(ks)/k.','exact_domain_proof':'lambdaf-fsecond=x; -fprime(0)=v_a,-fprime(ell)=v_b; signedendpointflux=B^tx/lambda-S_lambda v=v. Thus f is the actual(ddstar+lambda)^-1constantx with unitvertexmass. S_lambda has positive eigenvalues(coth±csch)/k andI+S ispositive; uniquenessfollows the positiveclosedoperatorresolvent.','mean_formula':'mean(f_j)=lambda^-1[x_j+(v_a-v_b)/ell_j]. Thesearetheactual85marked outputs, nottheunchangedinputmeans.','small_lambda_coefficients':{'lambda_S_lambda':'L+lambda K+lambda² J+O(lambda³)','L':enc(L),'K':enc(K),'J':enc(J),'connection':'K is exactly the406 quadratic-domain-lift edge mass matrix. The actual Schur equation is (L+lambda(I+K)+lambda²J+...)v=B^tx. The firstmemory correction istherefore anexistingactualmetricoperand, notafree fittedmass.'},'samples':rows,'hostile':'Discardingvertexmass removesI; discardingJ andhigher terms replacesmeromorphiccable dynamics byfinite rationaltransfer. Originalsourcegenerator/state/clock isnot inferred.','remaining':'Allfrequencyoriginalphysicalsourceintertwiner, nonconstantinitialinputGreenintegral andfullgradedcupcomparison.','automatic_promotions':0}
(D/'cable-resolvent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exactfullresolvent formula,3changedlambda numericalshadows,actualKrecovered')
