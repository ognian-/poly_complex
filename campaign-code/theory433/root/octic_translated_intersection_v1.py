from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent;t=time.time();K=CyclotomicField(8);z=K.gen();a=z+z**-1
R=PolynomialRing(K,6,'x');xs=R.gens();x0,x1,x2,x3,x4,x5=xs;A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;C=x2**4;F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
I=R.ideal(A*x5*x5-B*x2*x2,a*A*A*U-C*V,2*A**4-V*V+2*B**4).saturation(R.ideal(prod(xs)))[0];print('surface',time.time()-t,len(I.gens()),flush=True)
rows=[]
for shifts in [(0,1,2,3,5,0),(0,1,0,2,3,4),(1,0,0,0,0,0)]:
 hom=R.hom([z**e*x for e,x in zip(shifts,xs)],R);J=R.ideal([hom(f)for f in I.gens()]);S=(I+J).saturation(R.ideal(xs))[0];hp=S.hilbert_polynomial();row=dict(shifts=shifts,affine_cone_dimension=int(S.dimension()),hilbert_polynomial=str(hp),seconds=time.time()-t);rows.append(row);print(row,flush=True)
 (D/'octic-translated-intersection-output-v1.json').write_text(json.dumps(dict(schema='Theory433OcticTranslatedIntersection-v1',rows=rows,intersection_multiplicity_not_yet_certified=True,automatic_promotions=0),indent=2)+'\n')
