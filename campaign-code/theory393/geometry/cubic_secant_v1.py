from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;data=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,'x',6);x=R.gens();F=R(data['integral_cubic']);j=1
Ls=F.coefficient({x[j]:2});Qs=F.coefficient({x[j]:1});Cs=F.coefficient({x[j]:0});assert F==x[j]**2*Ls+x[j]*Qs+Cs
p=vector(QQ,[0,1,0,0,0,0]);assert F(*p)==0 and any(F.derivative(q)(*p)!=0 for q in x)
I=R.ideal([R(s)for s in data['scroll_ideal']]);assert any(f(*p)!=0 for f in I.gens())
fmap=[Ls*q for q in x];fmap[j]=-Ls*x[j]-Qs
assert F(*fmap)==Ls**3*F
# Involution pullback of scroll equations and saturate by the actual excluded tangent hyperplane.
J=R.ideal([F]+[q(*fmap)for q in I.gens()]);Sat=J.saturation(R.ideal(Ls))[0];gb=Sat.groebner_basis();assert Sat.dimension()==3
hp=Sat.hilbert_polynomial();degree=2*hp[2]
assert all(q(*fmap).reduce(I)==0 for q in gb)
# Applying involution twice is L^3 times original coordinates since L map=L^2 and Qmap=L^2Q.
comp=[q(*fmap)for q in fmap];assert all(comp[k]==Ls**3*x[k]for k in range(6))
union=I.intersection(Sat);extra=x[2]*x[3]**2-x[0]*x[4]**2;CI=R.ideal([F,x[5],extra]);assert CI==union
base=I+R.ideal([Ls,Qs]);hpb=base.hilbert_polynomial();print('actual secant surface degree',degree,'base Hilbert',hpb,'GB',len(gb),flush=True)
out={'schema':'Theory393CubicSecantProducer-v1','automatic_promotions':0,'receiver':'literal smooth cubic329 overQ','center':list(map(int,p)),'center_smooth_outside_scroll':True,'L':str(Ls),'Q':str(Qs),'map_quadratics':list(map(str,fmap)),'map_F_identity':'F(phi(x))=L^3F(x)','involution_identity':'phi(phi(x))=L^3x','new_surface_ideal':list(map(str,gb)),'new_surface_Hilbert_polynomial':str(hp),'new_surface_degree':str(degree),'base_subscheme_Hilbert_polynomial':str(hpb),'actual_irreducible_surface':'Closure of birational image of the actual integral scroll on nonempty L!=0; saturation is verified and all equations pull back to scroll ideal.','not_tangent_Euler_normal_bundle_mechanism':True,'union_complete_intersection_ideal':list(map(str,CI.gens())),'exact_union_ideal_equality':True,'complete_rational_class':'3h²-[S]','complete_rational_class_outside_V':False,'source_amplification_enabled':False,'remaining':'The secant image is a genuinely new actual degree6 surface, but the exact union ideal with S is the(1,3) complete intersection, so its full class is3h²−S and remains inV. Seek an unrelated producer outside this complete intersection relation before ordered amplification.'}
P.joinpath('cubic-secant-producer-v1.json').write_text(json.dumps(out,indent=2)+'\n')
