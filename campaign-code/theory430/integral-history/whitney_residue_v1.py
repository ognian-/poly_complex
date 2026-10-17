"""Source-derived interval tensor Whitney constructor on the actual punctured cubes."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,sys
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
P=PolynomialRing(QQ,'x',4);xx=P.gens();K=P.fraction_field();xs=list(map(K,xx))
def wedge(a,b):
 out={}
 for aa,f in a.items():
  for bb,g in b.items():
   if set(aa)&set(bb):continue
   ax=tuple(sorted(aa+bb));out[ax]=out.get(ax,0)+(-1)**sum(y<x for x in aa for y in bb)*f*g
 return {k:v for k,v in out.items()if v}
def d(a):
 out={}
 for aa,f in a.items():
  for i,x in enumerate(xs):
   if i in aa:continue
   ax=tuple(sorted((i,)+aa));out[ax]=out.get(ax,0)+(-1)**sum(j<i for j in aa)*f.derivative(xx[i])
 return {k:v for k,v in out.items()if v}
def basis(word):
 aa=tuple(i for i,v in enumerate(word)if v==2);f=prod(xs[i]if v==1 else 1-xs[i]for i,v in enumerate(word)if v!=2)
 return {aa:K(f)}
checks=0
for word in product(range(3),repeat=4):
 lhs=d(basis(word));rhs={}
 for i,v in enumerate(word):
  if v==2:continue
  dest=list(word);dest[i]=2;sg=(1 if v==1 else -1)*(-1)**sum(z==2 for z in word[:i])
  for aa,f in basis(dest).items():rhs[aa]=rhs.get(aa,0)+sg*f
 rhs={k:v for k,v in rhs.items()if v};assert lhs==rhs;checks+=1
# Pullback on each of8 radial cones. Algebraic identities hold on the specified open sector.
cones=[]
for m in range(4):
 for epsilon in [0,1]:
  lam=K(2*epsilon-1)/(2*xs[m]-1);rho=[K(epsilon)if i==m else K(1)/2+lam*(xs[i]-K(1)/2)for i in range(4)];form={():K(1)}
  for i in range(4):
   if i!=m:form=wedge(form,d({():rho[i]}))
  assert not d(form)
  # Restriction to the actual boundary face is identity in all tangential variables.
  ax=tuple(i for i in range(4)if i!=m);restricted=form[ax](**{str(xx[m]):epsilon});assert restricted==1
  cones.append(dict(axis=m,side=epsilon,domain='(2epsilon-1)*(x_m-1/2)>0 and |x_i-1/2|<=|x_m-1/2| for every i; puncture excluded',rho=list(map(str,rho)),closed_unit_face_pullback={','.join(map(str,k)):str(v)for k,v in form.items()}))
# Two changed actual top cochains, on all81 original punctured cubes.
dual=C.top_dual(0);inputs=[dual['boundary',1],C.add((dual['boundary',26],2),(dual['boundary',80],-3),(dual['torus',(0,1,2)],1))];rows=[]
for case,cochain in enumerate(inputs):
 residues=[];faces=[]
 for j,v in enumerate(C.VERTICES):
  vals=[]
  for m in range(4):
   ax=tuple(i for i in range(4)if i!=m);lo=C.cell_address(v,ax);vv=tuple((v[i]+int(i==m))%3 for i in range(4));hi=C.cell_address(vv,ax);vals.append([cochain.get(lo,0),cochain.get(hi,0)])
  res=sum((-1)**m*(b-a)for m,(a,b)in enumerate(vals));native=sum(c*cochain.get(i,0)for i,c in C.boundary(4,{j:1},C.COMPLETED).items());assert res==native;residues.append(res);faces.append(vals)
 assert sum(residues)==0;rows.append(dict(case=case,cochain=[[i,str(v)]for i,v in cochain.items()],residue81=residues,face_coefficients=faces,all81_radial_localization_residues_match=True))
# Strict wedge-to-AW failure is not hidden by the comparison.
x=xs[0];assert x*x!=x
out=dict(schema='Theory430WhitneyRadialResidue-v1',status='PASS',source='Bandiera-Schaetz1607.03654v2 Section1.1 interval Whitney inclusion/contraction; tensor extension and actual puncture radial map derived here',local_tensor_differential_identities=checks,radial_cones=cones,changed_original_cochains=rows,actual_map='On each punctured4cube apply radial retraction to its boundary, then pull back the tensor-interval Whitney form of the supplied original cochain. Boundary restrictions agree, and integration over every original3face returns its coefficient.',regularity='Compatible piecewise rational differential3forms, smooth on each open cone. Ordinary unfiltered deRham class via the piecewise smooth deRham complex. No logarithmic/Hodge filtration claimed.',strict_multiplication_hostile='Whitney image of right vertex indicator is x; W(e cup e)=x whereas W(e) wedge W(e)=x^2.',guard='Original coordinates x_i=3physical_x_i-j_i. Point center excluded; cone inequalities and consistent boundary orientation required. This gives no filtered logarithmic comparison or algebraic cycle map; MHS order3 remains root proved input. Source interval tensor mechanism has newly executed receiver-local extension.',automatic_promotions=0);(D/'whitney-residue-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS Whitney81 radial8 changed2 localization162',flush=True)
