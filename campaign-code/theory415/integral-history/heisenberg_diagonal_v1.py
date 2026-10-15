from pathlib import Path
from itertools import product
from math import comb
import json
D=Path(__file__).parent

def mul(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def alpha(g,h):return g[0]*h[2]+g[0]*(g[0]-1)//2*h[1]
def theta(g,h,k):return-alpha(g,h)*k[1]
def K(g,h):return(g[1]+h[1])*alpha(g,h)
def primitive(g,h,k,l,m):return-alpha(g,h)*alpha(k,l)*(m[1]*(m[1]-1)//2+(k[1]+l[1])*m[1])
def delta(f,args):
 n=len(args)-1;z=f(*args[1:])+(-1)**(n+1)*f(*args[:-1])
 for i in range(n):z+=(-1)**(i+1)*f(*(args[:i]+(mul(args[i],args[i+1]),)+args[i+2:]))
 return z
Gs=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,2,1),(2,-1,3)];checks=0;nonzero=0;example=None
for args in product(Gs,repeat=3):assert delta(K,args)==alpha(*args[:2])*args[2][1]-args[0][1]*alpha(*args[1:])
for args in product(Gs,repeat=6):
 d=delta(primitive,args);sq=theta(*args[:3])*theta(*args[3:]);assert d==sq;checks+=1
 if sq:nonzero+=1;example=example or {'arguments':args,'theta_square':sq,'delta_primitive':d}
assert nonzero and example
old=json.load(open('campaign-code/theory400/integral-history/relative-characteristic-words-v1.json'))
caps=[]
for n,r in enumerate(old['all166sphere_characteristic_maps'][:160]):
 assert r['component']==n//2
 caps.append({'original_cap_index':n,'component':r['component'],'literal_sphere':r['sphere'],'forward_completed_to_wedge_map':'Constant at the retained sphere basepoint on this entire new characteristic3ball, because the existing degree-one collapse kills the original Heisenberg2skeleton and both new null disks.','new_topological_existence_credit':0})
out={'schema':'Theory415ActualHeisenbergPrimitiveDiagonalCorrection-v1','status':'PASS','automatic_promotions':0,'actual_group':'H(Z), (x,y,z)(xprime,yprime,zprime)=(x+xprime,y+yprime,z+zprime+x*yprime).','actual_inherited_primitive_class':'theta=-alpha cup y, alpha(g,h)=x_g z_h+binom(x_g,2)y_h, from the original Theory390 integral bar-to-cellular map.','new_degree5_primitive':'C(g1,...,g5)=-alpha12*alpha34*(binom(y5,2)+(y3+y4)*y5)','identity':'delta C=theta cup theta for every six integer Heisenberg elements.','proof':'alpha and y are cocycles; delta binom(y,2)=-y cup y. K(g,h)=y(gh)alpha(g,h) satisfies delta K=alpha cup y-y cup alpha. Hence delta[-alpha cup alpha cup binom(y,2)-alpha cup K cup y]=alpha cup y cup alpha cup y=theta cup theta.','exact_six_tuple_controls':checks,'nonzero_square_controls':nonzero,'hostile_zero_correction':example,'all160_forward_cap_addresses':caps,'forward_coalgebra_interpretation':'The primitive S3 cellular projection retains the top theta class and kills positive degrees1,2. Its first nonzero reduced bar diagonal defect is -theta cup theta in degree6; the degree+1 map on bar5 with coefficient -C is an explicit integral correction.','scope_guard':'This is the actual nilmanifold bar projection and its first diagonal homotopy. The forward constant cap maps were already supplied geometrically by Theory402 and receive no new existence credit. Neither the inverse characteristic subdivisions nor the separately prescribed signed geometric F3/F3d and original K/H2 are identified by this calculation.','remaining':'Extend the actual Heisenberg correction to the specified higher signed bar/cellular comparison and evaluate it through each retained inverse map, preserving tethers and all84/175 marks. No full arbitrary-arity geometric or Floer adapter follows.'}
(D/'heisenberg-diagonal-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS explicit all-integer theta-square primitive,',checks,'six-tuples,',nonzero,'nonzero controls,160 existing forwardcap addresses retained')
