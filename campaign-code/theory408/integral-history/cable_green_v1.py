from sage.all import *
from pathlib import Path
import json,mpmath as mp
D=Path(__file__).parent
M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);B=M[:,:81];ell=vector(QQ,[(1+QQ(j%3)/5)**-2 for j in range(324)]);ends=[(list(B.row(j)).index(-1),list(B.row(j)).index(1))for j in range(324)]
z=json.load(open(D/'work2-next-branch-v1.json'));P=PolynomialRing(QQ,'t');mid=sum(map(QQ,z['global_interval']))/2;x=vector(QQ,[P(a)(mid)for a in z['full324']]);mp.mp.dps=70
cv=lambda a:mp.mpf(str(a.numerator()))/mp.mpf(str(a.denominator()));samples=[]
for lam in [QQ(1),QQ(3)/2]:
 k=mp.sqrt(cv(lam));S=mp.eye(81);r0=[];nn=[];rhs=[mp.mpf(0)]*81
 for j,(a,b) in enumerate(ends):
  ll=cv(ell[j]);slope=QQ((j%5)-2)/7/ell[j];r=P(x[j])+slope*(P.gen()-ell[j]/2);p=r/lam;assert lam*p-p.derivative(2)==r
  der=cv(slope/lam);C=der*(mp.cosh(k*ll)-1)/(k*mp.sinh(k*ll));DD=-der/k
  p0=cv(p[0])+C;p1=cv(p(ell[j]))+C*mp.cosh(k*ll)+DD*mp.sinh(k*ll)
  rhs[a]-=p0;rhs[b]+=p1;r0.append([str(r[0]),str(r[1])]);nn.append((p,C,DD))
  c=mp.coth(k*ll)/k;ss=1/(k*mp.sinh(k*ll));S[a,a]+=c;S[b,b]+=c;S[a,b]-=ss;S[b,a]-=ss
 v=mp.lu_solve(S,mp.matrix(rhs));flux=[mp.mpf(0)]*81;means=[];err=mp.mpf(0)
 for j,(a,b)in enumerate(ends):
  ll=cv(ell[j]);p,C,DD=nn[j];C+=(v[a]*mp.cosh(k*ll)-v[b])/(k*mp.sinh(k*ll));DD-=v[a]/k
  f0=cv(p[0])+C;f1=cv(p(ell[j]))+C*mp.cosh(k*ll)+DD*mp.sinh(k*ll);flux[a]-=f0;flux[b]+=f1
  err=max(err,abs(cv(p[1])+k*DD+v[a]),abs(cv(p[1])+k*C*mp.sinh(k*ll)+k*DD*mp.cosh(k*ll)+v[b]))
  means.append((cv(x[j])+(v[a]-v[b])/ll)/cv(lam))
 err=max(err,max(abs(flux[i]-v[i])for i in range(81)));assert err<mp.mpf('1e-60')
 marks=[sum(int(M[j,i])*means[j]for j in range(324))for i in range(85)];samples.append({'lambda':str(lam),'linear_forcing_coefficients':r0,'vertex_flux':list(map(str,v)),'edge_means':list(map(str,means)),'all85_marks':list(map(str,marks)),'maximum_domain_residual':str(err),'authority':'70digit numerical shadow of exact integral formula'})
out={'schema':'Theory408ActualNonconstantCableGreen-v1','receiver':'Original324edges,81unitmassvertices,actualWork2H6-H7input','formula':'k=sqrt(lambda). G_N(s,t)=cosh(k min(s,t))*cosh(k(ell-max(s,t)))/(k sinh(kell)). p_j=integral_0^ell G_N r_j. b_a subtracts p_j(0), b_b adds p_j(ell). v=(I+S_lambda)^-1 b. f_j=p_j+[(v_a cosh(kell)-v_b)/(k sinh(kell))]cosh(ks)-v_a sinh(ks)/k.','scope':'For everylambda>0 andr in directsumL2(edges), p liesinH2 withzeroNeumannderivatives. Finiteendpointfunctionalbounded; I+S strictlypositive. Therefore thisis the complete actual(ddstar+lambda)^-1 onedgeL2, withunitvertexmass.','proof':'One-dimensionalGreenjump is -1, so(lambda-d2)G=delta. Neumannendpointderivatives0. Homogeneouscorrectionhas-fprime(0)=v_a and-fprime(ell)=v_b. Signedendpointflux equalsb-Sv=v. Closedpositiveoperatoruniqueness suppliesresolventidentity andboundedL2 norm<=1/lambda.','mean_identity':'mean f_j=(mean r_j+(v_a-v_b)/ell_j)/lambda. Zero-meaninteriorforcingcanhave nonzeroendpointfunctional andthuschangeallmarkedmeans.','new_input':'ActualH6-H7winner plus rationaledgewiselinearzero-meanforcing; eacholdconstantmean unchanged butnewresolventmarks differ.','samples':samples,'hostile':'Replacingrbyitsmeanslosesb; onlyedgewiseconstantforcing permits oldBtransposer/lambda. DroppingI changesvertexmassanddomain.','remaining':'Actualphysicalsourcegenerator/state/clockintertwiner, propergeometriccurrentdomainandgradedcupcomparison. No matrixfiniteclockidentification.','automatic_promotions':0}
(D/'cable-green-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS two changed nonconstant324edge inputs exactformula and70digit shadows')
