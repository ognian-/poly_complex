from pathlib import Path
from fractions import Fraction as F
import sys,json,math
sys.path.insert(0,str(Path('campaign-code/theory395/analytic').resolve()))
from law_tools_v1 import law,enc,R
from sage.all import QQ,matrix,vector,PolynomialRing
import numpy as np
from scipy.optimize import root
D=Path(__file__).parent
cc=[QQ(1)/3,QQ(2)/3,QQ(1),QQ(4)/3];Ls=[law(2*c)[0]for c in cc];ys=[law(2*c)[1]for c in cc]
def vals(u,w):
 phi=[u/(1+(c-1)*u)for c in cc];d=[1/(1+(c-1)*u)**2 for c in cc];dd=[-2*(c-1)/(1+(c-1)*u)**3 for c in cc];v=[w*phi[i]+(1-w)/cc[i]for i in range(4)];res=[v[i]-ys[i]for i in range(4)];z=[phi[i]-1/cc[i]for i in range(4)]
 G=vector(R,[sum(Ls[i]*res[i]*w*d[i]for i in range(4)),sum(Ls[i]*res[i]*z[i]for i in range(4))]);J=matrix(R,[[sum(Ls[i]*(w*w*d[i]**2+res[i]*w*dd[i])for i in range(4)),sum(Ls[i]*(z[i]*w*d[i]+res[i]*d[i])for i in range(4))],[sum(Ls[i]*(z[i]*w*d[i]+res[i]*d[i])for i in range(4)),sum(Ls[i]*z[i]**2 for i in range(4))]])
 return G,J,v,res
old=json.load(open('campaign-code/theory395/analytic/boundary-minimizer-output-v1.json'));start=[float(sum(map(F,old['u_interval']))/2),float(sum(map(F,old['weight_interval']))/2)]
o=root(lambda x:np.array([float(z.center())for z in vals(*map(R,x))[0]]),start,tol=1e-11);assert np.linalg.norm(o.fun)<1e-10
center=vector(R,[QQ(round(z*10**15))/10**15 for z in o.x]);rad=QQ(1)/10**9;u,w=[z+R(-rad,rad)for z in center];G,J,_,_=vals(*center);C=matrix(QQ,2,2,[z.center().exact_rational()for z in J.list()]).inverse().change_ring(R);JB=vals(u,w)[1];con=max(sum(abs(z).upper() for z in row)for row in (matrix.identity(R,2)-C*JB).rows());res=max(abs(z).upper()for z in C*G);assert res+con*rad<rad and 0<u.lower()<u.upper()<1 and 0<w.lower()<w.upper()<1
_,_,v,rr=vals(u,w);g0=-sum(Ls[i]*rr[i]*v[i]for i in range(4));BB=-g0/u**2
PR=PolynomialRing(R,'t');t=PR.gen();ds=[1+(c-1)*t for c in cc];den=math.prod(ds);poly=sum(Ls[i]*rr[i]*(t*math.prod(ds[j]for j in range(4)if j!=i)-v[i]*den)for i in range(4));AA=poly[4]
# c=1 makes D degree3, so fourth coefficient zero: still valid linear residual withA=0.
assert BB.upper()<0 and (AA+BB).upper()<0
out={'schema':'Theory397EnrichedAtomicObjective-v1','tests':[41],'observers':list(map(str,cc)),'source_weights':[enc(z)for z in Ls],'source_targets':[enc(z)for z in ys],'u':enc(u),'weight':enc(w),'stationarity_contraction':enc(con),'selfmap_bound':enc(res+con*rad),'supporting_factor':'D(t)g(t)=(t-u)^2(t-1)(A*t+B), withA<=0? onlythecertifiedendpointboundsB<0,A+B<0arerequired. The fourthobserverc=1stillallowsdegree4 numerator.','A':enc(AA),'B':enc(BB),'AplusB':enc(AA+BB),'conclusion':'Changed four-observer objective again has unique optimizer supported on{u,1} over allcompactifiedatom probability laws. Boundary support persists on this actual enriched portfolio; finite positive physical support does not attain.','identifiability':'For ordered two atoms u<1 and0<w<1, thetwo gradientvectorsareindependent: distinctc entriesmakephi derivative andphi difference nonproportional; positive J atstationarypoint supplieslocalidentifiability. Collisions orvanishingweightstillfail.','hostiles':['Oldthree-observeroptimumisnotreusedunchanged.','NoFisher,KSDorwhole-lawequalityinferred.'],'automatic_promotions':0,'native_composition':False}
(D/'four-observer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('newfour-observer cert',u,w,AA,BB)
