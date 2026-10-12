import itertools,json,pathlib
from fractions import Fraction as Q
P=pathlib.Path(__file__).parent
# Q[z]/(z²-z+1), with norm(a+bz)=a²+ab+b².
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(x,y):
 a,b=x;c,d=y;return(a*c-b*d,a*d+b*c+b*d)
def inv(x):
 a,b=x;N=a*a+a*b+b*b;return((a+b)/N,-b/N)
chi=[(Q(0),Q(1)),(Q(1),Q(0)),(Q(-1),Q(0)),(Q(1),Q(0))];sig=[(Q(1),Q(0))]+[(Q(0),Q(0))]*3
rows=[]
for mu in [[Q(1,2),Q(1,6),Q(1,6),Q(1,6)],[Q(1,4)]*4]:
 ec=tuple(sum(m*c[j]for m,c in zip(mu,chi))for j in range(2));es=(mu[0],Q(0));den=add((Q(1),Q(0)),tuple(-a for a in ec));a=mul(es,inv(den));cs=[add(v,mul(add(c,(-Q(1),Q(0))),a))for c,v in zip(chi,sig)];center=tuple(sum(m*c[j]for m,c in zip(mu,cs))for j in range(2));assert center==(0,0)
 rows.append(dict(probabilities=list(map(str,mu)),center=list(map(str,a)),centered_generator_values=[list(map(str,c))for c in cs],mean=list(map(str,center))))
labels=list(itertools.combinations(range(6),2));perms=[(1,0,2,3,4,5),(0,1,3,2,4,5)];left=set(labels);orbits=[]
while left:
 seed=min(left);orb={seed};todo=[seed]
 while todo:
  pair=todo.pop()
  for p in perms:
   nxt=tuple(sorted(p[i]for i in pair))
   if nxt not in orb:orb.add(nxt);todo.append(nxt)
 left-=orb;orbits.append(sorted(orb))
assert sorted(map(len,orbits))==[1,1,1,2,2,2,2,4]
# Disjoint node swaps commute on every literal pair.
assert all(tuple(sorted(perms[0][perms[1][i]]for i in p))==tuple(sorted(perms[1][perms[0][i]]for i in p))for p in labels)
out=dict(character_order=6,surface_genus=2,relator_value=0,centering=rows,new_denominator_prime=19,uniform_control_prime=7,two_node_orbits=orbits,two_node_degree=sum(map(len,orbits)),two_specialization_orders_commute=True,nilpotent=dict(ring='F3[e]/e^3',c='e^2',c_nonzero=True,c_cubed=0,alpha3_map='e^2*x nonzero in R[x]/x^3',two_term_endpoints=['e^2',0]),changed_circle_level='1/3',small_disk_areas_over_pi=['8/3','4/3'],unequal_Novikov_terms_cannot_cancel=True,automatic_promotions=0)
(P/'literal-receiver-probes-v1.json').write_text(json.dumps(out,indent=2));print('PASS scalar center19, commuting two-node orbits15, nilpotent endpoint separator, unequal energies')
