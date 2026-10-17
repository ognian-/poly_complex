from sage.all import *
from pathlib import Path
from itertools import product
import json,time
D=Path(__file__).parent;start=time.time();P=PolynomialRing(QQ,'a');K=NumberField(P.gen()**4-2,'a');a=K.gen();P=PolynomialRing(K,'i');L=K.extension(P.gen()**2+1,'i');ii=L.gen();LL=L;L=LL.absolute_field('b');to_relative,to_absolute=L.structure();a=to_absolute(LL(a));i=to_absolute(ii);z=(1+i)/a**2;assert z**4==-1 and z**8==1
R=PolynomialRing(L,6,'x');x0,x1,x2,x3,x4,x5=R.gens();A=x0*x1;B=x3*x4;C=x2**4;DD=x5**4;F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8;loc=R.ideal(prod(R.gens()));rows=[]
for e,f in [(1,1),(1,-1),(-1,1),(-1,-1)]:
 k=a if e==1 else a*z;l=a if f==1 else a*z;U=x0**4+e*x1**4;V=x3**4+f*x4**4;KK=k*k*A*A;LL=l*l*B*B;q1=k*A*x5*x5-l*B*x2*x2;q3=KK*KK-V*V+LL*LL
 Sp=R.ideal([q1,q3,KK*U-C*V]).saturation(loc)[0];Sm=R.ideal([q1,q3,KK*U+C*V]).saturation(loc)[0];J=R.ideal([F,q1,q3]);assert J==Sp.intersection(Sm)
 # Smooth generic point of each component: singular locus has smaller dimension.
 def generic_reduced(I):
  G=list(I.gens());Jac=matrix(R,[[g.derivative(x)for x in R.gens()]for g in G]);minors=Jac.minors(3);sing=I+R.ideal(minors);return int(sing.dimension()),list(map(str,I.hilbert_polynomial().list()))
 # The three unsaturated equations suffice on the dense torus. Their Jacobian rank3
 # locus is checked after localization, so its dimension bound does not assert smooth boundary.
 singdims=[]
 for sign,I in [(1,Sp),(-1,Sm)]:
  gs=[q1,q3,KK*U-sign*C*V];Jac=matrix(R,[[g.derivative(x)for x in R.gens()]for g in gs]);sing=(I+R.ideal(Jac.minors(3))).saturation(loc)[0];singdims.append(int(sing.dimension()))
 assert all(d<3 for d in singdims)
 hps=[I.hilbert_polynomial()for I in [Sp,Sm,J]];degrees=[int(2*hp[2])for hp in hps];assert degrees==[128,128,256]
 overlap=(Sp+Sm).saturation(loc)[0];odim=int(overlap.dimension());assert odim<3
 rows.append(dict(e=e,f=f,k=str(k),l=str(l),degree=128,union_degree=256,hilbert_polynomials=list(map(str,hps)),plus_minus_torus_intersection_affine_dimension=odim,scheme_union_equal=True,torus_singular_affine_dimensions=singdims,plus_equations=list(map(str,Sp.gens())),minus_equations=list(map(str,Sm.gens())),cycle_sum='[Splus]+[Sminus]=32 h² on the actual central octic, with intrinsic reduced cycle multiplicities1 on their dense components',qualification='No irreducibility claim: saturation removes components supported in coordinate boundary; generic reducedness verified on torus and ideal equality rules out additional boundary components in Cartier intersection.'))
 print('central',e,f,'sing',singdims,'sec',time.time()-start,flush=True)
# Explicit diagonal subgroup preserving all three dense equations of e=f=1.
H=[]
for tail in product(range(8),repeat=5):
 w=(0,)+tail
 if (w[0]-w[1])%2 or (w[3]-w[4])%2:continue
 if (w[0]+w[1]+2*w[5]-w[3]-w[4]-2*w[2])%8:continue
 if (2*(w[0]+w[1])+4*w[0]-4*w[2]-4*w[3])%8:continue
 H.append(w)
# Character restriction computed from exact generators of the finite subgroup.
module=Zmod(8)**5;sub=module.submodule([module(w[1:])for w in H]);gens=[(0,)+tuple(map(int,v))for v in sub.gens()]
chars=[]
for alpha in product(range(1,8),repeat=6):
 if sum(alpha)!=24:continue
 if all(sum(a*b for a,b in zip(alpha,w))%8==0 for w in gens):chars.append(alpha)
old=json.load(open('campaign-code/theory428/geometry/octic-constant-geometry-output-v1.json'))['constant_characters'];oldCM=[r['alpha']for r in old if r['surface_beta'][0]]
out=dict(schema='Theory431CentralOcticResidualAndCharacters-v1',status='PASS',rows=rows,coefficient_field='Q(a,i), a4=2,i2=-1,zeta8=(1+i)/a²',stabilizer_subgroup_order=len(H),stabilizer_generators=gens,Hodge22_characters_allowed_by_subgroup=chars,old_CM_characters=oldCM,all_old_CM_allowed=all(tuple(c)in chars for c in oldCM),character_support_is_only_necessary=True,individual_marked_coefficients_computed=False,automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'octic-central-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(H),len(chars),time.time()-start)
