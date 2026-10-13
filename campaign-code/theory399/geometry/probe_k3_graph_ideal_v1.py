from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;t0=time.time();A=PolynomialRing(QQ,'c');cc=A.gen();K=NumberField(cc**3-3,'c');c=K.gen();R=PolynomialRing(K,names=('t','u','V','X','Y','T','Z'),order='degrevlex');t,u,V,X,Y,T,Z=R.gens();w=X*u*u;poly=t*(t*t-1)*(t*t-4)
eqs=[V*V-poly+u**6,Y*Y-X**3+1,Z*Z-(T+2)*(T**3-3*T+QQ(10)/3),V-Y*u**3,c*t*w*T-w*w-c*c*t*t,3*t*w*w*Z-c*(t**4-4)*(w+c*t)]
I=R.ideal(eqs);J=I.saturation(R.ideal(t*u*X))[0];assert J.dimension()==2
# Dense-open map reconstruction retains all equations, denominator saturation essential.
G=J.groebner_basis();assert all(f.reduce(G)==0 for f in eqs)
# The raw graph can retain boundary components; record rather than assuming equality.
out={'schema':'Theory399K3ReducedGraphIdeal-v1','field':'Q(c),c^3=3','variables':list(R.variable_names()),'input_equations':list(map(str,eqs)),'saturation_denominator':'t*u*X','saturated_groebner_basis':list(map(str,G)),'dimension':int(J.dimension()),'raw_dimension':int(I.dimension()),'raw_equals_saturated':bool(I==J),'generic_function_field':'W=Q(c)(t,u,V,w)/(w3-P5(t),V2-P5(t)+u6), with X=w/u2,Y=V/u3 and displayed Eplusquotient','generic_degree_over_S':3,'closure_qualification':'Saturated affine graph on this chart. Projective closure and a common resolution are part of the separately written proper cycle construction; no affine ideal alone certifies all support/Ext conditions.','original_definable_jet_receiver_identified':False,'automatic_promotions':0,'seconds':time.time()-t0}
(P/'k3-graph-ideal-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS reduced K3 graph ideal dimension2; raw=saturated',out['raw_equals_saturated'])
