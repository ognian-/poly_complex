"""Actual literal-law two-leg Stein Gram, changed damped functions."""
import json,math
from pathlib import Path
from sage.all import QQ,RealIntervalField,matrix
R=RealIntervalField(160);D=Path(__file__).parent
ell=QQ(1)/2**30;cut=QQ(40);per=256;xs=[];a=ell
while a<cut:
 b=min(2*a,cut);xs +=[a+(b-a)*QQ(i)/per for i in range(per)];a=b
xs.append(cut);ws=[(-R(a)).exp()-(-R(b)).exp()for a,b in zip(xs,xs[1:])]
def psi(c,j=0):
 f=(lambda x:(1+R(3*c/4)/R(x)**2).log())if j==0 else(lambda x:(R(QQ(3)/4)/(R(x)**2+3*c/4))**j)
 lo=sum(w*f(b)for w,b in zip(ws,xs[1:]));hi=sum(w*f(a)for w,a in zip(ws,xs[:-1]));tail=R(ell)*(f(ell)+2)+(-R(cut)).exp()*f(cut)if j==0 else R(ell)/R(c)**j+(-R(cut)).exp()*f(cut)
 v=R(QQ(5)/2)*R(lo.lower(),(hi+tail).upper())
 if j:v*=math.factorial(j-1)*(-1)**(j-1)
 return v
cs=[QQ(1)/5,QQ(7)/3];kaps=[psi(c,1)for c in cs];G=matrix(R,2,2)
for i in range(2):
 for j in range(i,2):
  c=cs[i]+cs[j];L=(-psi(c)).exp();m=psi(c,1);sec=m*m-psi(c,2);G[i,j]=G[j,i]=L*(sec-(kaps[i]+kaps[j])*m+kaps[i]*kaps[j])
assert G[0,0].lower()>0 and G.det().lower()>0
enc=lambda v:[str(v.lower().exact_rational()),str(v.upper().exact_rational())]
out={'schema':'Theory393OriginalDampedSteinGram-v1','c':list(map(str,cs)),'features':'h_c(x)=exp(-cx)(x-Psi5_prime(c)), exactly meanzero under literal time5law','kappa':[enc(v)for v in kaps],'Gram':[[enc(v)for v in row]for row in G],'Gram_determinant':enc(G.det()),'independent_two_leg_mean':'0 from E h_c(X) E h_d(Y), disjointprimitive copies','shared_leg_value':'G_cd generallynonzero, so independentmean-productcannotreplace shared contraction','source_shift_integrals':'E[X exp(-cX)]=Psi5_prime(c)L5(c); dampedshiftintegral finite since s/(1+cs)<=1/c and Thorinmass5/2','tail_R30':'abs(h_c(x))<=(30+kappa_c)exp(-c30) forx>=30,c>=1/5; lawtailprobability<=1 suffices for boundedobserver; derivative sourceintegral cut x40 andell explicitly bounded','quadrature_cells':len(ws),'unrestricted_undamped_RKHS':False,'original_physical_stream_map':False,'automatic_promotions':0,'native_composition':False}
(D/'damped-gram-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
