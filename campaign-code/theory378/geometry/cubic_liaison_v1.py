"""Actual nonplane residual surfaces on the pinned cubic329."""
from sage.all import QQ,PolynomialRing
import json,pathlib,hashlib,datetime
P=pathlib.Path(__file__).parent
r=PolynomialRing(QQ,6,'x');x=r.gens();j=json.load(open('theory329-scroll-receiver.json'));F=r(j['integral_cubic']);S=r.ideal([r(z)for z in j['scroll_ideal']]);rows=[]
for label,Q in [('q1',x[0]*x[2]-x[1]**2),('q1+q2+q3',x[0]*x[2]-x[1]**2+x[0]*x[4]-x[1]*x[3]+x[1]*x[4]-x[2]*x[3]),('q1+2q2+3q3',x[0]*x[2]-x[1]**2+2*(x[0]*x[4]-x[1]*x[3])+3*(x[1]*x[4]-x[2]*x[3]))]:
 I=r.ideal([F,x[5],Q]);T=I.quotient(S);sat=T.saturation(r.ideal(x))[0];assert sat==T
 dim=T.dimension();hp=T.hilbert_polynomial();deg=hp.leading_coefficient()*2;assert dim==3 and deg==3 and F in T and x[5] in T
 assert T!=S; intersection=S.intersection(T);assert intersection==I
 # The complete intersection has no repeated scroll component.
 rows.append(dict(label=label,Q=str(Q),residual_ideal=[str(v)for v in T.groebner_basis()],affine_cone_dimension=int(dim),projective_dimension=int(dim-1),degree=int(deg),Hilbert_polynomial=str(hp),saturated=True,exact_ideal_intersection_equals_complete_intersection=True,distinct_from_original_scroll=True,F_in_ideal=True,cycle_relation='[T]=2*h^2-[S]',residual_mod_V=[0,0],projective_plane_exclusion_input='Theory377 all characteristic-zero planes excluded'))
for row in rows:print(row['label'],row['degree'],row['Hilbert_polynomial'],flush=True)
(P/'cubic329-actual-nonplane-liaison-v1.json').write_text(json.dumps(dict(schema='Theory378Cubic329NonplaneLiaison-v1',rows=rows,receiver_sha256=hashlib.sha256(pathlib.Path('theory329-scroll-receiver.json').read_bytes()).hexdigest(),no_new_V_direction=True,all_further_linkages_preserve_V='If R linked to T by divisors ah and bh insideX, [R]=ab*h^2-[T].',automatic_promotions=0),indent=2)+'\n')
