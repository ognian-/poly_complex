from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();P=PolynomialRing(QQ,'a');K=NumberField(P.gen()**4-2,'a');a=K.gen();P=PolynomialRing(K,'i');LL=K.extension(P.gen()**2+1,'i');L=LL.absolute_field('b');tr,ta=L.structure();a=ta(LL(a));i=ta(LL.gen());z=(1+i)/a**2
R=PolynomialRing(L,6,'x');x0,x1,x2,x3,x4,x5=R.gens();A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;C=x2**4;K=a*a*A*A;L2=a*a*B*B
I=R.ideal([a*A*x5*x5-a*B*x2*x2,K*U-C*V,K*K-V*V+L2*L2]).saturation(R.ideal(prod(R.gens())))[0]
res=I.free_resolution();print('resolution',res,'length',len(res),flush=True)
rows=[]
for weights in [(0,0,1,0,0,0),(0,1,0,0,0,0),(0,1,1,0,0,0),(0,1,0,1,0,0),(0,1,2,3,4,5),(0,0,0,0,0,1),(0,0,1,0,0,1)]:
 ev=R.hom([x*z**w for x,w in zip(R.gens(),weights)],R);J=R.ideal([ev(q)for q in I.gens()]);S=I+J;hp=S.hilbert_polynomial();dim=S.dimension()
 rows.append(dict(weights=weights,affine_cone_dimension=int(dim),Hilbert_polynomial=str(hp),proper_projective_intersection=bool(dim<=1),proper_intersection_degree=int(hp[0])if dim==1 else None,translate_equal=bool(I==J)))
 print(weights,dim,hp,time.time()-start,flush=True)
 (D/'octic-intersections-output-v1.json').write_text(json.dumps(dict(schema='Theory431OcticExactIntersections-v1',resolution=str(res),resolution_length=len(res),rows=rows,automatic_promotions=0,root_adjudicated=False),indent=2)+'\n')
