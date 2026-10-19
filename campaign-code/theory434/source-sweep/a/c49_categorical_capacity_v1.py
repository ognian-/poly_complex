"""Actual C49 subgroup branch orbits -> source-scoped orthogonal capacity guard.

Public: python campaign-code/theory434/source-sweep/a/c49_categorical_capacity_v1.py --subgroup z
Only finite coset/orbit and RH arithmetic is certified computationally. The
categorical capacity conclusion additionally uses source2610.10147 theorem.
It concerns completely orthogonal exceptional objects, not arbitrary ordered
semiorthogonal blocks. No original based marking is selected.
"""
import argparse,json,hashlib
from pathlib import Path
from fractions import Fraction
R=Path(__file__).resolve().parents[4]
p=R/'campaign-code/theory433/root/branch_nielsen_v1.py'
s=p.read_text();ns={'__file__':str(p)}
# Only definitions and actual inertia representatives, no historical enumeration
# and no historical artifact mutation.
exec(s[:s.index('assert len(G)')],ns)
G,mul,inv,one,power,order,generate=[ns[k] for k in ['G','mul','inv','one','power','order','generate']]

def analyze(name,field='C'):
 if field!='C':raise ValueError('Source capacity theorem requires complex characteristic-zero equivariant coherent category.')
 subgroup={'z':[mul(ns['eta'],ns['kap'])],'eta':[ns['eta']],'central-involution':[power(ns['phi'],2)],'full-group':G}[name]
 H=generate(subgroup);Hset=set(H);inertia=[generate([ns[k]])for k in ['a0','b0','c0','d0']]
 branch_orbits=[];fixed={h:0 for h in H if h!=one}
 for b,I in enumerate(inertia):
  unseen=set(G);cosets=[]
  while unseen:
   g=min(unseen);C=frozenset(mul(g,a)for a in I);assert C<=unseen;cosets.append(C);unseen-=C
  lookup={x:j for j,C in enumerate(cosets)for x in C};reps=[min(C)for C in cosets]
  for h in fixed:fixed[h]+=sum(lookup[mul(h,g)]==j for j,g in enumerate(reps))
  unseen=set(range(len(cosets)))
  while unseen:
   j=min(unseen);orb={lookup[mul(h,reps[j])]for h in H};assert orb<=unseen
   e=len(H)//len(orb);assert len(H)%len(orb)==0
   if e>1:branch_orbits.append({'G_branch_index':b,'H_orbit_size':len(orb),'stabilizer_order':e})
   unseen-=orb
 # RH: 2gC-2=|H|(2gY-2)+sumP(eP-1).
 ramification=sum(a['H_orbit_size']*(a['stabilizer_order']-1)for a in branch_orbits)
 gy=1+Fraction(96-ramification,2*len(H));assert gy.denominator==1 and gy>=0
 if gy<1:raise ValueError('Source positive-genus quotient guard fails; computed quotient genus='+str(gy))
 capacity=sum(a['stabilizer_order']//2 for a in branch_orbits)
 return dict(schema='Theory434ActualC49OrthogonalityCapacity-v1',subgroup=name,group_order=len(H),C_genus=49,quotient_genus=int(gy),branch_orbits=branch_orbits,nonidentity_fixed_points=[{'element':list(h),'fixed_points':v}for h,v in fixed.items()],ramification_degree=ramification,RH_identity=[96,len(H)*(2*int(gy)-2)+ramification],source_scoped_completely_orthogonal_capacity=capacity,source='2610.10147 Theorem thm:capacity and proof398-407',finite_group_input={'path':str(p.relative_to(R)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},complete_block_guard={'single_point_category_maximum':capacity,'two_ordered_blocks_may_each_have_capacity':True,'no_bound_on_sum_of_ordered_semiorthogonal_block_sizes_from_this_test':True},authority='exact finite-group orbit/RH calculation plus explicitly source-scoped categorical theorem application',actual_based_tuple_selected=False,original98_marking=False,automatic_promotions=0)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--subgroup',choices=['z','eta','central-involution','full-group'],default='z');a.add_argument('--field',default='C');args=a.parse_args()
 try:print(json.dumps(analyze(args.subgroup,args.field),indent=2))
 except ValueError as e:print(json.dumps({'status':'GUARD-REJECTED','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
