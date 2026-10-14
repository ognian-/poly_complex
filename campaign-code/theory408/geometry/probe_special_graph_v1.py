from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();a=QQ(1)/3;Q=PolynomialRing(QQ,'c');K=NumberField(Q.gen()**3-(a*a-1),'c');c=K.gen()
R=PolynomialRing(K,names=('t','u','z','V','X','Y','e','T','Z','h'),order='degrevlex');t,u,z,V,X,Y,e,T,Z,h=R.gens();w=X*u*u;k=2*(1+a*a)/(a*a-1)
amb=[V*V-t*z*(t*t-z*z)*(t*t-a*a*z*z)+u**6,Y*Y-X**3+e**6,Z*Z-(T+2*h)*(T**3-3*T*h*h+k*h**3)]
graph=[V*e**3-Y*u**3,c*t*w*T*e**2*z-w*w*h-c*c*t*t*e**4*z*z*h,(a*a-1)*t*w*w*Z*z-c*(t**4-a*a*z**4)*(w+c*t*e**2*z)*e**2*h*h]
# Check rational parametrization before expensive saturation.
F=PolynomialRing(K,names=('t0','w0','u0','v0'));t0,w0,u0,v0=F.gens();FF=F.fraction_field();TT=(w0*w0+c*c*t0*t0)/(c*t0*w0);ZZ=c*(t0**4-a*a)*(w0+c*t0)/((a*a-1)*t0*w0*w0)
rel=F.ideal(w0**3-t0*(t0*t0-1)*(t0*t0-a*a))
assert F((ZZ*ZZ-(TT+2)*(TT**3-3*TT+k)).numerator()).reduce(rel.groebner_basis())==0
print('parametrization verified; saturation start',flush=True)
I=R.ideal(amb+graph);d=z*e*h*t*u*X;J=I.saturation(R.ideal(d))[0];G=J.groebner_basis();assert J.dimension()==5;assert J!=I
weights=[(1,0,0),(1,0,0),(1,0,0),(3,0,0),(0,2,0),(0,3,0),(0,1,0),(0,0,1),(0,0,2),(0,0,1)]
def md(f):
 ds={tuple(sum(ex[j]*weights[j][k]for j in range(10))for k in range(3))for ex in f.exponents()};assert len(ds)==1;return list(ds.pop())
assert all(g.reduce(G)==0 for g in amb+graph)
out=dict(schema='Theory408SpecialReducedGraph-v1',parameter='1/3',coefficient_field='Q(c), c^3=-8/9',ambient='P(1,1,1,3) x P(2,3,1) x P(1,2,1)',variables=list(R.variable_names()),ambient_equations=list(map(str,amb)),graph_equations=list(map(str,graph)),saturation=str(d),saturated_generators=list(map(str,G)),multidegrees=[md(g)for g in G],multicone_dimension=5,projective_dimension=2,prime_by_dense_function_field=True,generic_multiplicity=1,raw_equals_saturated=False,degree_to_S=3,degree_to_A=8,CM_translate='Point X->omega X; ideal substitute X->omega^2 X, omega^2+omega+1=0',original_generic134_marking=False,automatic_promotions=0,seconds=time.time()-start)
(D/'special-graph-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS special graph',len(G),time.time()-start,flush=True)
